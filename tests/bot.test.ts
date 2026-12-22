import assert from 'node:assert/strict';
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { describe, expect, it } from 'vitest';
import type { messagingApi, webhook } from '@line/bot-sdk';
import { createApp } from '../src/app';
import { loadCatalog } from '../src/config/catalog';
import { loadEnv } from '../src/config/env';
import { BotDatabase } from '../src/db/database';
import { createLineEventHandler } from '../src/line/handler';
import {
  buildRichMenuPayload,
  computeRichMenuName,
  resolveRichMenuImagePath,
} from '../src/line/richMenu';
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
    TUTOR_NAME: 'พี่หวาน',
    TUTOR_LINE_ID: '',
    TUTOR_LINE_URL: 'https://line.me/ti/p/yRyvWzG7jE',
    PROMPTPAY_ID: '0812345678',
    PAYMENT_ACCOUNT_NUMBER: '237-1-35993-4',
    PROMPTPAY_ACCOUNT_NAME: 'ขวัญธิดา เลียวพานิช',
    PAYMENT_IMAGE_PATH: './assets/payment-qr.jpg',
    SLIP_PROVIDER: 'mock',
    VERIFY_RECEIVER_NAME: 'ขวัญธิดา',
    DATABASE_PATH: ':memory:',
    ...overrides,
  });
}

describe('PromptPay QR & signing', () => {
  it('generates valid PromptPay payload and PNG buffer', async () => {
    const payload = buildPromptPayPayload('0812345678', 39);
    expect(payload).toContain('000201');
    expect(payload).toContain('39.00');

    const png = await generatePromptPayQrPng('0812345678', 39);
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
      VERIFY_RECEIVER_NAME: 'ขวัญธิดา',
    });

    const mockFetch: FetchLike = async () =>
      new Response(
        JSON.stringify({
          success: true,
          data: {
            transRef: 'REF-SLIPOK-001',
            amount: 59,
            transTimestamp: new Date().toISOString(),
            receiver: { displayName: 'น.ส. ขวัญธิดา เลียวพานิช' },
          },
        }),
        { status: 200, headers: { 'Content-Type': 'application/json' } }
      );

    const verifier = new SlipVerifier(env, mockFetch);
    const result = await verifier.verify({
      imageBuffer: Buffer.from('fake-slip'),
      expectedAmount: 59,
      orderId: 'ORD-1',
    });

    expect(result.ok).toBe(true);
    if (result.ok) {
      expect(result.transRef).toBe('REF-SLIPOK-001');
      expect(result.paidAmount).toBe(59);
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
            amount: 39,
            transTimestamp: new Date().toISOString(),
            receiver: { displayName: 'น.ส. ขวัญธิดา เลียวพานิช' },
          },
        }),
        { status: 200 }
      );

    const verifier = new SlipVerifier(env, mockFetch);
    const result = await verifier.verify({
      imageBuffer: Buffer.from('fake-slip'),
      expectedAmount: 59,
      orderId: 'ORD-2',
    });

    expect(result.ok).toBe(false);
    if (!result.ok) {
      expect(result.reason).toBe('amount_mismatch');
    }
  });

  it('sends valid multipart body with PNG detection, trims SlipOK credentials, and reports error codes', async () => {
    const env = createTestEnv({
      SLIP_PROVIDER: 'slipok',
      SLIPOK_BRANCH_ID: ' 12345 ',
      SLIPOK_API_KEY: ' api-key ',
    });

    let capturedUrl = '';
    let capturedHeaders: Record<string, string> = {};
    let capturedBodyText = '';

    const mockFetch: FetchLike = async (url, init) => {
      capturedUrl = String(url);
      capturedHeaders = (init?.headers ?? {}) as Record<string, string>;
      capturedBodyText = Buffer.from(init?.body as Uint8Array).toString('utf-8');
      return new Response(
        JSON.stringify({
          success: false,
          code: 1014,
          message: 'บัญชีผู้รับไม่ตรง',
        }),
        { status: 400, headers: { 'Content-Type': 'application/json' } }
      );
    };

    const pngHeader = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
    const verifier = new SlipVerifier(env, mockFetch);
    const result = await verifier.verify({
      imageBuffer: pngHeader,
      expectedAmount: 39,
      orderId: 'ORD-PNG',
    });

    expect(capturedUrl).toBe('https://api.slipok.com/api/line/apikey/12345');
    expect(capturedHeaders['x-authorization']).toBe('api-key');
    expect(capturedHeaders['Content-Type']).toContain('multipart/form-data; boundary=');
    expect(Number(capturedHeaders['Content-Length'])).toBeGreaterThan(0);
    expect(capturedBodyText).toContain('name="files"; filename="slip.png"');
    expect(capturedBodyText).toContain('Content-Type: image/png');
    expect(capturedBodyText).toContain('name="log"\r\n\r\ntrue');
    expect(capturedBodyText).toContain('name="amount"\r\n\r\n39');

    expect(result.ok).toBe(false);
    if (!result.ok) {
      expect(result.reason).toBe('receiver_mismatch');
    }
  });

  it('includes SlipOK error code on provider_error responses', async () => {
    const env = createTestEnv({
      SLIP_PROVIDER: 'slipok',
      SLIPOK_BRANCH_ID: '12345',
      SLIPOK_API_KEY: 'api-key',
    });

    const mockFetch: FetchLike = async () =>
      new Response(
        JSON.stringify({
          success: false,
          code: 1000,
          message: 'กรุณาใส่ข้อมูลให้ถูกต้อง',
        }),
        { status: 400 }
      );

    const verifier = new SlipVerifier(env, mockFetch);
    const result = await verifier.verify({
      imageBuffer: Buffer.from('fake-slip'),
      expectedAmount: 39,
      orderId: 'ORD-ERR',
    });

    expect(result.ok).toBe(false);
    if (!result.ok) {
      expect(result.reason).toBe('provider_error');
      expect(result.message).toBe('กรุณาใส่ข้อมูลให้ถูกต้อง (รหัส 1000)');
    }
  });

  it('accepts English/masked SlipOK receiver when account digits match and rejects wrong receiver', async () => {
    const env = createTestEnv({
      SLIP_PROVIDER: 'slipok',
      SLIPOK_BRANCH_ID: '12345',
      SLIPOK_API_KEY: 'api-key',
      PAYMENT_ACCOUNT_NUMBER: '237-1-35993-4',
      VERIFY_RECEIVER_NAME: 'ขวัญธิดา',
    });

    const englishWithMatchingAcc: FetchLike = async () =>
      new Response(
        JSON.stringify({
          success: true,
          data: {
            transRef: 'REF-EN-ACC',
            amount: 39,
            transTimestamp: new Date().toISOString(),
            receiver: {
              displayName: 'KHWANTHIDA L',
              account: { value: 'xxx-x-x5993-x' },
            },
          },
        }),
        { status: 200 }
      );

    const passRes = await new SlipVerifier(env, englishWithMatchingAcc).verify({
      imageBuffer: Buffer.from('fake-slip'),
      expectedAmount: 39,
      orderId: 'ORD-EN',
    });
    expect(passRes.ok).toBe(true);

    const truncatedThai: FetchLike = async () =>
      new Response(
        JSON.stringify({
          success: true,
          data: {
            transRef: 'REF-TRUNC',
            amount: 39,
            transTimestamp: new Date().toISOString(),
            receiver: { displayName: 'ด.ญ. ขวัญธ...' },
          },
        }),
        { status: 200 }
      );

    const truncRes = await new SlipVerifier(env, truncatedThai).verify({
      imageBuffer: Buffer.from('fake-slip'),
      expectedAmount: 39,
      orderId: 'ORD-TRUNC',
    });
    expect(truncRes.ok).toBe(true);

    const wrongReceiver: FetchLike = async () =>
      new Response(
        JSON.stringify({
          success: true,
          data: {
            transRef: 'REF-WRONG',
            amount: 39,
            transTimestamp: new Date().toISOString(),
            receiver: {
              displayName: 'นาย สมชาย ใจดี',
              account: { value: 'xxx-x-x1111-x' },
            },
          },
        }),
        { status: 200 }
      );

    const failRes = await new SlipVerifier(env, wrongReceiver).verify({
      imageBuffer: Buffer.from('fake-slip'),
      expectedAmount: 39,
      orderId: 'ORD-WRONG',
    });
    expect(failRes.ok).toBe(false);
    if (!failRes.ok) {
      expect(failRes.reason).toBe('receiver_mismatch');
    }
  });

  it('accepts TrueMoney PromptPay slips (abbreviated English name + PromptPay e-Wallet proxy) and rejects unrelated e-Wallet with same 00499 prefix', async () => {
    const defaultEnv = loadEnv({
      LINE_CHANNEL_ACCESS_TOKEN: 'test-token',
      LINE_CHANNEL_SECRET: 'test-secret',
      SLIP_PROVIDER: 'slipok',
      SLIPOK_BRANCH_ID: '12345',
      SLIPOK_API_KEY: 'api-key',
    });

    // 1. TrueMoney PromptPay slip with "Miss Kwanthida L" and NO proxy/account returned (matched via default English name)
    const trueMoneyNameOnly: FetchLike = async () =>
      new Response(
        JSON.stringify({
          success: true,
          data: {
            transRef: '50061694212836',
            amount: 39,
            transTimestamp: new Date().toISOString(),
            receiver: { displayName: 'Miss Kwanthida L' },
          },
        }),
        { status: 200 }
      );

    const res1 = await new SlipVerifier(defaultEnv, trueMoneyNameOnly).verify({
      imageBuffer: Buffer.from('truemoney-slip-1'),
      expectedAmount: 39,
      orderId: 'ORD-TMN-1',
    });
    expect(res1.ok).toBe(true);

    // 2. TrueMoney PromptPay slip when VERIFY_RECEIVER_NAME only has Thai name,
    //    receiver.account.value is masked/unrelated, and receiver.proxy.value has PromptPay e-Wallet ID
    const thaiOnlyEnv = createTestEnv({
      SLIP_PROVIDER: 'slipok',
      SLIPOK_BRANCH_ID: '12345',
      SLIPOK_API_KEY: 'api-key',
      PROMPTPAY_ID: '004999249722025',
      VERIFY_RECEIVER_NAME: 'ขวัญธิดา',
    });

    const trueMoneyWithProxy: FetchLike = async () =>
      new Response(
        JSON.stringify({
          success: true,
          data: {
            transRef: '50061694212837',
            amount: 39,
            transTimestamp: new Date().toISOString(),
            receiver: {
              displayName: 'Miss Kwanthida L',
              account: { value: 'xxx-x-xxxxx-x' },
              proxy: { value: '00499-924-972-2025' },
            },
          },
        }),
        { status: 200 }
      );

    const res2 = await new SlipVerifier(thaiOnlyEnv, trueMoneyWithProxy).verify({
      imageBuffer: Buffer.from('truemoney-slip-2'),
      expectedAmount: 39,
      orderId: 'ORD-TMN-2',
    });
    expect(res2.ok).toBe(true);

    // 3. Abbreviated surname matches full English VERIFY_RECEIVER_NAME ("Kwanthida Liaophanit")
    const fullEnglishEnv = createTestEnv({
      SLIP_PROVIDER: 'slipok',
      SLIPOK_BRANCH_ID: '12345',
      SLIPOK_API_KEY: 'api-key',
      VERIFY_RECEIVER_NAME: 'ขวัญธิดา,Kwanthida Liaophanit',
    });

    const res3 = await new SlipVerifier(fullEnglishEnv, trueMoneyNameOnly).verify({
      imageBuffer: Buffer.from('truemoney-slip-3'),
      expectedAmount: 39,
      orderId: 'ORD-TMN-3',
    });
    expect(res3.ok).toBe(true);

    // 4. Rejects an unrelated K+ e-Wallet that merely shares the "00499" prefix
    const unrelatedWallet: FetchLike = async () =>
      new Response(
        JSON.stringify({
          success: true,
          data: {
            transRef: '50061694212838',
            amount: 39,
            transTimestamp: new Date().toISOString(),
            receiver: {
              displayName: 'Mr Somchai J',
              proxy: { value: '00499-111-222-3333' },
            },
          },
        }),
        { status: 200 }
      );

    const res4 = await new SlipVerifier(defaultEnv, unrelatedWallet).verify({
      imageBuffer: Buffer.from('truemoney-slip-wrong'),
      expectedAmount: 39,
      orderId: 'ORD-TMN-WRONG',
    });
    expect(res4.ok).toBe(false);
    if (!res4.ok) {
      expect(res4.reason).toBe('receiver_mismatch');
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
            amount: { amount: 39 },
            receiver: { account: { name: { th: 'ขวัญธิดา เลียวพานิช' } } },
          },
        }),
        { status: 200 }
      );

    const verifier = new SlipVerifier(env, mockFetch);
    const result = await verifier.verify({
      imageBuffer: Buffer.from('fake-slip'),
      expectedAmount: 39,
      orderId: 'ORD-3',
    });

    expect(result.ok).toBe(false);
    if (!result.ok) {
      expect(result.reason).toBe('slip_expired');
    }
  });
});

describe('Tutor LINE Bot flows', () => {
  it('handles follow -> all 22 course chapters -> P Waan LINE button + QR image (without exposing LINE ID)', async () => {
    const env = createTestEnv({ TUTOR_LINE_ID: 'secret-line-id-should-never-show' });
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

    // 1. Follow event shows P'Waan intro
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
    expect(replies[0].messages).toHaveLength(3);
    expect(replies[0].messages[0].type).toBe('text');
    const welcomeText = (replies[0].messages[0] as messagingApi.TextMessage).text;
    expect(welcomeText).toContain('พี่หวาน');
    expect(welcomeText.match(/สวัสดีค่า/g)?.length).toBe(1);

    const review1 = replies[0].messages[1] as messagingApi.ImageMessage;
    const review2 = replies[0].messages[2] as messagingApi.ImageMessage;
    expect(review1.type).toBe('image');
    expect(review1.originalContentUrl).toBe('https://bot.example.com/assets/reviews/review-1.jpg');
    expect(review2.type).toBe('image');
    expect(review2.originalContentUrl).toBe('https://bot.example.com/assets/reviews/review-2.jpg');

    // 1b. Subsequent chat messages do NOT repeat the intro message
    await handleEvent({
      type: 'message',
      replyToken: 'rt-1b',
      timestamp: Date.now(),
      mode: 'active',
      source: { type: 'user', userId: 'U-100' },
      message: { type: 'text', id: 'm-1b', text: 'สวัสดีค่ะ' },
      webhookEventId: 'ev-1b',
      deliveryContext: { isRedelivery: false },
    } as webhook.MessageEvent);

    expect(replies).toHaveLength(2);
    expect(replies[1].messages).toHaveLength(1);
    expect(replies[1].messages[0].type).toBe('text');
    const hintText = (replies[1].messages[0] as messagingApi.TextMessage).text;
    expect(hintText).not.toContain('พี่ชื่อพี่หวาน');
    expect(hintText).toContain('เมนูด้านล่าง');
    expect(hintText).not.toContain('ปุ่มด้านล่างข้อความนี้');

    // 2. Menu courses shows the 3 Canva course poster cards across carousel bubbles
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

    const carousel = replies[2].messages[0] as messagingApi.FlexMessage;
    expect(carousel.contents.type).toBe('carousel');
    const carouselJson = JSON.stringify(carousel);
    expect(carouselJson).toContain('เริ่มต้น 100 บาท/ชม.');
    expect(carouselJson).not.toContain('#DB2777');
    expect(carouselJson).not.toContain('#831843');
    expect(carouselJson).not.toContain('#9D174D');
    expect(catalog.courseCards).toHaveLength(3);
    for (const card of catalog.courseCards) {
      expect(carouselJson).toContain(card.id);
      expect(carouselJson).toContain(`https://bot.example.com/assets/courses/${card.image}`);
    }

    // 3. Select a course poster card -> returns P'Waan LINE link + QR image
    await handleEvent({
      type: 'postback',
      replyToken: 'rt-3',
      timestamp: Date.now(),
      mode: 'active',
      source: { type: 'user', userId: 'U-100' },
      postback: { data: `action=select_course&courseId=${catalog.courseCards[0].id}` },
      webhookEventId: 'ev-3',
      deliveryContext: { isRedelivery: false },
    } as webhook.PostbackEvent);

    expect(replies[3].messages).toHaveLength(2);
    const contactJson = JSON.stringify(replies[3].messages[0]);
    expect(contactJson).toContain('https://line.me/ti/p/yRyvWzG7jE');
    expect(contactJson).toContain(catalog.courseCards[0].title);
    expect(contactJson).not.toContain('LINE ID');
    expect(contactJson).not.toContain('secret-line-id-should-never-show');
    expect(contactJson).not.toContain('#DB2777');

    const tutorQrMsg = replies[3].messages[1] as messagingApi.ImageMessage;
    expect(tutorQrMsg.type).toBe('image');
    expect(tutorQrMsg.originalContentUrl).toBe('https://bot.example.com/assets/tutor-line-qr');
    expect(tutorQrMsg.previewImageUrl).toBe('https://bot.example.com/assets/tutor-line-qr');
    db.close();
  });

  it('handles 2-file sheet purchase (ความน่าจะเป็น 59 บาท) -> custom payment card -> slip -> sends both Drive links & blocks duplicate slip', async () => {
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

    const probabilitySheet = catalog.sheets[1];
    expect(probabilitySheet.price).toBe(59);
    expect(probabilitySheet.driveUrls).toHaveLength(2);

    // 0. Menu sheets shows chapter-only headers, cover images, and 1-file vs 2-file price buttons
    await handleEvent({
      type: 'postback',
      replyToken: 'rt-menu-sheets',
      timestamp: Date.now(),
      mode: 'active',
      source: { type: 'user', userId: 'U-200' },
      postback: { data: 'action=menu_sheets' },
      webhookEventId: 'ev-s0',
      deliveryContext: { isRedelivery: false },
    } as webhook.PostbackEvent);

    const sheetsCarousel = replies[0].messages[0] as messagingApi.FlexMessage;
    expect(sheetsCarousel.contents.type).toBe('carousel');
    const sheetBubbles = (sheetsCarousel.contents as messagingApi.FlexCarousel).contents;
    expect(sheetBubbles).toHaveLength(3);
    const sheetsCarouselJson = JSON.stringify(sheetsCarousel);
    expect(sheetsCarouselJson).toContain('https://bot.example.com/assets/sheets/sheet-monomial.jpg');
    expect(sheetsCarouselJson).toContain('https://bot.example.com/assets/sheets/sheet-probability.png');
    expect(sheetsCarouselJson).toContain('https://bot.example.com/assets/sheets/sheet-trigonometry.jpg');
    expect(sheetsCarouselJson).toContain('ราคา 39 บาท');
    expect(sheetsCarouselJson).toContain('2 ชีทราคา 59 บาท');
    expect(sheetsCarouselJson).not.toContain('ชีทสรุป PDF');
    expect(sheetsCarouselJson).not.toContain('ไฟล์เอกสาร PDF พร้อมส่งผ่าน Google Drive');
    expect(sheetBubbles[0].header?.contents).toHaveLength(1);
    expect((sheetBubbles[0].header?.contents[0] as messagingApi.FlexText).text).toBe('เอกนาม');
    expect((sheetBubbles[1].header?.contents[0] as messagingApi.FlexText).text).toBe('ความน่าจะเป็น');
    expect((sheetBubbles[2].header?.contents[0] as messagingApi.FlexText).text).toBe('อัตราส่วนตรีโกณมิติ');
    replies.length = 0;

    // 1. User selects ความน่าจะเป็น (59 บาท)
    await handleEvent({
      type: 'postback',
      replyToken: 'rt-sheet',
      timestamp: Date.now(),
      mode: 'active',
      source: { type: 'user', userId: 'U-200' },
      postback: { data: `action=select_sheet&sheetId=${probabilitySheet.id}` },
      webhookEventId: 'ev-s1',
      deliveryContext: { isRedelivery: false },
    } as webhook.PostbackEvent);

    const pendingOrder = db.getLatestPendingOrder('U-200');
    expect(pendingOrder).toBeDefined();
    expect(pendingOrder?.amount).toBe(59);

    expect(replies[0].messages).toHaveLength(2);
    const paymentCard = replies[0].messages[0] as messagingApi.FlexMessage;
    expect(paymentCard.type).toBe('flex');
    expect((paymentCard.contents as messagingApi.FlexBubble).hero).toBeUndefined();
    const paymentCardJson = JSON.stringify(paymentCard);
    expect(paymentCardJson).toContain('59 บาท');
    expect(paymentCardJson).toContain('237-1-35993-4');

    const paymentImageMsg = replies[0].messages[1] as messagingApi.ImageMessage;
    expect(paymentImageMsg.type).toBe('image');
    expect(paymentImageMsg.originalContentUrl).toBe('https://bot.example.com/assets/payment-qr');
    expect(paymentImageMsg.previewImageUrl).toBe('https://bot.example.com/assets/payment-qr');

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

    expect(replies[1].messages).toHaveLength(2);
    const deliveredJson = JSON.stringify(replies[1].messages[0]);
    expect(deliveredJson).toContain(probabilitySheet.driveUrls[0].url);
    expect(deliveredJson).toContain(probabilitySheet.driveUrls[1].url);
    expect(deliveredJson).not.toContain('ขอบคุณ');

    const thankYouMsg = replies[1].messages[1] as messagingApi.TextMessage;
    expect(thankYouMsg.type).toBe('text');
    expect(thankYouMsg.text).toBe(
      'ขอบคุณที่มาอุดหนุนพี่หวานนะคะ ไว้โอกาสหน้ามาอุดหนุนใหม่นะคะ ร้ากเด้กๆน้า 🩷'
    );
    expect(db.getOrderById(pendingOrder!.id)?.status).toBe('paid');

    // 3. User starts another order (เอกนาม 39 บาท) and tries to reuse the EXACT SAME slip image
    await handleEvent({
      type: 'postback',
      replyToken: 'rt-sheet-2',
      timestamp: Date.now(),
      mode: 'active',
      source: { type: 'user', userId: 'U-200' },
      postback: { data: `action=select_sheet&sheetId=${catalog.sheets[0].id}` },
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
    expect(rejectedJson).not.toContain(catalog.sheets[0].driveUrls[0].url);
    db.close();
  });

  it('falls back to RENDER_EXTERNAL_URL when PUBLIC_BASE_URL is empty', () => {
    const renderEnv = loadEnv({
      RENDER_EXTERNAL_URL: 'https://tutor-bot.onrender.com/',
    });
    expect(renderEnv.PUBLIC_BASE_URL).toBe('https://tutor-bot.onrender.com');
  });

  it('serves custom payment card image and signed PromptPay QR PNG over HTTP', async () => {
    const env = createTestEnv();
    const catalog = loadCatalog();
    const db = new BotDatabase(':memory:');
    const order = db.createPendingOrder('U-300', catalog.sheets[0].id, catalog.sheets[0].title, 39);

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

      const cardRes = await fetch(`${baseUrl}/assets/payment-qr`);
      expect(cardRes.status).toBe(200);
      expect(cardRes.headers.get('content-type')).toContain('image/jpeg');

      const tutorQrRes = await fetch(`${baseUrl}/assets/tutor-line-qr`);
      expect(tutorQrRes.status).toBe(200);
      expect(tutorQrRes.headers.get('content-type')).toContain('image/jpeg');

      const review1Res = await fetch(`${baseUrl}/assets/reviews/review-1.jpg`);
      expect(review1Res.status).toBe(200);
      expect(review1Res.headers.get('content-type')).toContain('image/jpeg');

      const review2Res = await fetch(`${baseUrl}/assets/reviews/review-2.jpg`);
      expect(review2Res.status).toBe(200);
      expect(review2Res.headers.get('content-type')).toContain('image/jpeg');

      const badReviewRes = await fetch(`${baseUrl}/assets/reviews/secret.txt`);
      expect(badReviewRes.status).toBe(400);

      for (const card of catalog.courseCards) {
        const courseImgRes = await fetch(`${baseUrl}/assets/courses/${card.image}`);
        expect(courseImgRes.status).toBe(200);
        expect(courseImgRes.headers.get('content-type')).toContain('image/jpeg');
      }
      const badCourseImgRes = await fetch(`${baseUrl}/assets/courses/secret.txt`);
      expect(badCourseImgRes.status).toBe(400);

      for (const sheet of catalog.sheets) {
        if (sheet.coverImage) {
          const sheetImgRes = await fetch(`${baseUrl}/assets/sheets/${sheet.coverImage}`);
          expect(sheetImgRes.status).toBe(200);
          expect(sheetImgRes.headers.get('content-type')).toMatch(/^image\/(jpeg|png)/);
        }
      }
      const badSheetImgRes = await fetch(`${baseUrl}/assets/sheets/secret.txt`);
      expect(badSheetImgRes.status).toBe(400);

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

  it('builds valid LINE Rich Menu payload with chatBarText within 14 chars, image hash name, and <= 1 MB image asset', () => {
    const versionedName = computeRichMenuName(Buffer.from('pastel-pink-white'));
    const menu = buildRichMenuPayload(versionedName);
    expect(menu.name).toMatch(/^Tutor Main Menu \([a-f0-9]{8}\)$/);
    expect(menu.chatBarText.length).toBeLessThanOrEqual(14);
    expect(menu.size).toEqual({ width: 2500, height: 1686 });
    expect(menu.areas).toHaveLength(2);
    expect(menu.areas[0].bounds).toEqual({ x: 0, y: 0, width: 1250, height: 843 });
    expect(menu.areas[1].bounds).toEqual({ x: 1250, y: 0, width: 1250, height: 843 });

    const richMenuImagePath = resolveRichMenuImagePath();
    const stat = fs.statSync(richMenuImagePath);
    expect(stat.size).toBeGreaterThan(0);
    expect(stat.size).toBeLessThanOrEqual(1024 * 1024);
  });
});
