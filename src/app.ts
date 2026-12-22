import fs from 'node:fs';
import path from 'node:path';
import express, { type Request, type Response } from 'express';
import { messagingApi, middleware, type webhook } from '@line/bot-sdk';
import type { Catalog } from './config/catalog';
import type { AppEnv } from './config/env';
import type { BotDatabase } from './db/database';
import { createLineEventHandler, readableToBuffer } from './line/handler';
import { generatePromptPayQrPng, verifyOrderToken } from './services/promptpay';
import type { SlipVerifier } from './services/slipVerifier';

export interface CreateAppOptions {
  env: AppEnv;
  catalog: Catalog;
  db: BotDatabase;
  slipVerifier: SlipVerifier;
  skipLineMiddleware?: boolean;
  replyMessage?: (replyToken: string, messages: messagingApi.Message[]) => Promise<unknown>;
  downloadMessageContent?: (messageId: string) => Promise<Buffer>;
}

export function createApp(options: CreateAppOptions) {
  const { env, catalog, db, slipVerifier } = options;
  const app = express();

  const replyMessage =
    options.replyMessage ||
    (() => {
      const client = new messagingApi.MessagingApiClient({
        channelAccessToken: env.LINE_CHANNEL_ACCESS_TOKEN,
      });
      return (replyToken: string, messages: messagingApi.Message[]) =>
        client.replyMessage({ replyToken, messages });
    })();

  const downloadMessageContent =
    options.downloadMessageContent ||
    (() => {
      const blobClient = new messagingApi.MessagingApiBlobClient({
        channelAccessToken: env.LINE_CHANNEL_ACCESS_TOKEN,
      });
      return async (messageId: string) => {
        const stream = await blobClient.getMessageContent(messageId);
        return readableToBuffer(stream);
      };
    })();

  const handleEvent = createLineEventHandler({
    env,
    catalog,
    db,
    slipVerifier,
    replyMessage,
    downloadMessageContent,
  });

  app.get('/', (_req: Request, res: Response) => {
    res.json({
      name: 'tutor-line-bot',
      status: 'running',
      webhookPath: '/webhook',
      healthPath: '/health',
    });
  });

  app.get('/health', (_req: Request, res: Response) => {
    res.json({ status: 'ok', slipProvider: env.SLIP_PROVIDER });
  });

  app.get('/assets/payment-qr', (_req: Request, res: Response) => {
    if (!env.PAYMENT_IMAGE_PATH) {
      res.status(404).send('Payment image not configured');
      return;
    }
    const resolved = path.resolve(env.PAYMENT_IMAGE_PATH);
    if (!fs.existsSync(resolved)) {
      res.status(404).send('Payment image not found');
      return;
    }
    res.setHeader('Cache-Control', 'public, max-age=3600');
    res.sendFile(resolved);
  });

  app.get('/assets/tutor-line-qr', (_req: Request, res: Response) => {
    const resolved = path.resolve(process.cwd(), 'assets/tutor-line-qr.jpg');
    if (!fs.existsSync(resolved)) {
      res.status(404).send('Tutor QR image not found');
      return;
    }
    res.setHeader('Cache-Control', 'public, max-age=3600');
    res.sendFile(resolved);
  });

  app.get('/assets/reviews/:filename', (req: Request, res: Response) => {
    const filename = Array.isArray(req.params.filename)
      ? req.params.filename[0]
      : req.params.filename;
    if (!filename || !/^[a-zA-Z0-9._-]+\.(jpg|jpeg|png)$/i.test(filename)) {
      res.status(400).send('Invalid review image name');
      return;
    }
    const assetsDir = path.resolve(process.cwd(), 'assets');
    const resolved = path.resolve(assetsDir, filename);
    if (!resolved.startsWith(`${assetsDir}${path.sep}`) || !fs.existsSync(resolved)) {
      res.status(404).send('Review image not found');
      return;
    }
    res.setHeader('Cache-Control', 'public, max-age=3600');
    res.sendFile(resolved);
  });

  app.get('/assets/courses/:filename', (req: Request, res: Response) => {
    const filename = Array.isArray(req.params.filename)
      ? req.params.filename[0]
      : req.params.filename;
    if (!filename || !/^[a-zA-Z0-9._-]+\.(jpg|jpeg|png)$/i.test(filename)) {
      res.status(400).send('Invalid course image name');
      return;
    }
    const coursesDir = path.resolve(process.cwd(), 'assets/courses');
    const resolved = path.resolve(coursesDir, filename);
    if (!resolved.startsWith(`${coursesDir}${path.sep}`) || !fs.existsSync(resolved)) {
      res.status(404).send('Course image not found');
      return;
    }
    res.setHeader('Cache-Control', 'public, max-age=3600');
    res.sendFile(resolved);
  });

  app.get('/assets/sheets/:filename', (req: Request, res: Response) => {
    const filename = Array.isArray(req.params.filename)
      ? req.params.filename[0]
      : req.params.filename;
    if (!filename || !/^[a-zA-Z0-9._-]+\.(jpg|jpeg|png)$/i.test(filename)) {
      res.status(400).send('Invalid sheet image name');
      return;
    }
    const sheetsDir = path.resolve(process.cwd(), 'assets/sheets');
    const resolved = path.resolve(sheetsDir, filename);
    if (!resolved.startsWith(`${sheetsDir}${path.sep}`) || !fs.existsSync(resolved)) {
      res.status(404).send('Sheet image not found');
      return;
    }
    res.setHeader('Cache-Control', 'public, max-age=3600');
    res.sendFile(resolved);
  });

  app.get('/qr/:orderId/:sig.png', async (req: Request, res: Response) => {
    const orderId = Array.isArray(req.params.orderId)
      ? req.params.orderId[0]
      : req.params.orderId;
    const sig = Array.isArray(req.params.sig)
      ? req.params.sig[0]
      : req.params.sig;
    const secret = env.QR_SIGNING_SECRET || env.LINE_CHANNEL_SECRET;

    if (!orderId || !sig || !verifyOrderToken(orderId, sig, secret)) {
      res.status(403).send('Invalid QR signature');
      return;
    }

    const order = db.getOrderById(orderId);
    if (!order) {
      res.status(404).send('Order not found');
      return;
    }

    try {
      const png = await generatePromptPayQrPng(env.PROMPTPAY_ID, order.amount);
      res.setHeader('Content-Type', 'image/png');
      res.setHeader('Cache-Control', 'no-store');
      res.send(png);
    } catch (err) {
      console.error('[QR] Failed to generate PromptPay QR:', err);
      res.status(500).send('Failed to generate QR code');
    }
  });

  const webhookMiddlewares = options.skipLineMiddleware
    ? [express.json()]
    : [middleware({ channelSecret: env.LINE_CHANNEL_SECRET })];

  app.post('/webhook', ...webhookMiddlewares, async (req: Request, res: Response) => {
    const body = req.body as { events?: webhook.Event[] };
    const events = Array.isArray(body?.events) ? body.events : [];

    const results = await Promise.allSettled(events.map((event) => handleEvent(event)));
    for (const result of results) {
      if (result.status === 'rejected') {
        console.error('[Webhook] Event processing error:', result.reason);
      }
    }

    res.status(200).json({ ok: true });
  });

  return app;
}
