import type { Readable } from 'node:stream';
import type { messagingApi, webhook } from '@line/bot-sdk';
import {
  type Catalog,
  findCourseById,
  findSheetById,
} from '../config/catalog';
import type { AppEnv } from '../config/env';
import type { BotDatabase } from '../db/database';
import { buildQrImageUrl } from '../services/promptpay';
import type { SlipVerifier } from '../services/slipVerifier';
import {
  buildCoursesCarouselMessage,
  buildPaymentMessage,
  buildSheetDeliveredMessage,
  buildSheetsCarouselMessage,
  buildSlipRejectedMessage,
  buildTutorContactMessage,
  buildWelcomeMessages,
} from './messages';

export interface LineHandlerDeps {
  env: AppEnv;
  catalog: Catalog;
  db: BotDatabase;
  slipVerifier: SlipVerifier;
  replyMessage: (replyToken: string, messages: messagingApi.Message[]) => Promise<unknown>;
  downloadMessageContent: (messageId: string) => Promise<Buffer>;
}

export async function readableToBuffer(stream: Readable): Promise<Buffer> {
  const chunks: Buffer[] = [];
  for await (const chunk of stream) {
    chunks.push(Buffer.isBuffer(chunk) ? chunk : Buffer.from(chunk));
  }
  return Buffer.concat(chunks);
}

export function createLineEventHandler(deps: LineHandlerDeps) {
  const { env, catalog, db, slipVerifier, replyMessage, downloadMessageContent } = deps;

  async function handleFollow(event: webhook.FollowEvent): Promise<void> {
    if (!event.replyToken) return;
    await replyMessage(event.replyToken, buildWelcomeMessages(catalog, env));
  }

  async function handlePostback(event: webhook.PostbackEvent): Promise<void> {
    if (!event.replyToken) return;
    const params = new URLSearchParams(event.postback.data);
    const action = params.get('action');
    const userId = event.source?.userId;

    switch (action) {
      case 'intro': {
        await replyMessage(event.replyToken, buildWelcomeMessages(catalog, env));
        return;
      }
      case 'menu_courses': {
        await replyMessage(event.replyToken, [buildCoursesCarouselMessage(catalog)]);
        return;
      }
      case 'menu_sheets': {
        await replyMessage(event.replyToken, [buildSheetsCarouselMessage(catalog)]);
        return;
      }
      case 'select_course': {
        const courseId = params.get('courseId') || '';
        const course = findCourseById(catalog, courseId);
        if (!course) {
          await replyMessage(event.replyToken, [
            { type: 'text', text: 'ไม่พบบทเรียนที่เลือก กรุณาเลือกใหม่อีกครั้งครับ' },
            buildCoursesCarouselMessage(catalog),
          ]);
          return;
        }
        if (userId) {
          db.recordCourseInquiry(userId, course.id, course.title);
        }
        await replyMessage(event.replyToken, [buildTutorContactMessage(course, env)]);
        return;
      }
      case 'select_sheet': {
        const sheetId = params.get('sheetId') || '';
        const sheet = findSheetById(catalog, sheetId);
        if (!sheet) {
          await replyMessage(event.replyToken, [
            { type: 'text', text: 'ไม่พบชุดชีทที่เลือก กรุณาเลือกใหม่อีกครั้งครับ' },
            buildSheetsCarouselMessage(catalog),
          ]);
          return;
        }
        if (!userId) {
          await replyMessage(event.replyToken, [
            { type: 'text', text: 'กรุณาแชทในห้องแชทส่วนตัวกับบอทเพื่อสั่งซื้อชีทเรียนครับ' },
          ]);
          return;
        }
        const order = db.createPendingOrder(userId, sheet.id, sheet.title, sheet.price);
        const qrUrl = buildQrImageUrl(
          env.PUBLIC_BASE_URL,
          order.id,
          env.QR_SIGNING_SECRET || env.LINE_CHANNEL_SECRET
        );
        if (!qrUrl) {
          console.warn(
            '[QR] PUBLIC_BASE_URL is not an HTTPS URL; QR image omitted from Flex Message.'
          );
        }
        await replyMessage(event.replyToken, [
          buildPaymentMessage(order, sheet, env, qrUrl),
        ]);
        return;
      }
      default: {
        await replyMessage(event.replyToken, buildWelcomeMessages(catalog, env));
      }
    }
  }

  async function handleTextMessage(
    event: webhook.MessageEvent,
    text: string
  ): Promise<void> {
    if (!event.replyToken) return;
    const normalized = text.trim().toLowerCase();

    if (
      normalized.includes('ลงคอร์ส') ||
      normalized.includes('คอร์สเรียน') ||
      normalized.includes('สมัครเรียน')
    ) {
      await replyMessage(event.replyToken, [buildCoursesCarouselMessage(catalog)]);
      return;
    }

    if (
      normalized.includes('ซื้อชีท') ||
      normalized.includes('ชีทเรียน') ||
      normalized.includes('ชืทเรียน') ||
      normalized.includes('ชีทสรุป')
    ) {
      await replyMessage(event.replyToken, [buildSheetsCarouselMessage(catalog)]);
      return;
    }

    if (
      normalized.includes('สวัสดี') ||
      normalized.includes('แนะนำ') ||
      normalized.includes('เมนู') ||
      normalized.includes('เริ่ม') ||
      normalized.includes('help') ||
      normalized.includes('ช่วยเหลือ')
    ) {
      await replyMessage(event.replyToken, buildWelcomeMessages(catalog, env));
      return;
    }

    await replyMessage(event.replyToken, [
      {
        type: 'text',
        text: 'สามารถกดเลือกเมนูด้านล่าง หรือปุ่มด้านล่างข้อความนี้เพื่อ "ลงคอร์สเรียน" หรือ "ซื้อชีทเรียน" ได้เลยครับ',
      },
      ...buildWelcomeMessages(catalog, env),
    ]);
  }

  async function handleImageMessage(
    event: webhook.MessageEvent,
    messageId: string
  ): Promise<void> {
    if (!event.replyToken) return;
    const userId = event.source?.userId;
    if (!userId) {
      await replyMessage(event.replyToken, [
        { type: 'text', text: 'กรุณาส่งสลิปในแชทส่วนตัวกับบอทครับ' },
      ]);
      return;
    }

    const pendingOrder = db.getLatestPendingOrder(userId);
    if (!pendingOrder) {
      await replyMessage(event.replyToken, [
        {
          type: 'text',
          text: 'ยังไม่มีรายการสั่งซื้อชีทที่รอชำระเงินครับ กรุณาเลือกบทชีทเรียนที่ต้องการซื้อก่อนโอนเงินนะครับ',
        },
        buildSheetsCarouselMessage(catalog),
      ]);
      return;
    }

    const sheet = findSheetById(catalog, pendingOrder.sheetId);
    if (!sheet) {
      await replyMessage(event.replyToken, [
        buildSlipRejectedMessage(
          'ไม่พบข้อมูลบทชีทของออเดอร์นี้แล้ว กรุณาเลือกบทชีทใหม่อีกครั้งครับ'
        ),
      ]);
      return;
    }

    let imageBuffer: Buffer;
    try {
      imageBuffer = await downloadMessageContent(messageId);
    } catch (err) {
      console.error('[LINE] Failed to download slip image:', err);
      await replyMessage(event.replyToken, [
        buildSlipRejectedMessage(
          'ไม่สามารถดาวน์โหลดรูปสลิปได้ชั่วคราว กรุณาส่งรูปสลิปใหม่อีกครั้งครับ',
          pendingOrder
        ),
      ]);
      return;
    }

    const verification = await slipVerifier.verify({
      imageBuffer,
      expectedAmount: pendingOrder.amount,
      orderId: pendingOrder.id,
    });

    if (!verification.ok) {
      await replyMessage(event.replyToken, [
        buildSlipRejectedMessage(verification.message, pendingOrder),
      ]);
      return;
    }

    if (db.isSlipUsed(verification.transRef)) {
      await replyMessage(event.replyToken, [
        buildSlipRejectedMessage(
          'สลิปนี้ถูกใช้งานไปแล้ว ไม่สามารถใช้ซ้ำได้ครับ',
          pendingOrder
        ),
      ]);
      return;
    }

    const completed = db.completeOrderWithSlip({
      orderId: pendingOrder.id,
      userId,
      transRef: verification.transRef,
      paidAmount: verification.paidAmount,
      provider: verification.provider,
      rawJson: verification.raw,
    });

    if (!completed.ok) {
      const reasonMsg =
        completed.reason === 'duplicate_slip'
          ? 'สลิปนี้ถูกใช้งานไปแล้ว ไม่สามารถใช้ซ้ำได้ครับ'
          : 'ออเดอร์นี้ถูกชำระเงินหรือยกเลิกไปแล้ว กรุณาเลือกบทชีทใหม่อีกครั้งครับ';
      await replyMessage(event.replyToken, [
        buildSlipRejectedMessage(reasonMsg, pendingOrder),
      ]);
      return;
    }

    await replyMessage(event.replyToken, [
      buildSheetDeliveredMessage(
        completed.order,
        sheet,
        verification.paidAmount,
        verification.transRef
      ),
    ]);
  }

  return async function handleEvent(event: webhook.Event): Promise<void> {
    if (event.type === 'follow') {
      await handleFollow(event as webhook.FollowEvent);
      return;
    }

    if (event.type === 'postback') {
      await handlePostback(event as webhook.PostbackEvent);
      return;
    }

    if (event.type === 'message') {
      const msgEvent = event as webhook.MessageEvent;
      if (msgEvent.message.type === 'text') {
        await handleTextMessage(msgEvent, msgEvent.message.text);
        return;
      }
      if (msgEvent.message.type === 'image') {
        await handleImageMessage(msgEvent, msgEvent.message.id);
        return;
      }
    }
  };
}
