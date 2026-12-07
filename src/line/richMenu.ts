import fs from 'node:fs';
import path from 'node:path';
import { messagingApi } from '@line/bot-sdk';
import type { AppEnv } from '../config/env';

export const RICH_MENU_NAME = 'Tutor Main Menu';

export function buildRichMenuPayload(): messagingApi.RichMenuRequest {
  return {
    size: {
      width: 2500,
      height: 843,
    },
    selected: true,
    name: RICH_MENU_NAME,
    chatBarText: 'เมนูหลัก',
    areas: [
      {
        bounds: { x: 0, y: 0, width: 1250, height: 843 },
        action: {
          type: 'postback',
          label: 'ลงคอร์สเรียน',
          data: 'action=menu_courses',
          displayText: 'ลงคอร์สเรียน',
        },
      },
      {
        bounds: { x: 1250, y: 0, width: 1250, height: 843 },
        action: {
          type: 'postback',
          label: 'ซื้อชีทเรียน',
          data: 'action=menu_sheets',
          displayText: 'ซื้อชีทเรียน',
        },
      },
    ],
  };
}

export async function ensureRichMenu(
  env: AppEnv,
  options: { force?: boolean } = {}
): Promise<string> {
  const imagePath = path.resolve(process.cwd(), 'assets/richmenu.png');
  if (!fs.existsSync(imagePath)) {
    throw new Error(`Rich Menu image not found at ${imagePath}`);
  }

  const client = new messagingApi.MessagingApiClient({
    channelAccessToken: env.LINE_CHANNEL_ACCESS_TOKEN,
  });
  const blobClient = new messagingApi.MessagingApiBlobClient({
    channelAccessToken: env.LINE_CHANNEL_ACCESS_TOKEN,
  });

  const existing = await client.getRichMenuList();
  const matching = (existing.richmenus ?? []).filter(
    (menu) => menu.name === RICH_MENU_NAME
  );

  if (!options.force && matching.length > 0) {
    const existingId = matching[0].richMenuId;
    try {
      const def = await client.getDefaultRichMenuId();
      if (def.richMenuId === existingId) {
        console.log(`[RichMenu] Already configured (${existingId})`);
        return existingId;
      }
    } catch {
      // No default rich menu set yet; try linking below
    }
    try {
      await client.setDefaultRichMenu(existingId);
      console.log(`[RichMenu] Linked existing rich menu as default (${existingId})`);
      return existingId;
    } catch (err) {
      console.warn(
        `[RichMenu] Existing rich menu (${existingId}) could not be set as default, recreating:`,
        err
      );
    }
  }

  for (const menu of matching) {
    await client.deleteRichMenu(menu.richMenuId);
    console.log(`[RichMenu] Deleted previous rich menu: ${menu.richMenuId}`);
  }

  const { richMenuId } = await client.createRichMenu(buildRichMenuPayload());

  const imageBuffer = fs.readFileSync(imagePath);
  await blobClient.setRichMenuImage(
    richMenuId,
    new Blob([new Uint8Array(imageBuffer)], { type: 'image/png' })
  );

  await client.setDefaultRichMenu(richMenuId);
  console.log(`[RichMenu] Created and set as default: ${richMenuId}`);
  return richMenuId;
}
