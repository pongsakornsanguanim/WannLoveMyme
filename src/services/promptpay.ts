import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import generatePayload from 'promptpay-qr';
import QRCode from 'qrcode';
import type { AppEnv } from '../config/env';

export function buildPromptPayPayload(promptPayId: string, amount: number): string {
  const sanitizedId = promptPayId.replace(/[^0-9]/g, '');
  if (!sanitizedId) {
    throw new Error('Invalid PROMPTPAY_ID: must contain digits');
  }
  return generatePayload(sanitizedId, { amount });
}

export async function generatePromptPayQrPng(
  promptPayId: string,
  amount: number
): Promise<Buffer> {
  const payload = buildPromptPayPayload(promptPayId, amount);
  return QRCode.toBuffer(payload, {
    type: 'png',
    width: 600,
    margin: 2,
    errorCorrectionLevel: 'M',
  });
}

export function signOrderToken(orderId: string, secret: string): string {
  const key = secret || 'dev-qr-signing-secret';
  return crypto.createHmac('sha256', key).update(orderId).digest('hex').slice(0, 16);
}

export function verifyOrderToken(orderId: string, token: string, secret: string): boolean {
  const expected = signOrderToken(orderId, secret);
  if (token.length !== expected.length) {
    return false;
  }
  return crypto.timingSafeEqual(Buffer.from(token), Buffer.from(expected));
}

export function buildQrImageUrl(
  publicBaseUrl: string,
  orderId: string,
  signingSecret: string
): string | null {
  if (!publicBaseUrl || !publicBaseUrl.startsWith('https://')) {
    return null;
  }
  const sig = signOrderToken(orderId, signingSecret);
  return `${publicBaseUrl}/qr/${encodeURIComponent(orderId)}/${sig}.png`;
}

export interface PaymentImageResolution {
  url: string | null;
  isCustomCard: boolean;
}

export function resolvePaymentImageUrl(
  env: AppEnv,
  orderId: string
): PaymentImageResolution {
  if (!env.PUBLIC_BASE_URL || !env.PUBLIC_BASE_URL.startsWith('https://')) {
    return { url: null, isCustomCard: false };
  }

  if (env.PAYMENT_IMAGE_PATH) {
    const resolved = path.resolve(env.PAYMENT_IMAGE_PATH);
    if (fs.existsSync(resolved)) {
      return {
        url: `${env.PUBLIC_BASE_URL}/assets/payment-qr`,
        isCustomCard: true,
      };
    }
  }

  if (env.PROMPTPAY_ID.replace(/[^0-9]/g, '')) {
    const qrUrl = buildQrImageUrl(
      env.PUBLIC_BASE_URL,
      orderId,
      env.QR_SIGNING_SECRET || env.LINE_CHANNEL_SECRET
    );
    return { url: qrUrl, isCustomCard: false };
  }

  return { url: null, isCustomCard: false };
}
