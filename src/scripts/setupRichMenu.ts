import { assertLineCredentials, loadEnv } from '../config/env';
import { ensureRichMenu } from '../line/richMenu';

async function main() {
  const env = loadEnv();
  assertLineCredentials(env);
  await ensureRichMenu(env, { force: true });
}

main().catch((err) => {
  console.error('Failed to setup Rich Menu:', err);
  process.exit(1);
});
