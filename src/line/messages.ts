import type { messagingApi } from '@line/bot-sdk';
import type { Catalog, CourseItem, SheetItem } from '../config/catalog';
import type { AppEnv } from '../config/env';
import type { OrderRecord } from '../db/database';

type Message = messagingApi.Message;
type FlexBubble = messagingApi.FlexBubble;
type FlexMessage = messagingApi.FlexMessage;

export function buildWelcomeMessages(catalog: Catalog, env: AppEnv): Message[] {
  const highlightBoxes: messagingApi.FlexComponent[] = catalog.tutor.highlights.map(
    (item) => ({
      type: 'box',
      layout: 'horizontal',
      spacing: 'sm',
      contents: [
        {
          type: 'text',
          text: '✓',
          size: 'sm',
          color: '#0D9488',
          weight: 'bold',
          flex: 0,
        },
        {
          type: 'text',
          text: item,
          size: 'sm',
          color: '#334155',
          wrap: true,
          flex: 1,
        },
      ],
    })
  );

  const bubble: FlexBubble = {
    type: 'bubble',
    size: 'mega',
    header: {
      type: 'box',
      layout: 'vertical',
      backgroundColor: '#0F766E',
      paddingAll: '20px',
      contents: [
        {
          type: 'text',
          text: `สวัสดีครับ! ${catalog.tutor.displayName || env.TUTOR_NAME}`,
          color: '#FFFFFF',
          size: 'xl',
          weight: 'bold',
          wrap: true,
        },
        {
          type: 'text',
          text: catalog.tutor.headline,
          color: '#CCFBF1',
          size: 'sm',
          margin: 'xs',
          wrap: true,
        },
      ],
    },
    body: {
      type: 'box',
      layout: 'vertical',
      spacing: 'md',
      paddingAll: '20px',
      contents: [
        {
          type: 'text',
          text: catalog.tutor.bio,
          size: 'sm',
          color: '#334155',
          wrap: true,
        },
        {
          type: 'separator',
          margin: 'md',
        },
        {
          type: 'text',
          text: 'จุดเด่นของคอร์สและชีทสรุป',
          size: 'sm',
          weight: 'bold',
          color: '#0F172A',
        },
        ...highlightBoxes,
      ],
    },
    footer: {
      type: 'box',
      layout: 'horizontal',
      spacing: 'sm',
      paddingAll: '16px',
      contents: [
        {
          type: 'button',
          style: 'primary',
          color: '#0F766E',
          action: {
            type: 'postback',
            label: 'ลงคอร์สเรียน',
            data: 'action=menu_courses',
            displayText: 'ลงคอร์สเรียน',
          },
        },
        {
          type: 'button',
          style: 'primary',
          color: '#EA580C',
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
    altText: `ยินดีต้อนรับสู่ ${catalog.tutor.displayName} — กดเลือกลงคอร์สเรียนหรือซื้อชีทเรียนได้เลยครับ`,
    contents: bubble,
  };

  return [flex];
}

export function buildCoursesCarouselMessage(catalog: Catalog): FlexMessage {
  const bubbles: FlexBubble[] = catalog.courses.slice(0, 12).map((course) => ({
    type: 'bubble',
    size: 'kilo',
    header: {
      type: 'box',
      layout: 'vertical',
      backgroundColor: '#0F766E',
      paddingAll: '16px',
      contents: [
        {
          type: 'text',
          text: 'คอร์สเรียน',
          color: '#CCFBF1',
          size: 'xs',
          weight: 'bold',
        },
        {
          type: 'text',
          text: course.title,
          color: '#FFFFFF',
          size: 'md',
          weight: 'bold',
          margin: 'xs',
          wrap: true,
        },
      ],
    },
    body: {
      type: 'box',
      layout: 'vertical',
      spacing: 'sm',
      paddingAll: '16px',
      contents: [
        {
          type: 'text',
          text: course.subtitle,
          size: 'sm',
          weight: 'bold',
          color: '#0F172A',
          wrap: true,
        },
        {
          type: 'text',
          text: course.description,
          size: 'xs',
          color: '#475569',
          wrap: true,
        },
        {
          type: 'separator',
          margin: 'sm',
        },
        {
          type: 'text',
          text: `รูปแบบ: ${course.schedule}`,
          size: 'xs',
          color: '#334155',
          wrap: true,
        },
        {
          type: 'text',
          text: `ค่าเรียน: ${course.priceLabel}`,
          size: 'xs',
          weight: 'bold',
          color: '#0F766E',
          wrap: true,
        },
      ],
    },
    footer: {
      type: 'box',
      layout: 'vertical',
      paddingAll: '12px',
      contents: [
        {
          type: 'button',
          style: 'primary',
          color: '#0F766E',
          action: {
            type: 'postback',
            label: 'เลือกบทนี้ / ทักติวเตอร์',
            data: `action=select_course&courseId=${encodeURIComponent(course.id)}`,
            displayText: `สนใจลงคอร์ส: ${course.title}`,
          },
        },
      ],
    },
  }));

  return {
    type: 'flex',
    altText: 'เลือกบทเรียนที่ต้องการลงคอร์สกับติวเตอร์',
    contents: {
      type: 'carousel',
      contents: bubbles,
    },
  };
}

export function buildTutorContactMessage(course: CourseItem, env: AppEnv): FlexMessage {
  const bubble: FlexBubble = {
    type: 'bubble',
    size: 'mega',
    header: {
      type: 'box',
      layout: 'vertical',
      backgroundColor: '#0F766E',
      paddingAll: '18px',
      contents: [
        {
          type: 'text',
          text: 'ติดต่อลงคอร์สเรียนกับติวเตอร์',
          color: '#FFFFFF',
          size: 'lg',
          weight: 'bold',
          wrap: true,
        },
      ],
    },
    body: {
      type: 'box',
      layout: 'vertical',
      spacing: 'md',
      paddingAll: '18px',
      contents: [
        {
          type: 'text',
          text: 'บทที่เลือก:',
          size: 'xs',
          color: '#64748B',
        },
        {
          type: 'text',
          text: course.title,
          size: 'md',
          weight: 'bold',
          color: '#0F172A',
          wrap: true,
        },
        {
          type: 'text',
          text: `กดปุ่มด้านล่างเพื่อเพิ่มเพื่อนและทักไลน์ส่วนตัวของ ${env.TUTOR_NAME} เพื่อนัดวันเวลาเรียนได้เลยครับ`,
          size: 'sm',
          color: '#334155',
          wrap: true,
        },
        {
          type: 'box',
          layout: 'vertical',
          backgroundColor: '#F0FDFA',
          cornerRadius: '8px',
          paddingAll: '12px',
          contents: [
            {
              type: 'text',
              text: `LINE ID ส่วนตัว: ${env.TUTOR_LINE_ID}`,
              size: 'sm',
              weight: 'bold',
              color: '#0F766E',
              wrap: true,
            },
            {
              type: 'text',
              text: `แจ้งติวเตอร์ว่า: "สนใจลงเรียน ${course.title}"`,
              size: 'xs',
              color: '#334155',
              margin: 'xs',
              wrap: true,
            },
          ],
        },
      ],
    },
    footer: {
      type: 'box',
      layout: 'vertical',
      spacing: 'sm',
      paddingAll: '16px',
      contents: [
        {
          type: 'button',
          style: 'primary',
          color: '#06C755',
          action: {
            type: 'uri',
            label: 'เปิดไลน์ส่วนตัวติวเตอร์',
            uri: env.TUTOR_LINE_URL,
          },
        },
        {
          type: 'button',
          style: 'secondary',
          action: {
            type: 'postback',
            label: 'เลือกบทเรียนอื่น',
            data: 'action=menu_courses',
            displayText: 'ดูคอร์สเรียนทั้งหมด',
          },
        },
      ],
    },
  };

  return {
    type: 'flex',
    altText: `ติดต่อ ${env.TUTOR_NAME} สำหรับ ${course.title}: ${env.TUTOR_LINE_URL}`,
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
      backgroundColor: '#EA580C',
      paddingAll: '16px',
      contents: [
        {
          type: 'text',
          text: 'ชีทสรุป PDF',
          color: '#FFEDD5',
          size: 'xs',
          weight: 'bold',
        },
        {
          type: 'text',
          text: sheet.title,
          color: '#FFFFFF',
          size: 'md',
          weight: 'bold',
          margin: 'xs',
          wrap: true,
        },
      ],
    },
    body: {
      type: 'box',
      layout: 'vertical',
      spacing: 'sm',
      paddingAll: '16px',
      contents: [
        {
          type: 'text',
          text: sheet.subtitle,
          size: 'sm',
          weight: 'bold',
          color: '#0F172A',
          wrap: true,
        },
        {
          type: 'text',
          text: sheet.description,
          size: 'xs',
          color: '#475569',
          wrap: true,
        },
        {
          type: 'separator',
          margin: 'sm',
        },
        {
          type: 'text',
          text: `ราคา ${sheet.price.toLocaleString('th-TH')} บาท`,
          size: 'lg',
          weight: 'bold',
          color: '#EA580C',
        },
      ],
    },
    footer: {
      type: 'box',
      layout: 'vertical',
      paddingAll: '12px',
      contents: [
        {
          type: 'button',
          style: 'primary',
          color: '#EA580C',
          action: {
            type: 'postback',
            label: `ซื้อชีท (${sheet.price} บาท)`,
            data: `action=select_sheet&sheetId=${encodeURIComponent(sheet.id)}`,
            displayText: `ซื้อชีท: ${sheet.title}`,
          },
        },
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
  qrImageUrl: string | null
): FlexMessage {
  const bubble: FlexBubble = {
    type: 'bubble',
    size: 'mega',
    header: {
      type: 'box',
      layout: 'vertical',
      backgroundColor: '#1E293B',
      paddingAll: '18px',
      contents: [
        {
          type: 'text',
          text: 'ชำระเงินผ่าน PromptPay',
          color: '#FFFFFF',
          size: 'lg',
          weight: 'bold',
        },
        {
          type: 'text',
          text: `รหัสออเดอร์: ${order.id}`,
          color: '#CBD5E1',
          size: 'xs',
          margin: 'xs',
        },
      ],
    },
    ...(qrImageUrl
      ? {
          hero: {
            type: 'image',
            url: qrImageUrl,
            size: 'full',
            aspectRatio: '1:1',
            aspectMode: 'fit',
            backgroundColor: '#FFFFFF',
          },
        }
      : {}),
    body: {
      type: 'box',
      layout: 'vertical',
      spacing: 'md',
      paddingAll: '18px',
      contents: [
        {
          type: 'text',
          text: sheet.title,
          size: 'md',
          weight: 'bold',
          color: '#0F172A',
          wrap: true,
        },
        {
          type: 'box',
          layout: 'vertical',
          backgroundColor: '#FFF7ED',
          cornerRadius: '8px',
          paddingAll: '12px',
          contents: [
            {
              type: 'text',
              text: 'ยอดเงินที่ต้องโอน',
              size: 'xs',
              color: '#9A3412',
            },
            {
              type: 'text',
              text: `${order.amount.toLocaleString('th-TH')} บาท`,
              size: 'xxl',
              weight: 'bold',
              color: '#EA580C',
            },
            {
              type: 'text',
              text: `PromptPay: ${env.PROMPTPAY_ID} (${env.PROMPTPAY_ACCOUNT_NAME})`,
              size: 'xs',
              color: '#334155',
              margin: 'xs',
              wrap: true,
            },
          ],
        },
        {
          type: 'text',
          text: qrImageUrl
            ? '1. บันทึกภาพหรือสแกน QR Code ด้านบนเพื่อโอนเงินตามยอด\n2. ส่งรูปสลิปการโอนเงินเข้ามาในแชทนี้ได้เลย\n3. ระบบจะตรวจสลิปและส่งลิงก์ Google Drive ให้อัตโนมัติทันทีครับ'
            : '1. โอนเงินเข้าหมายเลข PromptPay ด้านบนตามยอดที่ระบุ\n2. ส่งรูปสลิปการโอนเงินเข้ามาในแชทนี้ได้เลย\n3. ระบบจะตรวจสลิปและส่งลิงก์ Google Drive ให้อัตโนมัติทันทีครับ',
          size: 'xs',
          color: '#475569',
          wrap: true,
        },
      ],
    },
    footer: {
      type: 'box',
      layout: 'vertical',
      paddingAll: '12px',
      contents: [
        {
          type: 'button',
          style: 'secondary',
          action: {
            type: 'postback',
            label: 'เปลี่ยนบทชีทที่ต้องการซื้อ',
            data: 'action=menu_sheets',
            displayText: 'เลือกชีทเรียนบทอื่น',
          },
        },
      ],
    },
  };

  return {
    type: 'flex',
    altText: `ยอดโอน ${order.amount} บาท สำหรับ ${sheet.title} — โอนแล้วส่งสลิปในแชทนี้ได้เลยครับ`,
    contents: bubble,
  };
}

export function buildSheetDeliveredMessage(
  order: OrderRecord,
  sheet: SheetItem,
  paidAmount: number,
  transRef: string
): FlexMessage {
  const bubble: FlexBubble = {
    type: 'bubble',
    size: 'mega',
    header: {
      type: 'box',
      layout: 'vertical',
      backgroundColor: '#15803D',
      paddingAll: '18px',
      contents: [
        {
          type: 'text',
          text: 'ตรวจสอบสลิปสำเร็จ!',
          color: '#FFFFFF',
          size: 'lg',
          weight: 'bold',
        },
        {
          type: 'text',
          text: `ออเดอร์ ${order.id} • ยอด ${paidAmount.toLocaleString('th-TH')} บาท`,
          color: '#DCFCE7',
          size: 'xs',
          margin: 'xs',
        },
      ],
    },
    body: {
      type: 'box',
      layout: 'vertical',
      spacing: 'md',
      paddingAll: '18px',
      contents: [
        {
          type: 'text',
          text: `ขอบคุณที่สั่งซื้อ ${sheet.title} ครับ`,
          size: 'md',
          weight: 'bold',
          color: '#0F172A',
          wrap: true,
        },
        {
          type: 'text',
          text: `เลขอ้างอิงสลิป: ${transRef}`,
          size: 'xs',
          color: '#64748B',
          wrap: true,
        },
        {
          type: 'text',
          text: 'สามารถกดปุ่มด้านล่างเพื่อเข้าดาวน์โหลดไฟล์ชีทจาก Google Drive ได้ทันทีเลยครับ',
          size: 'sm',
          color: '#334155',
          wrap: true,
        },
        {
          type: 'text',
          text: sheet.driveUrl,
          size: 'xs',
          color: '#0F766E',
          wrap: true,
        },
      ],
    },
    footer: {
      type: 'box',
      layout: 'vertical',
      paddingAll: '16px',
      contents: [
        {
          type: 'button',
          style: 'primary',
          color: '#15803D',
          action: {
            type: 'uri',
            label: 'เปิด Google Drive รับชีทเรียน',
            uri: sheet.driveUrl,
          },
        },
      ],
    },
  };

  return {
    type: 'flex',
    altText: `ชำระเงินสำเร็จ! รับลิงก์ Google Drive สำหรับ ${sheet.title}: ${sheet.driveUrl}`,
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
      color: '#B91C1C',
      wrap: true,
    },
  ];

  if (pendingOrder) {
    contents.push(
      {
        type: 'separator',
        margin: 'md',
      },
      {
        type: 'text',
        text: `ออเดอร์ที่รอชำระ: ${pendingOrder.sheetTitle}\nยอดที่ต้องโอน: ${pendingOrder.amount.toLocaleString(
          'th-TH'
        )} บาท (${pendingOrder.id})`,
        size: 'xs',
        color: '#475569',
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
        backgroundColor: '#DC2626',
        paddingAll: '16px',
        contents: [
          {
            type: 'text',
            text: 'ตรวจสอบสลิปไม่สำเร็จ',
            color: '#FFFFFF',
            size: 'md',
            weight: 'bold',
          },
        ],
      },
      body: {
        type: 'box',
        layout: 'vertical',
        spacing: 'sm',
        paddingAll: '16px',
        contents,
      },
      footer: {
        type: 'box',
        layout: 'vertical',
        paddingAll: '12px',
        contents: [
          {
            type: 'button',
            style: 'secondary',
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
