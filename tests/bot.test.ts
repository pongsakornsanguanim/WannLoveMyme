import assert from 'node:assert/strict';
import http from 'node:http';
import { describe, expect, it } from 'vitest';
import type { messagingApi, webhook } from '@line/bot-sdk';
import { createApp } from '../src/app';
import { loadCatalog } from '../src/config/catalog';
import { loadEnv } from '../src/config/env';
import { BotDatabase } from '../src/db/database';
import { createLineEventHandler } from '../src/line/handler';
import {
  buildPromptPayPayload,
  buildQrImageUrl,
  generatePromptPayQrPng,
  signOrderToken,
  verifyOrderToken,
} from '../src/services/promptpay';
import { SlipVerifier, type FetchLike } from '../src/services/slipVerifier';

function createTestEnv(overrides: Record<string, string> = {}) {
  return loadEnv({
    LINE_CHANNEL_ACCESS_TOKEN: 'test-token',
    LINE_CHANNEL_SECRET: 'test-secret',
    PUBLIC_BASE_URL: 'https://bot.example.com',
    TUTOR_NAME: 'พี่วิน ติวเตอร์',
    TUTOR_LINE_ID: '@win_tutor',
    TUTOR_LINE_URL: 'https://line.me/ti/p/~win_tutor',
    PROMPTPAY_ID: '0812345678',
    PROMPTPAY_ACCOUNT_NAME: 'นายวิน ติวเตอร์',
    SLIP_PROVIDER: 'mock',
    DATABASE_PATH: ':memory:',
    ...overrides,
  });
}

describe('PromptPay QR & signing', () => {
  it('generates valid PromptPay payload and PNG buffer', async () => {
    const payload = buildPromptPayPayload('0812345678', 79);
    expect(payload).toContain('000201');
    expect(payload).toContain('79.00');

    const png = await generatePromptPayQrPng('0812345678', 79);
    // PNG magic header: 89 50 4E 47
    expect(png.subarray(0, 4).toString('hex')).toBe('89504e47');
  });

  it('signs and verifies QR URL tokens', () => {
    const token = signOrderToken('ORD-1234', 'secret-key');
    expect(verifyOrderToken('ORD-1234', token, 'secret-key')).toBe(true);
    expect(verifyOrderToken('ORD-9999', token, 'secret-key')).toBe(false);
    expect(
      buildQrImageUrl('https://bot.example.com', 'ORD-1234', 'secret-key')
    ).toBe(`https://bot.example.com/qr/ORD-1234/${token}.png`);
    expect(buildQrImageUrl('http://localhost:3000', 'ORD-1234', 'secret-key')).toBeNull();
  });
});

describe('SlipVerifier', () => {
  it('verifies SlipOK success and validates receiver & amount', async () => {
    const env = createTestEnv({
      SLIP_PROVIDER: 'slipok',
      SLIPOK_BRANCH_ID: '12345',
      SLIPOK_API_KEY: 'api-key',
      VERIFY_RECEIVER_NAME: 'วิน',
    });

    const mockFetch: FetchLike = async () =>
      new Response(
        JSON.stringify({
          success: true,
          data: {
            transRef: 'REF-SLIPOK-001',
            amount: 89,
            transTimestamp: new Date().toISOString(),
            receiver: { displayName: 'นายวิน ติวเตอร์' },
          },
        }),
        { status: 200, headers: { 'Content-Type': 'application/json' } }
      );

    const verifier = new SlipVerifier(env, mockFetch);
    const result = await verifier.verify({
      imageBuffer: Buffer.from('fake-slip'),
      expectedAmount: 89,
      orderId: 'ORD-1',
    });

    expect(result.ok).toBe(true);
    if (result.ok) {
      expect(result.transRef).toBe('REF-SLIPOK-001');
      expect(result.paidAmount).toBe(89);
    }
  });

  it('rejects underpaid slip from SlipOK', async () => {
    const env = createTestEnv({
      SLIP_PROVIDER: 'slipok',
      SLIPOK_BRANCH_ID: '12345',
      SLIPOK_API_KEY: 'api-key',
    });

    const mockFetch: FetchLike = async () =>
      new Response(
        JSON.stringify({
          success: true,
          data: {
            transRef: 'REF-UNDERPAID',
            amount: 50,
            transTimestamp: new Date().toISOString(),
          },
        }),
        { status: 200 }
      );

    const verifier = new SlipVerifier(env, mockFetch);
    const result = await verifier.verify({
      imageBuffer: Buffer.from('fake-slip'),
      expectedAmount: 99,
      orderId: 'ORD-2',
    });

    expect(result.ok).toBe(false);
    if (!result.ok) {
      expect(result.reason).toBe('amount_mismatch');
    }
  });

  it('handles EasySlip response and expired slip check', async () => {
    const env = createTestEnv({
      SLIP_PROVIDER: 'easyslip',
      EASYSLIP_API_KEY: 'easy-key',
      SLIP_MAX_AGE_MINUTES: '60',
    });

    const oldDate = new Date(Date.now() - 3 * 60 * 60 * 1000).toISOString();
    const mockFetch: FetchLike = async () =>
      new Response(
        JSON.stringify({
          status: 200,
          data: {
            transRef: 'EASY-OLD-1',
            date: oldDate,
            amount: { amount: 79 },
            receiver: { account: { name: { th: 'นายวิน' } } },
          },
        }),
        { status: 200 }
      );

    const verifier = new SlipVerifier(env, mockFetch);
    const result = await verifier.verify({
      imageBuffer: Buffer.from('fake-slip'),
      expectedAmount: 79,
      orderId: 'ORD-3',
    });

    expect(result.ok).toBe(false);
    if (!result.ok) {
      expect(result.reason).toBe('slip_expired');
    }
  });
});

describe('Tutor LINE Bot flows', () => {
  it('handles follow -> course selection -> tutor LINE link', async () => {
    const env = createTestEnv();
    const catalog = loadCatalog();
    const db = new BotDatabase(':memory:');
    const replies: Array<{ replyToken: string; messages: messagingApi.Message[] }> = [];

    const handleEvent = createLineEventHandler({
      env,
      catalog,
      db,
      slipVerifier: new SlipVerifier(env),
      replyMessage: async (replyToken, messages) => {
        replies.push({ replyToken, messages });
      },
      downloadMessageContent: async () => Buffer.from('img'),
    });

    // 1. Follow event
    await handleEvent({
      type: 'follow',
      replyToken: 'rt-1',
      timestamp: Date.now(),
      mode: 'active',
      source: { type: 'user', userId: 'U-100' },
      webhookEventId: 'ev-1',
      deliveryContext: { isRedelivery: false },
    } as webhook.FollowEvent);

    expect(replies).toHaveLength(1);
    expect(replies[0].messages[0].type).toBe('flex');

    // 2. Menu courses
    await handleEvent({
      type: 'postback',
      replyToken: 'rt-2',
      timestamp: Date.now(),
      mode: 'active',
      source: { type: 'user', userId: 'U-100' },
      postback: { data: 'action=menu_courses' },
      webhookEventId: 'ev-2',
      deliveryContext: { isRedelivery: false },
    } as webhook.PostbackEvent);

    expect(replies).toHaveLength(2);
    const carousel = replies[1].messages[0] as messagingApi.FlexMessage;
    expect(carousel.contents.type).toBe('carousel');

    // 3. Select a course chapter
    await handleEvent({
      type: 'postback',
      replyToken: 'rt-3',
      timestamp: Date.now(),
      mode: 'active',
      source: { type: 'user', userId: 'U-100' },
      postback: { data: `action=select_course&courseId=${catalog.courses[0].id}` },
      webhookEventId: 'ev-3',
      deliveryContext: { isRedelivery: false },
    } as webhook.PostbackEvent);

    const contactJson = JSON.stringify(replies[2].messages[0]);
    expect(contactJson).toContain(env.TUTOR_LINE_URL);
    expect(contactJson).toContain(catalog.courses[0].title);
    db.close();
  });

  it('handles sheet purchase -> QR payment -> slip verification -> Drive link & blocks duplicate slip', async () => {
    const env = createTestEnv();
    const catalog = loadCatalog();
    const db = new BotDatabase(':memory:');
    const replies: Array<{ replyToken: string; messages: messagingApi.Message[] }> = [];
    const sampleSlipBytes = Buffer.from('unique-slip-image-bytes-001');

    const handleEvent = createLineEventHandler({
      env,
      catalog,
      db,
      slipVerifier: new SlipVerifier(env),
      replyMessage: async (replyToken, messages) => {
        replies.push({ replyToken, messages });
      },
      downloadMessageContent: async () => sampleSlipBytes,
    });

    const targetSheet = catalog.sheets[0];

    // 1. User selects a sheet
    await handleEvent({
      type: 'postback',
      replyToken: 'rt-sheet',
      timestamp: Date.now(),
      mode: 'active',
      source: { type: 'user', userId: 'U-200' },
      postback: { data: `action=select_sheet&sheetId=${targetSheet.id}` },
      webhookEventId: 'ev-s1',
      deliveryContext: { isRedelivery: false },
    } as webhook.PostbackEvent);

    const pendingOrder = db.getLatestPendingOrder('U-200');
    expect(pendingOrder).toBeDefined();
    expect(pendingOrder?.amount).toBe(targetSheet.price);

    const paymentJson = JSON.stringify(replies[0].messages[0]);
    expect(paymentJson).toContain(`${targetSheet.price} บาท`);
    expect(paymentJson).toContain('https://bot.example.com/qr/');

    // 2. User sends payment slip image
    await handleEvent({
      type: 'message',
      replyToken: 'rt-slip',
      timestamp: Date.now(),
      mode: 'active',
      source: { type: 'user', userId: 'U-200' },
      message: { type: 'image', id: 'msg-img-1', contentProvider: { type: 'line' } },
      webhookEventId: 'ev-s2',
      deliveryContext: { isRedelivery: false },
    } as webhook.MessageEvent);

    const deliveredJson = JSON.stringify(replies[1].messages[0]);
    expect(deliveredJson).toContain(targetSheet.driveUrl);
    expect(db.getOrderById(pendingOrder!.id)?.status).toBe('paid');

    // 3. User starts another order and tries to reuse the EXACT SAME slip image
    await handleEvent({
      type: 'postback',
      replyToken: 'rt-sheet-2',
      timestamp: Date.now(),
      mode: 'active',
      source: { type: 'user', userId: 'U-200' },
      postback: { data: `action=select_sheet&sheetId=${catalog.sheets[1].id}` },
      webhookEventId: 'ev-s3',
      deliveryContext: { isRedelivery: false },
    } as webhook.PostbackEvent);

    await handleEvent({
      type: 'message',
      replyToken: 'rt-slip-dup',
      timestamp: Date.now(),
      mode: 'active',
      source: { type: 'user', userId: 'U-200' },
      message: { type: 'image', id: 'msg-img-2', contentProvider: { type: 'line' } },
      webhookEventId: 'ev-s4',
      deliveryContext: { isRedelivery: false },
    } as webhook.MessageEvent);

    const rejectedJson = JSON.stringify(replies[3].messages[0]);
    expect(rejectedJson).toContain('สลิปนี้ถูกใช้งานไปแล้ว');
    expect(rejectedJson).not.toContain(catalog.sheets[1].driveUrl);
    db.close();
  });

  it('falls back to RENDER_EXTERNAL_URL when PUBLIC_BASE_URL is empty', () => {
    const renderEnv = loadEnv({
      RENDER_EXTERNAL_URL: 'https://tutor-bot.onrender.com/',
    });
    expect(renderEnv.PUBLIC_BASE_URL).toBe('https://tutor-bot.onrender.com');
  });

  it('serves signed PromptPay QR PNG over HTTP and rejects invalid signatures', async () => {
    const env = createTestEnv();
    const catalog = loadCatalog();
    const db = new BotDatabase(':memory:');
    const order = db.createPendingOrder('U-300', catalog.sheets[0].id, catalog.sheets[0].title, 79);

    const app = createApp({
      env,
      catalog,
      db,
      slipVerifier: new SlipVerifier(env),
      skipLineMiddleware: true,
      replyMessage: async () => undefined,
      downloadMessageContent: async () => Buffer.from('img'),
    });

    const server = await new Promise<http.Server>((resolve) => {
      const s = app.listen(0, () => resolve(s));
    });

    try {
      const address = server.address();
      assert(address && typeof address === 'object');
      const baseUrl = `http://127.0.0.1:${address.port}`;

      const sig = signOrderToken(order.id, env.LINE_CHANNEL_SECRET);
      const qrRes = await fetch(`${baseUrl}/qr/${order.id}/${sig}.png`);
      expect(qrRes.status).toBe(200);
      expect(qrRes.headers.get('content-type')).toContain('image/png');
      const buf = Buffer.from(await qrRes.arrayBuffer());
      expect(buf.subarray(0, 4).toString('hex')).toBe('89504e47');

      const badRes = await fetch(`${baseUrl}/qr/${order.id}/badsignature1234.png`);
      expect(badRes.status).toBe(403);
    } finally {
      await new Promise<void>((resolve) => server.close(() => resolve()));
      db.close();
    }
  });
});
