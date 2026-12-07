import { loadCatalog } from './config/catalog';
import { assertLineCredentials, loadEnv } from './config/env';
import { BotDatabase } from './db/database';
import { ensureRichMenu } from './line/richMenu';
import { SlipVerifier } from './services/slipVerifier';
import { createApp } from './app';

async function main() {
  const env = loadEnv();
  assertLineCredentials(env);

  const catalog = loadCatalog();
  const db = new BotDatabase(env.DATABASE_PATH);
  const slipVerifier = new SlipVerifier(env);

  const app = createApp({ env, catalog, db, slipVerifier });

  const server = app.listen(env.PORT, () => {
    console.log(`Tutor LINE Bot listening on port ${env.PORT}`);
    console.log(`Slip provider: ${env.SLIP_PROVIDER}`);
    if (!env.PUBLIC_BASE_URL || !env.PUBLIC_BASE_URL.startsWith('https://')) {
      console.warn(
        'Warning: PUBLIC_BASE_URL is not HTTPS. PromptPay QR images will not appear in LINE Flex Messages until PUBLIC_BASE_URL is set to an HTTPS URL.'
      );
    } else {
      console.log(`Public Base URL: ${env.PUBLIC_BASE_URL}`);
    }
  });

  if (env.AUTO_SETUP_RICH_MENU) {
    ensureRichMenu(env, { force: false }).catch((err) => {
      console.error('[RichMenu] Auto-setup failed (bot webhook still running):', err);
    });
  }

  const shutdown = () => {
    server.close(() => {
      db.close();
      process.exit(0);
    });
  };

  process.on('SIGINT', shutdown);
  process.on('SIGTERM', shutdown);
}

main();
