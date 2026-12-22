import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import type { messagingApi } from '@line/bot-sdk';
import type { Catalog, CourseItem, SheetItem } from '../config/catalog';
import type { AppEnv } from '../config/env';
import type { OrderRecord } from '../db/database';
import type { PaymentImageResolution } from '../services/promptpay';

type Message = messagingApi.Message;
type FlexBubble = messagingApi.FlexBubble;
type FlexMessage = messagingApi.FlexMessage;

const THEME = {
  headerBg: '#FFE4EF',
  headerTitle: '#4A3B42',
  headerSubtitle: '#7A6870',
  bodyBg: '#FFFFFF',
  softBg: '#FFF6FA',
  border: '#FADCE8',
  pillBg: '#FFF0F6',
  pillText: '#4A3B42',
  accent: '#FAD1E3',
  accentText: '#4A3B42',
  lineGreen: '#06C755',
  successHeaderBg: '#DCFCE7',
  successTitle: '#166534',
  errorHeaderBg: '#FEE2E2',
  errorTitle: '#991B1B',
  textPrimary: '#374151',
  textMuted: '#6B7280',
};

const assetHashCache = new Map<string, string>();

function withAssetVersion(url: string, relativeAssetPath: string): string {
  let hash = assetHashCache.get(relativeAssetPath);
  if (hash === undefined) {
    try {
      const fullPath = path.resolve(process.cwd(), relativeAssetPath);
      const bytes = fs.readFileSync(fullPath);
      hash = crypto.createHash('sha256').update(bytes).digest('hex').slice(0, 8);
    } catch {
      hash = '';
    }
    assetHashCache.set(relativeAssetPath, hash);
  }
  return hash ? `${url}?v=${hash}` : url;
}

function truncateLabel(text: string, maxLength = 40): string {
  if (text.length <= maxLength) {
    return text;
  }
  return `${text.slice(0, maxLength - 1)}…`;
}

function makePillButton(params: {
  label: string;
  action: messagingApi.Action;
  primary?: boolean;
}): messagingApi.FlexBox {
  const isPrimary = Boolean(params.primary);
  return {
    type: 'box',
    layout: 'vertical',
    backgroundColor: isPrimary ? THEME.accent : THEME.pillBg,
    cornerRadius: '12px',
    paddingTop: '11px',
    paddingBottom: '11px',
    paddingStart: '14px',
    paddingEnd: '14px',
    action: params.action,
    contents: [
      {
        type: 'text',
        text: params.label,
        align: 'center',
        size: 'sm',
        weight: 'bold',
        color: isPrimary ? THEME.accentText : THEME.pillText,
        wrap: true,
      },
    ],
  };
}

interface CoursePage {
  title: string;
  courses: CourseItem[];
}

function groupCoursesIntoPages(courses: CourseItem[], maxPerCard = 8): CoursePage[] {
  const groups = new Map<string, CourseItem[]>();
  for (const course of courses) {
    const key = course.group || 'บทเรียนที่เปิดสอน';
    const list = groups.get(key) ?? [];
    list.push(course);
    groups.set(key, list);
  }

  const pages: CoursePage[] = [];
  for (const [groupName, items] of groups.entries()) {
    for (let i = 0; i < items.length; i += maxPerCard) {
      const slice = items.slice(i, i + maxPerCard);
      const suffix = items.length > maxPerCard ? ` (${Math.floor(i / maxPerCard) + 1})` : '';
      pages.push({ title: `${groupName}${suffix}`, courses: slice });
    }
  }
  return pages.slice(0, 12);
}

export function buildWelcomeMessages(catalog: Catalog, env: AppEnv): Message[] {
  const text =
    catalog.tutor.bio.trim() ||
    `สวัสดีค่า ${catalog.tutor.displayName || env.TUTOR_NAME}นะคะ เลือกเมนูด้านล่างได้เลยค่ะ`;

  const messages: Message[] = [
    {
      type: 'text',
      text,
    },
  ];

  if (env.PUBLIC_BASE_URL && env.PUBLIC_BASE_URL.startsWith('https://')) {
    for (const filename of catalog.tutor.reviewImages.slice(0, 4)) {
      const imageUrl = `${env.PUBLIC_BASE_URL}/assets/reviews/${encodeURIComponent(filename)}`;
      messages.push({
        type: 'image',
        originalContentUrl: imageUrl,
        previewImageUrl: imageUrl,
      });
    }
  }

  return messages;
}

export function buildCoursesCarouselMessage(catalog: Catalog, env?: AppEnv): FlexMessage {
  if (
    catalog.courseCards.length > 0 &&
    env?.PUBLIC_BASE_URL &&
    env.PUBLIC_BASE_URL.startsWith('https://')
  ) {
    const bubbles: FlexBubble[] = catalog.courseCards.slice(0, 12).map((card) => {
      const imageUrl = withAssetVersion(
        `${env.PUBLIC_BASE_URL}/assets/courses/${encodeURIComponent(card.image)}`,
        path.join('assets/courses', card.image)
      );
      const selectAction: messagingApi.PostbackAction = {
        type: 'postback',
        label: truncateLabel(`สนใจเรียน: ${card.title}`, 40),
        data: `action=select_course&courseId=${encodeURIComponent(card.id)}`,
        displayText: `สนใจเรียน: ${card.title}`,
      };

      return {
        type: 'bubble',
        size: 'kilo',
        hero: {
          type: 'image',
          url: imageUrl,
          size: 'full',
          aspectRatio: '9:16',
          aspectMode: 'cover',
          action: selectAction,
        },
        footer: {
          type: 'box',
          layout: 'vertical',
          backgroundColor: THEME.bodyBg,
          paddingAll: '10px',
          contents: [
            makePillButton({
              label: 'สนใจเรียน / สอบถามพี่หวาน',
              primary: true,
              action: selectAction,
            }),
          ],
        },
      };
    });

    return {
      type: 'flex',
      altText: `เลือกหมวดคอร์สเรียน (${catalog.courseRateLabel})`,
      contents: {
        type: 'carousel',
        contents: bubbles,
      },
    };
  }

  const pages = groupCoursesIntoPages(catalog.courses, 8);

  const bubbles: FlexBubble[] = pages.map((page) => ({
    type: 'bubble',
    size: 'kilo',
    header: {
      type: 'box',
      layout: 'vertical',
      backgroundColor: THEME.headerBg,
      paddingAll: '18px',
      contents: [
        {
          type: 'text',
          text: page.title,
          color: THEME.headerTitle,
          size: 'lg',
          weight: 'bold',
          wrap: true,
        },
        {
          type: 'text',
          text: `คอร์สเรียนกับพี่หวาน • ${catalog.courseRateLabel}`,
          color: THEME.headerSubtitle,
          size: 'xs',
          margin: 'xs',
          wrap: true,
        },
      ],
    },
    body: {
      type: 'box',
      layout: 'vertical',
      backgroundColor: THEME.bodyBg,
      spacing: 'sm',
      paddingAll: '16px',
      contents: page.courses.map((course) => {
        const isInquiry = course.title.includes('สอบถาม');
        return makePillButton({
          label: course.title,
          primary: isInquiry,
          action: {
            type: 'postback',
            label: truncateLabel(course.title, 40),
            data: `action=select_course&courseId=${encodeURIComponent(course.id)}`,
            displayText: `สนใจเรียน: ${course.title}`,
          },
        });
      }),
    },
  }));

  return {
    type: 'flex',
    altText: `เลือกบทคอร์สเรียน (${catalog.courseRateLabel})`,
    contents: {
      type: 'carousel',
      contents: bubbles,
    },
  };
}

export function buildTutorContactMessages(course: CourseItem, env: AppEnv): Message[] {
  const bodyContents: messagingApi.FlexComponent[] = [
    {
      type: 'text',
      text: 'หัวข้อที่เลือก:',
      size: 'xs',
      color: THEME.textMuted,
    },
    {
      type: 'text',
      text: course.title,
      size: 'md',
      weight: 'bold',
      color: THEME.headerTitle,
      wrap: true,
    },
    {
      type: 'text',
      text: `ค่าเรียน: ${course.priceLabel}`,
      size: 'sm',
      weight: 'bold',
      color: THEME.headerSubtitle,
      wrap: true,
    },
    {
      type: 'text',
      text: `กดปุ่มหรือสแกน QR Code ด้านล่างเพื่อทักไลน์ส่วนตัว${env.TUTOR_NAME} นัดวันเวลาเรียนหรือสอบถามรายละเอียดเพิ่มเติมได้เลยนะคะ`,
      size: 'sm',
      color: THEME.textPrimary,
      wrap: true,
    },
  ];

  const bubble: FlexBubble = {
    type: 'bubble',
    size: 'mega',
    header: {
      type: 'box',
      layout: 'vertical',
      backgroundColor: THEME.headerBg,
      paddingAll: '18px',
      contents: [
        {
          type: 'text',
          text: `ติดต่อลงเรียนกับ${env.TUTOR_NAME}`,
          color: THEME.headerTitle,
          size: 'lg',
          weight: 'bold',
          wrap: true,
        },
        {
          type: 'text',
          text: 'กดปุ่มหรือสแกน QR Code ด้านล่างได้เลยค่ะ',
          color: THEME.headerSubtitle,
          size: 'xs',
          margin: 'xs',
          wrap: true,
        },
      ],
    },
    body: {
      type: 'box',
      layout: 'vertical',
      backgroundColor: THEME.bodyBg,
      spacing: 'md',
      paddingAll: '18px',
      contents: bodyContents,
    },
    footer: {
      type: 'box',
      layout: 'vertical',
      backgroundColor: THEME.bodyBg,
      spacing: 'sm',
      paddingAll: '16px',
      contents: [
        makePillButton({
          label: truncateLabel(`ทักไลน์ส่วนตัว${env.TUTOR_NAME}`, 40),
          primary: true,
          action: {
            type: 'uri',
            label: truncateLabel(`ทักไลน์ส่วนตัว${env.TUTOR_NAME}`, 40),
            uri: env.TUTOR_LINE_URL,
          },
        }),
        makePillButton({
          label: 'ดูบทเรียนอื่น',
          primary: false,
          action: {
            type: 'postback',
            label: 'ดูบทเรียนอื่น',
            data: 'action=menu_courses',
            displayText: 'ดูบทคอร์สเรียนทั้งหมด',
          },
        }),
      ],
    },
  };

  const flexMessage: FlexMessage = {
    type: 'flex',
    altText: `ทักไลน์ส่วนตัว${env.TUTOR_NAME} สำหรับ ${course.title}: ${env.TUTOR_LINE_URL}`,
    contents: bubble,
  };

  if (env.PUBLIC_BASE_URL && env.PUBLIC_BASE_URL.startsWith('https://')) {
    const qrUrl = `${env.PUBLIC_BASE_URL}/assets/tutor-line-qr`;
    return [
      flexMessage,
      {
        type: 'image',
        originalContentUrl: qrUrl,
        previewImageUrl: qrUrl,
      },
    ];
  }

  return [flexMessage];
}

export function buildSheetsCarouselMessage(catalog: Catalog, env?: AppEnv): FlexMessage {
  const hasHttpsBaseUrl = Boolean(
    env?.PUBLIC_BASE_URL && env.PUBLIC_BASE_URL.startsWith('https://')
  );

  const bubbles: FlexBubble[] = catalog.sheets.slice(0, 12).map((sheet) => {
    const chapterTitle = sheet.title.replace(/^ชีทเรียนบท\s*/i, '').trim() || sheet.title;
    const priceText =
      sheet.driveUrls.length > 1
        ? `${sheet.driveUrls.length} ชีทราคา ${sheet.price.toLocaleString('th-TH')} บาท`
        : `ราคา ${sheet.price.toLocaleString('th-TH')} บาท`;

    const selectAction: messagingApi.PostbackAction = {
      type: 'postback',
      label: truncateLabel(priceText, 40),
      data: `action=select_sheet&sheetId=${encodeURIComponent(sheet.id)}`,
      displayText: `ซื้อชีท: ${chapterTitle}`,
    };

    const coverUrl =
      hasHttpsBaseUrl && sheet.coverImage
        ? withAssetVersion(
            `${env!.PUBLIC_BASE_URL}/assets/sheets/${encodeURIComponent(sheet.coverImage)}`,
            path.join('assets/sheets', sheet.coverImage)
          )
        : null;

    const bodyContents: messagingApi.FlexComponent[] = coverUrl
      ? [
          {
            type: 'image',
            url: coverUrl,
            size: 'full',
            aspectRatio: '3:4',
            aspectMode: 'fit',
            backgroundColor: THEME.softBg,
            action: selectAction,
          },
        ]
      : [
          {
            type: 'box',
            layout: 'vertical',
            backgroundColor: THEME.softBg,
            cornerRadius: '10px',
            paddingAll: '12px',
            contents: [
              {
                type: 'text',
                text: sheet.subtitle,
                size: 'sm',
                weight: 'bold',
                color: THEME.headerTitle,
                wrap: true,
              },
              {
                type: 'text',
                text: sheet.description,
                size: 'xs',
                color: THEME.textMuted,
                margin: 'xs',
                wrap: true,
              },
            ],
          },
        ];

    return {
      type: 'bubble',
      size: 'kilo',
      header: {
        type: 'box',
        layout: 'vertical',
        backgroundColor: THEME.headerBg,
        paddingAll: '14px',
        contents: [
          {
            type: 'text',
            text: chapterTitle,
            color: THEME.headerTitle,
            size: 'lg',
            weight: 'bold',
            align: 'center',
            wrap: true,
          },
        ],
      },
      body: {
        type: 'box',
        layout: 'vertical',
        backgroundColor: THEME.bodyBg,
        paddingAll: coverUrl ? '10px' : '16px',
        contents: bodyContents,
      },
      footer: {
        type: 'box',
        layout: 'vertical',
        backgroundColor: THEME.bodyBg,
        paddingAll: '12px',
        paddingTop: '4px',
        contents: [
          makePillButton({
            label: priceText,
            primary: true,
            action: selectAction,
          }),
        ],
      },
    };
  });

  return {
    type: 'flex',
    altText: 'เลือกบทชีทเรียนที่ต้องการซื้อ',
    contents: {
      type: 'carousel',
      contents: bubbles,
    },
  };
}

export function buildPaymentMessages(
  order: OrderRecord,
  sheet: SheetItem,
  env: AppEnv,
  paymentImage: PaymentImageResolution
): Message[] {
  const accountLines: string[] = [];
  if (env.PAYMENT_ACCOUNT_NUMBER.trim()) {
    accountLines.push(`เลขบัญชี: ${env.PAYMENT_ACCOUNT_NUMBER}`);
  } else if (env.PROMPTPAY_ID.trim()) {
    accountLines.push(`PromptPay: ${env.PROMPTPAY_ID}`);
  }
  accountLines.push(`ชื่อบัญชี: ${env.PROMPTPAY_ACCOUNT_NAME}`);

  const bubble: FlexBubble = {
    type: 'bubble',
    size: 'mega',
    header: {
      type: 'box',
      layout: 'vertical',
      backgroundColor: THEME.headerBg,
      paddingAll: '18px',
      contents: [
        {
          type: 'text',
          text: 'ช่องทางการชำระเงิน',
          color: THEME.headerTitle,
          size: 'lg',
          weight: 'bold',
        },
        {
          type: 'text',
          text: `รหัสออเดอร์: ${order.id}`,
          color: THEME.headerSubtitle,
          size: 'xs',
          margin: 'xs',
        },
      ],
    },
    body: {
      type: 'box',
      layout: 'vertical',
      backgroundColor: THEME.bodyBg,
      spacing: 'md',
      paddingAll: '18px',
      contents: [
        {
          type: 'text',
          text: sheet.title,
          size: 'md',
          weight: 'bold',
          color: THEME.headerTitle,
          wrap: true,
        },
        {
          type: 'box',
          layout: 'vertical',
          backgroundColor: THEME.softBg,
          cornerRadius: '10px',
          paddingAll: '12px',
          contents: [
            {
              type: 'text',
              text: 'ยอดเงินที่ต้องโอน',
              size: 'xs',
              color: THEME.headerSubtitle,
            },
            {
              type: 'text',
              text: `${order.amount.toLocaleString('th-TH')} บาท`,
              size: 'xxl',
              weight: 'bold',
              color: THEME.headerTitle,
            },
            {
              type: 'text',
              text: accountLines.join('\n'),
              size: 'xs',
              color: THEME.textPrimary,
              margin: 'xs',
              wrap: true,
            },
          ],
        },
        {
          type: 'text',
          text: paymentImage.url
            ? '1. สแกน QR Code ด้านล่าง หรือโอนเข้าบัญชีตามยอดที่ระบุ\n2. ส่งรูปสลิปการโอนเงินเข้ามาในแชทนี้ได้เลยนะคะ\n3. ระบบจะตรวจสลิปและส่งลิงก์ Google Drive ให้อัตโนมัติทันทีค่ะ'
            : '1. โอนเงินเข้าบัญชีด้านบนตามยอดที่ระบุ\n2. ส่งรูปสลิปการโอนเงินเข้ามาในแชทนี้ได้เลยนะคะ\n3. ระบบจะตรวจสลิปและส่งลิงก์ Google Drive ให้อัตโนมัติทันทีค่ะ',
          size: 'xs',
          color: THEME.textMuted,
          wrap: true,
        },
      ],
    },
    footer: {
      type: 'box',
      layout: 'vertical',
      backgroundColor: THEME.bodyBg,
      paddingAll: '12px',
      contents: [
        {
          type: 'button',
          style: 'secondary',
          color: THEME.pillBg,
          action: {
            type: 'postback',
            label: 'เปลี่ยนชุดชีทที่ต้องการซื้อ',
            data: 'action=menu_sheets',
            displayText: 'เลือกชีทเรียนชุดอื่น',
          },
        },
      ],
    },
  };

  const flexMessage: FlexMessage = {
    type: 'flex',
    altText: `ยอดโอน ${order.amount} บาท สำหรับ ${sheet.title} — โอนแล้วส่งสลิปในแชทนี้ได้เลยนะคะ`,
    contents: bubble,
  };

  if (paymentImage.url) {
    const imageMessage: messagingApi.ImageMessage = {
      type: 'image',
      originalContentUrl: paymentImage.url,
      previewImageUrl: paymentImage.url,
    };
    return [flexMessage, imageMessage];
  }

  return [flexMessage];
}

export function buildSheetDeliveredMessages(
  order: OrderRecord,
  sheet: SheetItem,
  paidAmount: number,
  transRef: string,
  tutorName = 'พี่หวาน'
): Message[] {
  const linkTexts: messagingApi.FlexComponent[] = sheet.driveUrls.map((file, idx) => ({
    type: 'text',
    text:
      sheet.driveUrls.length > 1
        ? `ไฟล์ที่ ${idx + 1}: ${file.url}`
        : file.url,
    size: 'xs',
    color: THEME.headerSubtitle,
    wrap: true,
  }));

  const linkButtons: messagingApi.FlexBox[] = sheet.driveUrls.map((file, idx) =>
    makePillButton({
      label: truncateLabel(
        file.label ||
          (sheet.driveUrls.length > 1
            ? `เปิด Google Drive ไฟล์ที่ ${idx + 1}`
            : 'เปิด Google Drive รับชีทเรียน'),
        40
      ),
      primary: true,
      action: {
        type: 'uri',
        label: truncateLabel(
          file.label ||
            (sheet.driveUrls.length > 1
              ? `เปิด Google Drive ไฟล์ที่ ${idx + 1}`
              : 'เปิด Google Drive รับชีทเรียน'),
          40
        ),
        uri: file.url,
      },
    })
  );

  const bubble: FlexBubble = {
    type: 'bubble',
    size: 'mega',
    header: {
      type: 'box',
      layout: 'vertical',
      backgroundColor: THEME.successHeaderBg,
      paddingAll: '18px',
      contents: [
        {
          type: 'text',
          text: 'ตรวจสอบสลิปสำเร็จ!',
          color: THEME.successTitle,
          size: 'lg',
          weight: 'bold',
        },
        {
          type: 'text',
          text: `ออเดอร์ ${order.id} • ยอด ${paidAmount.toLocaleString('th-TH')} บาท`,
          color: THEME.successTitle,
          size: 'xs',
          margin: 'xs',
        },
      ],
    },
    body: {
      type: 'box',
      layout: 'vertical',
      backgroundColor: THEME.bodyBg,
      spacing: 'md',
      paddingAll: '18px',
      contents: [
        {
          type: 'text',
          text: sheet.title,
          size: 'md',
          weight: 'bold',
          color: THEME.headerTitle,
          wrap: true,
        },
        {
          type: 'text',
          text: `เลขอ้างอิงสลิป: ${transRef}`,
          size: 'xs',
          color: THEME.textMuted,
          wrap: true,
        },
        {
          type: 'text',
          text: 'กดปุ่มด้านล่างเพื่อเข้าดาวน์โหลดไฟล์จาก Google Drive ได้เลยค่ะ',
          size: 'sm',
          color: THEME.textPrimary,
          wrap: true,
        },
        ...linkTexts,
      ],
    },
    footer: {
      type: 'box',
      layout: 'vertical',
      backgroundColor: THEME.bodyBg,
      spacing: 'sm',
      paddingAll: '16px',
      contents: linkButtons,
    },
  };

  const flexMessage: FlexMessage = {
    type: 'flex',
    altText: `ชำระเงินสำเร็จ! ลิงก์ Google Drive สำหรับ ${sheet.title}: ${sheet.driveUrls
      .map((d) => d.url)
      .join(' , ')}`,
    contents: bubble,
  };

  const thankYouMessage: messagingApi.TextMessage = {
    type: 'text',
    text: `ขอบคุณที่มาอุดหนุน${tutorName}นะคะ ไว้โอกาสหน้ามาอุดหนุนใหม่นะคะ ร้ากเด้กๆน้า 🩷`,
  };

  return [flexMessage, thankYouMessage];
}

export function buildSlipRejectedMessage(
  reasonText: string,
  pendingOrder?: OrderRecord
): FlexMessage {
  const contents: messagingApi.FlexComponent[] = [
    {
      type: 'text',
      text: reasonText,
      size: 'sm',
      color: THEME.errorTitle,
      wrap: true,
    },
  ];

  if (pendingOrder) {
    contents.push(
      {
        type: 'separator',
        margin: 'md',
        color: THEME.border,
      },
      {
        type: 'text',
        text: `ออเดอร์ที่รอชำระ: ${pendingOrder.sheetTitle}\nยอดที่ต้องโอน: ${pendingOrder.amount.toLocaleString(
          'th-TH'
        )} บาท (${pendingOrder.id})`,
        size: 'xs',
        color: THEME.textMuted,
        margin: 'md',
        wrap: true,
      }
    );
  }

  return {
    type: 'flex',
    altText: `ตรวจสลิปไม่ผ่าน: ${reasonText}`,
    contents: {
      type: 'bubble',
      size: 'mega',
      header: {
        type: 'box',
        layout: 'vertical',
        backgroundColor: THEME.errorHeaderBg,
        paddingAll: '16px',
        contents: [
          {
            type: 'text',
            text: 'ตรวจสอบสลิปไม่สำเร็จ',
            color: THEME.errorTitle,
            size: 'md',
            weight: 'bold',
          },
        ],
      },
      body: {
        type: 'box',
        layout: 'vertical',
        backgroundColor: THEME.bodyBg,
        spacing: 'sm',
        paddingAll: '16px',
        contents,
      },
      footer: {
        type: 'box',
        layout: 'vertical',
        backgroundColor: THEME.bodyBg,
        paddingAll: '12px',
        contents: [
          {
            type: 'button',
            style: 'secondary',
            color: THEME.pillBg,
            action: {
              type: 'postback',
              label: 'ดูรายการชีทเรียนอีกครั้ง',
              data: 'action=menu_sheets',
              displayText: 'ซื้อชีทเรียน',
            },
          },
        ],
      },
    },
  };
}
