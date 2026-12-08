import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { messagingApi } from '@line/bot-sdk';
import type { AppEnv } from '../config/env';

export const RICH_MENU_NAME = 'Tutor Main Menu';

export function computeRichMenuName(imageBuffer: Buffer): string {
  const hash = crypto.createHash('sha256').update(imageBuffer).digest('hex').slice(0, 8);
  return `${RICH_MENU_NAME} (${hash})`;
}

export function buildRichMenuPayload(name: string = RICH_MENU_NAME): messagingApi.RichMenuRequest {
  return {
    size: {
      width: 2500,
      height: 843,
    },
    selected: true,
    name,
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

  const imageBuffer = fs.readFileSync(imagePath);
  const targetName = computeRichMenuName(imageBuffer);

  const client = new messagingApi.MessagingApiClient({
    channelAccessToken: env.LINE_CHANNEL_ACCESS_TOKEN,
  });
  const blobClient = new messagingApi.MessagingApiBlobClient({
    channelAccessToken: env.LINE_CHANNEL_ACCESS_TOKEN,
  });

  const existing = await client.getRichMenuList();
  const managed = (existing.richmenus ?? []).filter(
    (menu) => menu.name === RICH_MENU_NAME || menu.name.startsWith(`${RICH_MENU_NAME} (`)
  );
  const matching = managed.filter((menu) => menu.name === targetName);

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

  for (const menu of managed) {
    await client.deleteRichMenu(menu.richMenuId);
    console.log(`[RichMenu] Deleted previous rich menu: ${menu.richMenuId}`);
  }

  const { richMenuId } = await client.createRichMenu(buildRichMenuPayload(targetName));

  await blobClient.setRichMenuImage(
    richMenuId,
    new Blob([new Uint8Array(imageBuffer)], { type: 'image/png' })
  );

  await client.setDefaultRichMenu(richMenuId);
  console.log(`[RichMenu] Created and set as default: ${richMenuId} (${targetName})`);
  return richMenuId;
}
