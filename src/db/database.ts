import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import Database from 'better-sqlite3';

export type OrderStatus = 'pending' | 'paid' | 'cancelled';

export interface OrderRecord {
  id: string;
  userId: string;
  sheetId: string;
  sheetTitle: string;
  amount: number;
  status: OrderStatus;
  transRef: string | null;
  createdAt: string;
  paidAt: string | null;
}

interface OrderRow {
  id: string;
  user_id: string;
  sheet_id: string;
  sheet_title: string;
  amount: number;
  status: OrderStatus;
  trans_ref: string | null;
  created_at: string;
  paid_at: string | null;
}

export type CompleteOrderResult =
  | { ok: true; order: OrderRecord }
  | { ok: false; reason: 'not_found' | 'already_paid' | 'duplicate_slip' };

function mapOrderRow(row: OrderRow): OrderRecord {
  return {
    id: row.id,
    userId: row.user_id,
    sheetId: row.sheet_id,
    sheetTitle: row.sheet_title,
    amount: row.amount,
    status: row.status,
    transRef: row.trans_ref,
    createdAt: row.created_at,
    paidAt: row.paid_at,
  };
}

export class BotDatabase {
  private readonly db: Database.Database;

  constructor(dbPath: string) {
    if (dbPath !== ':memory:') {
      fs.mkdirSync(path.dirname(path.resolve(dbPath)), { recursive: true });
    }
    this.db = new Database(dbPath);
    this.db.pragma('journal_mode = WAL');
    this.migrate();
  }

  private migrate(): void {
    this.db.exec(`
      CREATE TABLE IF NOT EXISTS orders (
        id TEXT PRIMARY KEY,
        user_id TEXT NOT NULL,
        sheet_id TEXT NOT NULL,
        sheet_title TEXT NOT NULL,
        amount REAL NOT NULL,
        status TEXT NOT NULL,
        trans_ref TEXT,
        created_at TEXT NOT NULL,
        paid_at TEXT
      );

      CREATE INDEX IF NOT EXISTS idx_orders_user_status
        ON orders (user_id, status, created_at);

      CREATE TABLE IF NOT EXISTS used_slips (
        trans_ref TEXT PRIMARY KEY,
        order_id TEXT NOT NULL,
        user_id TEXT NOT NULL,
        amount REAL NOT NULL,
        provider TEXT NOT NULL,
        raw_json TEXT,
        used_at TEXT NOT NULL
      );

      CREATE TABLE IF NOT EXISTS course_inquiries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        course_id TEXT NOT NULL,
        course_title TEXT NOT NULL,
        created_at TEXT NOT NULL
      );

      CREATE TABLE IF NOT EXISTS welcomed_users (
        user_id TEXT PRIMARY KEY,
        welcomed_at TEXT NOT NULL
      );
    `);
  }

  createPendingOrder(
    userId: string,
    sheetId: string,
    sheetTitle: string,
    amount: number
  ): OrderRecord {
    const now = new Date().toISOString();
    const id = `ORD-${crypto.randomBytes(4).toString('hex').toUpperCase()}`;

    const tx = this.db.transaction(() => {
      this.db
        .prepare(`UPDATE orders SET status = 'cancelled' WHERE user_id = ? AND status = 'pending'`)
        .run(userId);

      this.db
        .prepare(
          `INSERT INTO orders (id, user_id, sheet_id, sheet_title, amount, status, trans_ref, created_at, paid_at)
           VALUES (?, ?, ?, ?, ?, 'pending', NULL, ?, NULL)`
        )
        .run(id, userId, sheetId, sheetTitle, amount, now);
    });

    tx();
    return this.getOrderById(id)!;
  }

  getLatestPendingOrder(userId: string): OrderRecord | undefined {
    const row = this.db
      .prepare(
        `SELECT * FROM orders
         WHERE user_id = ? AND status = 'pending'
         ORDER BY created_at DESC
         LIMIT 1`
      )
      .get(userId) as OrderRow | undefined;

    return row ? mapOrderRow(row) : undefined;
  }

  getOrderById(orderId: string): OrderRecord | undefined {
    const row = this.db
      .prepare(`SELECT * FROM orders WHERE id = ?`)
      .get(orderId) as OrderRow | undefined;
    return row ? mapOrderRow(row) : undefined;
  }

  isSlipUsed(transRef: string): boolean {
    const row = this.db
      .prepare(`SELECT 1 FROM used_slips WHERE trans_ref = ?`)
      .get(transRef);
    return Boolean(row);
  }

  completeOrderWithSlip(params: {
    orderId: string;
    userId: string;
    transRef: string;
    paidAmount: number;
    provider: string;
    rawJson?: unknown;
  }): CompleteOrderResult {
    const now = new Date().toISOString();

    const tx = this.db.transaction((): CompleteOrderResult => {
      const orderRow = this.db
        .prepare(`SELECT * FROM orders WHERE id = ?`)
        .get(params.orderId) as OrderRow | undefined;

      if (!orderRow) {
        return { ok: false, reason: 'not_found' };
      }
      if (orderRow.status !== 'pending') {
        return { ok: false, reason: 'already_paid' };
      }

      const existingSlip = this.db
        .prepare(`SELECT 1 FROM used_slips WHERE trans_ref = ?`)
        .get(params.transRef);

      if (existingSlip) {
        return { ok: false, reason: 'duplicate_slip' };
      }

      this.db
        .prepare(
          `INSERT INTO used_slips (trans_ref, order_id, user_id, amount, provider, raw_json, used_at)
           VALUES (?, ?, ?, ?, ?, ?, ?)`
        )
        .run(
          params.transRef,
          params.orderId,
          params.userId,
          params.paidAmount,
          params.provider,
          params.rawJson ? JSON.stringify(params.rawJson) : null,
          now
        );

      this.db
        .prepare(
          `UPDATE orders
           SET status = 'paid', trans_ref = ?, paid_at = ?
           WHERE id = ?`
        )
        .run(params.transRef, now, params.orderId);

      const updated = this.db
        .prepare(`SELECT * FROM orders WHERE id = ?`)
        .get(params.orderId) as OrderRow;

      return { ok: true, order: mapOrderRow(updated) };
    });

    return tx();
  }

  recordCourseInquiry(userId: string, courseId: string, courseTitle: string): void {
    this.db
      .prepare(
        `INSERT INTO course_inquiries (user_id, course_id, course_title, created_at)
         VALUES (?, ?, ?, ?)`
      )
      .run(userId, courseId, courseTitle, new Date().toISOString());
  }

  hasWelcomedUser(userId: string): boolean {
    const row = this.db
      .prepare(`SELECT 1 FROM welcomed_users WHERE user_id = ?`)
      .get(userId);
    return Boolean(row);
  }

  markUserWelcomed(userId: string): void {
    this.db
      .prepare(
        `INSERT OR IGNORE INTO welcomed_users (user_id, welcomed_at)
         VALUES (?, ?)`
      )
      .run(userId, new Date().toISOString());
  }

  close(): void {
    this.db.close();
  }
}
