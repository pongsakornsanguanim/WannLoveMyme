import crypto from 'node:crypto';
import type { AppEnv } from '../config/env';

export interface VerifySlipInput {
  imageBuffer: Buffer;
  expectedAmount: number;
  orderId: string;
}

export type VerifySlipResult =
  | {
      ok: true;
      provider: 'mock' | 'slipok' | 'easyslip';
      transRef: string;
      paidAmount: number;
      receiverName?: string;
      senderName?: string;
      transDate?: string;
      raw?: unknown;
    }
  | {
      ok: false;
      reason:
        | 'unreadable_qr'
        | 'amount_mismatch'
        | 'receiver_mismatch'
        | 'duplicate_slip_provider'
        | 'slip_expired'
        | 'provider_error';
      message: string;
      paidAmount?: number;
    };

export type FetchLike = typeof fetch;

interface ParsedProviderData {
  transRef: string;
  paidAmount: number;
  receiverName?: string;
  receiverAltNames?: string[];
  receiverAccount?: string;
  senderName?: string;
  transDate?: string;
  raw?: unknown;
}

function detectImageInfo(buffer: Buffer): { mimeType: string; filename: string } {
  if (
    buffer.length >= 8 &&
    buffer[0] === 0x89 &&
    buffer[1] === 0x50 &&
    buffer[2] === 0x4e &&
    buffer[3] === 0x47
  ) {
    return { mimeType: 'image/png', filename: 'slip.png' };
  }
  if (
    buffer.length >= 12 &&
    buffer.subarray(0, 4).toString('ascii') === 'RIFF' &&
    buffer.subarray(8, 12).toString('ascii') === 'WEBP'
  ) {
    return { mimeType: 'image/webp', filename: 'slip.webp' };
  }
  return { mimeType: 'image/jpeg', filename: 'slip.jpg' };
}

function buildMultipartBody(
  fields: Array<{ name: string; value: string }>,
  file: { name: string; filename: string; contentType: string; data: Buffer }
): { body: Buffer; contentType: string } {
  const boundary = `----TutorBotBoundary${crypto.randomBytes(12).toString('hex')}`;
  const chunks: Buffer[] = [];

  for (const field of fields) {
    chunks.push(
      Buffer.from(
        `--${boundary}\r\nContent-Disposition: form-data; name="${field.name}"\r\n\r\n${field.value}\r\n`,
        'utf-8'
      )
    );
  }

  chunks.push(
    Buffer.from(
      `--${boundary}\r\nContent-Disposition: form-data; name="${file.name}"; filename="${file.filename}"\r\nContent-Type: ${file.contentType}\r\n\r\n`,
      'utf-8'
    )
  );
  chunks.push(file.data);
  chunks.push(Buffer.from(`\r\n--${boundary}--\r\n`, 'utf-8'));

  return {
    body: Buffer.concat(chunks),
    contentType: `multipart/form-data; boundary=${boundary}`,
  };
}

function normalizeReceiverText(value: string): string {
  return value
    .toLowerCase()
    .replace(/^(ด\.ญ\.|ด\.ช\.|น\.ส\.|นางสาว|นาง|นาย|miss|mrs\.?|ms\.?|mr\.?)\s*/i, '')
    .replace(/[.\s…]+/g, '')
    .trim();
}

function isReceiverMatched(data: ParsedProviderData, env: AppEnv): boolean {
  const rawTargets = env.VERIFY_RECEIVER_NAME.split(',')
    .map((t) => normalizeReceiverText(t))
    .filter(Boolean);

  if (rawTargets.length === 0) {
    return true;
  }

  const candidateNames = [data.receiverName, ...(data.receiverAltNames ?? [])]
    .filter((v): v is string => Boolean(v && v.trim()));

  if (candidateNames.length === 0 && !data.receiverAccount) {
    return true;
  }

  for (const candidate of candidateNames) {
    const normalizedCandidate = normalizeReceiverText(candidate);
    if (!normalizedCandidate) continue;

    for (const target of rawTargets) {
      if (normalizedCandidate.includes(target)) {
        return true;
      }
      // Handle masked/truncated bank display names like "ด.ญ. ขวัญธ..." -> "ขวัญธ"
      if (
        normalizedCandidate.length >= 3 &&
        (candidate.includes('...') || candidate.includes('…')) &&
        target.startsWith(normalizedCandidate)
      ) {
        return true;
      }
    }
  }

  // Fallback: match visible account number chunks (e.g. "xxx-x-x5993-x" vs "237-1-35993-4")
  if (data.receiverAccount) {
    const knownAccounts = [env.PAYMENT_ACCOUNT_NUMBER, env.PROMPTPAY_ID]
      .map((a) => a.replace(/[^0-9]/g, ''))
      .filter((a) => a.length >= 4);
    const visibleDigitChunks = data.receiverAccount.match(/\d{4,}/g) ?? [];
    for (const chunk of visibleDigitChunks) {
      if (knownAccounts.some((acc) => acc.includes(chunk))) {
        return true;
      }
    }
  }

  return false;
}

function validateSlipBusinessRules(
  data: ParsedProviderData,
  expectedAmount: number,
  env: AppEnv,
  provider: 'mock' | 'slipok' | 'easyslip'
): VerifySlipResult {
  if (data.paidAmount + 0.01 < expectedAmount) {
    return {
      ok: false,
      reason: 'amount_mismatch',
      paidAmount: data.paidAmount,
      message: `ยอดเงินในสลิป (${data.paidAmount.toLocaleString('th-TH')} บาท) น้อยกว่ายอดที่ต้องชำระ (${expectedAmount.toLocaleString('th-TH')} บาท)`,
    };
  }

  if (!isReceiverMatched(data, env)) {
    console.error('[SlipVerify] Receiver mismatch:', {
      receiverName: data.receiverName,
      receiverAltNames: data.receiverAltNames,
      receiverAccount: data.receiverAccount,
      target: env.VERIFY_RECEIVER_NAME,
    });
    return {
      ok: false,
      reason: 'receiver_mismatch',
      message: `ชื่อบัญชีผู้รับในสลิป (${data.receiverName || data.receiverAccount || 'ไม่ทราบชื่อ'}) ไม่ตรงกับบัญชีของติวเตอร์`,
    };
  }

  if (env.SLIP_MAX_AGE_MINUTES > 0 && data.transDate) {
    const parsedTime = Date.parse(data.transDate);
    if (!Number.isNaN(parsedTime)) {
      const ageMinutes = (Date.now() - parsedTime) / 60000;
      if (ageMinutes > env.SLIP_MAX_AGE_MINUTES) {
        return {
          ok: false,
          reason: 'slip_expired',
          message: 'สลิปนี้เก่าเกินระยะเวลาที่กำหนด กรุณาโอนและส่งสลิปล่าสุดครับ',
        };
      }
    }
  }

  return {
    ok: true,
    provider,
    transRef: data.transRef,
    paidAmount: data.paidAmount,
    receiverName: data.receiverName,
    senderName: data.senderName,
    transDate: data.transDate,
    raw: data.raw,
  };
}

export class SlipVerifier {
  private readonly env: AppEnv;
  private readonly fetchFn: FetchLike;

  constructor(env: AppEnv, fetchFn: FetchLike = fetch) {
    this.env = env;
    this.fetchFn = fetchFn;
  }

  async verify(input: VerifySlipInput): Promise<VerifySlipResult> {
    if (!input.imageBuffer || input.imageBuffer.length === 0) {
      return {
        ok: false,
        reason: 'unreadable_qr',
        message: 'ไม่พบข้อมูลรูปภาพสลิป กรุณาส่งรูปใหม่อีกครั้งครับ',
      };
    }

    switch (this.env.SLIP_PROVIDER) {
      case 'mock':
        return this.verifyMock(input);
      case 'slipok':
        return this.verifyWithSlipOk(input);
      case 'easyslip':
        return this.verifyWithEasySlip(input);
    }
  }

  private verifyMock(input: VerifySlipInput): VerifySlipResult {
    const imageHash = crypto
      .createHash('sha256')
      .update(input.imageBuffer)
      .digest('hex')
      .slice(0, 12)
      .toUpperCase();

    return validateSlipBusinessRules(
      {
        transRef: `MOCK-${imageHash}`,
        paidAmount: input.expectedAmount,
        receiverName: this.env.PROMPTPAY_ACCOUNT_NAME,
        senderName: 'Test Buyer (Mock)',
        transDate: new Date().toISOString(),
        raw: { mode: 'mock', orderId: input.orderId },
      },
      input.expectedAmount,
      this.env,
      'mock'
    );
  }

  private async verifyWithSlipOk(input: VerifySlipInput): Promise<VerifySlipResult> {
    const branchId = this.env.SLIPOK_BRANCH_ID.trim();
    const apiKey = this.env.SLIPOK_API_KEY.trim();

    if (!branchId || !apiKey) {
      return {
        ok: false,
        reason: 'provider_error',
        message: 'ยังไม่ได้ตั้งค่า SLIPOK_BRANCH_ID หรือ SLIPOK_API_KEY ในระบบ',
      };
    }

    const url = `https://api.slipok.com/api/line/apikey/${encodeURIComponent(branchId)}`;
    const imageInfo = detectImageInfo(input.imageBuffer);
    const multipart = buildMultipartBody(
      [
        { name: 'log', value: 'true' },
        { name: 'amount', value: String(input.expectedAmount) },
      ],
      {
        name: 'files',
        filename: imageInfo.filename,
        contentType: imageInfo.mimeType,
        data: input.imageBuffer,
      }
    );

    let response: Response;
    try {
      response = await this.fetchFn(url, {
        method: 'POST',
        headers: {
          'x-authorization': apiKey,
          'Content-Type': multipart.contentType,
          'Content-Length': String(multipart.body.byteLength),
        },
        body: new Uint8Array(multipart.body),
      });
    } catch (err) {
      return {
        ok: false,
        reason: 'provider_error',
        message: `ไม่สามารถเชื่อมต่อระบบตรวจสลิปได้ชั่วคราว (${(err as Error).message})`,
      };
    }

    const json = (await response.json().catch(() => ({}))) as {
      success?: boolean;
      code?: number;
      message?: string;
      data?: {
        transRef?: string;
        amount?: number;
        transTimestamp?: string;
        transDate?: string;
        transTime?: string;
        receiver?: {
          displayName?: string;
          name?: string;
          account?: { value?: string };
          proxy?: { value?: string };
        };
        sender?: { displayName?: string; name?: string };
      };
    };

    if (!response.ok || !json.success || !json.data) {
      console.error('[SlipOK] Verify failed:', {
        status: response.status,
        code: json.code,
        message: json.message,
      });

      if (json.code === 1012) {
        return {
          ok: false,
          reason: 'duplicate_slip_provider',
          message: 'สลิปนี้เคยถูกตรวจสอบและใช้งานไปแล้วครับ',
        };
      }
      if (json.code === 1013) {
        return {
          ok: false,
          reason: 'amount_mismatch',
          message: json.message || 'ยอดเงินในสลิปไม่ตรงกับยอดที่ต้องชำระครับ',
        };
      }
      if (json.code === 1014) {
        return {
          ok: false,
          reason: 'receiver_mismatch',
          message: json.message || 'บัญชีผู้รับเงินในสลิปไม่ตรงกับบัญชีที่ผูกไว้ใน SlipOK ครับ',
        };
      }
      if (json.code === 1007 || json.code === 1008) {
        return {
          ok: false,
          reason: 'unreadable_qr',
          message: 'ไม่พบ QR Code บนสลิป หรือรูปสลิปไม่ชัดเจน กรุณาส่งรูปสลิปต้นฉบับครับ',
        };
      }
      const baseMessage =
        json.message || 'ตรวจสอบสลิปไม่สำเร็จ กรุณาลองใหม่อีกครั้งหรือติดต่อติวเตอร์ครับ';
      return {
        ok: false,
        reason: 'provider_error',
        message: json.code ? `${baseMessage} (รหัส ${json.code})` : baseMessage,
      };
    }

    const d = json.data;
    if (!d.transRef || typeof d.amount !== 'number') {
      return {
        ok: false,
        reason: 'unreadable_qr',
        message: 'ข้อมูลสลิปไม่ครบถ้วน กรุณาส่งสลิปใหม่อีกครั้งครับ',
      };
    }

    return validateSlipBusinessRules(
      {
        transRef: d.transRef,
        paidAmount: d.amount,
        receiverName: d.receiver?.displayName || d.receiver?.name,
        receiverAltNames: [d.receiver?.displayName, d.receiver?.name].filter(
          (v): v is string => Boolean(v)
        ),
        receiverAccount: d.receiver?.account?.value || d.receiver?.proxy?.value,
        senderName: d.sender?.displayName || d.sender?.name,
        transDate: d.transTimestamp || d.transDate,
        raw: json.data,
      },
      input.expectedAmount,
      this.env,
      'slipok'
    );
  }

  private async verifyWithEasySlip(input: VerifySlipInput): Promise<VerifySlipResult> {
    const apiKey = this.env.EASYSLIP_API_KEY.trim();
    if (!apiKey) {
      return {
        ok: false,
        reason: 'provider_error',
        message: 'ยังไม่ได้ตั้งค่า EASYSLIP_API_KEY ในระบบ',
      };
    }

    const imageInfo = detectImageInfo(input.imageBuffer);
    const multipart = buildMultipartBody(
      [{ name: 'checkDuplicate', value: 'true' }],
      {
        name: 'file',
        filename: imageInfo.filename,
        contentType: imageInfo.mimeType,
        data: input.imageBuffer,
      }
    );

    let response: Response;
    try {
      response = await this.fetchFn('https://api.easyslip.com/v1/verify', {
        method: 'POST',
        headers: {
          Authorization: `Bearer ${apiKey}`,
          'Content-Type': multipart.contentType,
          'Content-Length': String(multipart.body.byteLength),
        },
        body: new Uint8Array(multipart.body),
      });
    } catch (err) {
      return {
        ok: false,
        reason: 'provider_error',
        message: `ไม่สามารถเชื่อมต่อระบบตรวจสลิปได้ชั่วคราว (${(err as Error).message})`,
      };
    }

    const json = (await response.json().catch(() => ({}))) as {
      status?: number;
      message?: string;
      data?: {
        transRef?: string;
        date?: string;
        amount?: { amount?: number };
        receiver?: {
          account?: {
            name?: { th?: string; en?: string };
            bank?: { account?: string };
            proxy?: { account?: string };
          };
        };
        sender?: { account?: { name?: { th?: string; en?: string } } };
      };
    };

    if (!response.ok || json.status !== 200 || !json.data) {
      console.error('[EasySlip] Verify failed:', {
        status: response.status,
        apiStatus: json.status,
        message: json.message,
      });
      const msg = (json.message || '').toLowerCase();
      if (msg.includes('duplicate')) {
        return {
          ok: false,
          reason: 'duplicate_slip_provider',
          message: 'สลิปนี้เคยถูกใช้งานไปแล้วครับ',
        };
      }
      if (msg.includes('invalid_payload') || msg.includes('image')) {
        return {
          ok: false,
          reason: 'unreadable_qr',
          message: 'ไม่พบ QR Code บนสลิป กรุณาส่งรูปสลิปต้นฉบับที่ชัดเจนครับ',
        };
      }
      return {
        ok: false,
        reason: 'provider_error',
        message: json.message || 'ตรวจสอบสลิปไม่สำเร็จ กรุณาลองใหม่อีกครั้งครับ',
      };
    }

    const d = json.data;
    const paidAmount = d.amount?.amount;
    if (!d.transRef || typeof paidAmount !== 'number') {
      return {
        ok: false,
        reason: 'unreadable_qr',
        message: 'ข้อมูลสลิปไม่ครบถ้วน กรุณาส่งสลิปใหม่อีกครั้งครับ',
      };
    }

    return validateSlipBusinessRules(
      {
        transRef: d.transRef,
        paidAmount,
        receiverName:
          d.receiver?.account?.name?.th || d.receiver?.account?.name?.en,
        receiverAltNames: [
          d.receiver?.account?.name?.th,
          d.receiver?.account?.name?.en,
        ].filter((v): v is string => Boolean(v)),
        receiverAccount:
          d.receiver?.account?.bank?.account || d.receiver?.account?.proxy?.account,
        senderName: d.sender?.account?.name?.th || d.sender?.account?.name?.en,
        transDate: d.date,
        raw: json.data,
      },
      input.expectedAmount,
      this.env,
      'easyslip'
    );
  }
}
