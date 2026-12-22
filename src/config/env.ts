import dotenv from 'dotenv';
import { z } from 'zod';

dotenv.config();

const EnvSchema = z.object({
  LINE_CHANNEL_ACCESS_TOKEN: z.string().default(''),
  LINE_CHANNEL_SECRET: z.string().default(''),
  PORT: z.coerce.number().int().positive().default(3000),
  PUBLIC_BASE_URL: z
    .string()
    .default('')
    .transform((v) => v.replace(/\/+$/, '')),
  RENDER_EXTERNAL_URL: z
    .string()
    .default('')
    .transform((v) => v.replace(/\/+$/, '')),
  AUTO_SETUP_RICH_MENU: z
    .enum(['true', 'false'])
    .default('true')
    .transform((v) => v === 'true'),
  TUTOR_NAME: z.string().min(1).default('พี่หวาน'),
  TUTOR_LINE_ID: z.string().default(''),
  TUTOR_LINE_URL: z.string().url().default('https://line.me/ti/p/yRyvWzG7jE'),
  PROMPTPAY_ID: z.string().default('004999249722025'),
  PAYMENT_ACCOUNT_NUMBER: z.string().default('237-1-35993-4'),
  PROMPTPAY_ACCOUNT_NAME: z.string().min(1).default('ขวัญธิดา เลียวพานิช'),
  PAYMENT_IMAGE_PATH: z.string().default('./assets/payment-qr.jpg'),
  SLIP_PROVIDER: z.enum(['mock', 'slipok', 'easyslip']).default('mock'),
  SLIPOK_BRANCH_ID: z.string().default(''),
  SLIPOK_API_KEY: z.string().default(''),
  EASYSLIP_API_KEY: z.string().default(''),
  VERIFY_RECEIVER_NAME: z.string().default('ขวัญธิดา,Kwanthida,Khwanthida'),
  SLIP_MAX_AGE_MINUTES: z.coerce.number().int().nonnegative().default(1440),
  DATABASE_PATH: z.string().default('./data/bot.sqlite'),
  QR_SIGNING_SECRET: z.string().default(''),
});

export type AppEnv = z.infer<typeof EnvSchema>;

export function loadEnv(source: Record<string, string | undefined> = process.env): AppEnv {
  const parsed = EnvSchema.parse(source);
  return {
    ...parsed,
    PUBLIC_BASE_URL: parsed.PUBLIC_BASE_URL || parsed.RENDER_EXTERNAL_URL,
  };
}

export function assertLineCredentials(env: AppEnv): void {
  if (!env.LINE_CHANNEL_ACCESS_TOKEN || !env.LINE_CHANNEL_SECRET) {
    throw new Error(
      'Missing LINE_CHANNEL_ACCESS_TOKEN or LINE_CHANNEL_SECRET. Please check your .env file.'
    );
  }
}
