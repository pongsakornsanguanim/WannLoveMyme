import type { messagingApi } from '@line/bot-sdk';
import type { Catalog, CourseItem, SheetItem } from '../config/catalog';
import type { AppEnv } from '../config/env';
import type { OrderRecord } from '../db/database';
import type { PaymentImageResolution } from '../services/promptpay';

type Message = messagingApi.Message;
type FlexBubble = messagingApi.FlexBubble;
type FlexMessage = messagingApi.FlexMessage;

const THEME = {
  headerBg: '#FBCFE8',
  headerTitle: '#831843',
  headerSubtitle: '#9D174D',
  bodyBg: '#FFFFFF',
  softBg: '#FDF2F8',
  pillBg: '#FCE7F3',
  pillText: '#831843',
  accent: '#DB2777',
  accentText: '#FFFFFF',
  lineGreen: '#06C755',
  successHeaderBg: '#DCFCE7',
  successTitle: '#166534',
  errorHeaderBg: '#FEE2E2',
  errorTitle: '#991B1B',
  textPrimary: '#1F2937',
  textMuted: '#6B7280',
};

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
  const highlightBoxes: messagingApi.FlexComponent[] = catalog.tutor.highlights.map(
    (item) => ({
      type: 'box',
      layout: 'horizontal',
      spacing: 'sm',
      contents: [
        {
          type: 'text',
          text: '♥',
          size: 'sm',
          color: THEME.accent,
          weight: 'bold',
          flex: 0,
        },
        {
          type: 'text',
          text: item,
          size: 'sm',
          color: THEME.textPrimary,
          wrap: true,
          flex: 1,
        },
      ],
    })
  );

  const bodyContents: messagingApi.FlexComponent[] = [
    {
      type: 'text',
      text: catalog.tutor.bio,
      size: 'sm',
      color: THEME.textPrimary,
      wrap: true,
    },
  ];

  if (highlightBoxes.length > 0) {
    bodyContents.push(
      { type: 'separator', margin: 'md', color: THEME.headerBg },
      ...highlightBoxes
    );
  }

  const bubble: FlexBubble = {
    type: 'bubble',
    size: 'mega',
    header: {
      type: 'box',
      layout: 'vertical',
      backgroundColor: THEME.headerBg,
      paddingAll: '20px',
      contents: [
        {
          type: 'text',
          text: `สวัสดีค่า ${catalog.tutor.displayName || env.TUTOR_NAME}`,
          color: THEME.headerTitle,
          size: 'xl',
          weight: 'bold',
          wrap: true,
        },
        {
          type: 'text',
          text: catalog.tutor.headline,
          color: THEME.headerSubtitle,
          size: 'sm',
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
      paddingAll: '20px',
      contents: bodyContents,
    },
    footer: {
      type: 'box',
      layout: 'horizontal',
      backgroundColor: THEME.bodyBg,
      spacing: 'sm',
      paddingAll: '16px',
      contents: [
        {
          type: 'button',
          style: 'primary',
          color: THEME.accent,
          action: {
            type: 'postback',
            label: 'ลงคอร์สเรียน',
            data: 'action=menu_courses',
            displayText: 'ลงคอร์สเรียน',
          },
        },
        {
          type: 'button',
          style: 'secondary',
          color: THEME.pillBg,
          action: {
            type: 'postback',
            label: 'ซื้อชีทเรียน',
            data: 'action=menu_sheets',
            displayText: 'ซื้อชีทเรียน',
          },
        },
      ],
    },
  };

  const flex: FlexMessage = {
    type: 'flex',
    altText: `ยินดีต้อนรับสู่ ${catalog.tutor.displayName} — กดเลือกลงคอร์สเรียนหรือซื้อชีทเรียนได้เลยนะคะ`,
    contents: bubble,
  };

  return [flex];
}

export function buildCoursesCarouselMessage(catalog: Catalog): FlexMessage {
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

export function buildTutorContactMessage(course: CourseItem, env: AppEnv): FlexMessage {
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
      color: THEME.accent,
      wrap: true,
    },
    {
      type: 'text',
      text: `กดปุ่มด้านล่างเพื่อทักไลน์ส่วนตัว${env.TUTOR_NAME} นัดวันเวลาเรียนหรือสอบถามรายละเอียดเพิ่มเติมได้เลยนะคะ`,
      size: 'sm',
      color: THEME.textPrimary,
      wrap: true,
    },
  ];

  if (env.TUTOR_LINE_ID.trim()) {
    bodyContents.push({
      type: 'box',
      layout: 'vertical',
      backgroundColor: THEME.softBg,
      cornerRadius: '10px',
      paddingAll: '12px',
      contents: [
        {
          type: 'text',
          text: `LINE ID ส่วนตัว: ${env.TUTOR_LINE_ID}`,
          size: 'sm',
          weight: 'bold',
          color: THEME.headerTitle,
          wrap: true,
        },
      ],
    });
  }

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
          text: 'กดปุ่มด้านล่างเพื่อทักไลน์ส่วนตัวได้เลยค่ะ',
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
        {
          type: 'button',
          style: 'primary',
          color: THEME.lineGreen,
          action: {
            type: 'uri',
            label: truncateLabel(`ทักไลน์ส่วนตัว${env.TUTOR_NAME}`, 40),
            uri: env.TUTOR_LINE_URL,
          },
        },
        {
          type: 'button',
          style: 'secondary',
          color: THEME.pillBg,
          action: {
            type: 'postback',
            label: 'ดูบทเรียนอื่น',
            data: 'action=menu_courses',
            displayText: 'ดูบทคอร์สเรียนทั้งหมด',
          },
        },
      ],
    },
  };

  return {
    type: 'flex',
    altText: `ทักไลน์ส่วนตัว${env.TUTOR_NAME} สำหรับ ${course.title}: ${env.TUTOR_LINE_URL}`,
    contents: bubble,
  };
}

export function buildSheetsCarouselMessage(catalog: Catalog): FlexMessage {
  const bubbles: FlexBubble[] = catalog.sheets.slice(0, 12).map((sheet) => ({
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
          text: sheet.title,
          color: THEME.headerTitle,
          size: 'lg',
          weight: 'bold',
          wrap: true,
        },
        {
          type: 'text',
          text: `ชีทสรุป PDF • ราคา ${sheet.price.toLocaleString('th-TH')} บาท`,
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
      contents: [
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
        makePillButton({
          label: `ซื้อชุดนี้ (${sheet.price.toLocaleString('th-TH')} บาท)`,
          primary: true,
          action: {
            type: 'postback',
            label: truncateLabel(`ซื้อชีท (${sheet.price} บาท)`, 40),
            data: `action=select_sheet&sheetId=${encodeURIComponent(sheet.id)}`,
            displayText: `ซื้อชีท: ${sheet.title}`,
          },
        }),
      ],
    },
  }));

  return {
    type: 'flex',
    altText: 'เลือกบทชีทเรียนที่ต้องการซื้อ',
    contents: {
      type: 'carousel',
      contents: bubbles,
    },
  };
}

export function buildPaymentMessage(
  order: OrderRecord,
  sheet: SheetItem,
  env: AppEnv,
  paymentImage: PaymentImageResolution
): FlexMessage {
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
    ...(paymentImage.url
      ? {
          hero: {
            type: 'image',
            url: paymentImage.url,
            size: 'full',
            aspectRatio: paymentImage.isCustomCard ? '828:1174' : '1:1',
            aspectMode: 'fit',
            backgroundColor: '#FFFFFF',
          },
        }
      : {}),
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
              color: THEME.accent,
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
            ? '1. สแกน QR Code ด้านบน หรือโอนเข้าบัญชีตามยอดที่ระบุ\n2. ส่งรูปสลิปการโอนเงินเข้ามาในแชทนี้ได้เลยนะคะ\n3. ระบบจะตรวจสลิปและส่งลิงก์ Google Drive ให้อัตโนมัติทันทีค่ะ'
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

  return {
    type: 'flex',
    altText: `ยอดโอน ${order.amount} บาท สำหรับ ${sheet.title} — โอนแล้วส่งสลิปในแชทนี้ได้เลยนะคะ`,
    contents: bubble,
  };
}

export function buildSheetDeliveredMessage(
  order: OrderRecord,
  sheet: SheetItem,
  paidAmount: number,
  transRef: string
): FlexMessage {
  const linkTexts: messagingApi.FlexComponent[] = sheet.driveUrls.map((file, idx) => ({
    type: 'text',
    text:
      sheet.driveUrls.length > 1
        ? `ไฟล์ที่ ${idx + 1}: ${file.url}`
        : file.url,
    size: 'xs',
    color: THEME.accent,
    wrap: true,
  }));

  const linkButtons: messagingApi.FlexButton[] = sheet.driveUrls.map((file, idx) => ({
    type: 'button',
    style: 'primary',
    color: THEME.accent,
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
  }));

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
          text: `ขอบคุณที่อุดหนุน ${sheet.title} นะคะ 💕`,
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

  return {
    type: 'flex',
    altText: `ชำระเงินสำเร็จ! ลิงก์ Google Drive สำหรับ ${sheet.title}: ${sheet.driveUrls
      .map((d) => d.url)
      .join(' , ')}`,
    contents: bubble,
  };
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
        color: THEME.headerBg,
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
