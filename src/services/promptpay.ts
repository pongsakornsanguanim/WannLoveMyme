import crypto from 'node:crypto';
import generatePayload from 'promptpay-qr';
import QRCode from 'qrcode';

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
