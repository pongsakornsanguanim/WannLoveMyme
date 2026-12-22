import fs from 'node:fs';
import path from 'node:path';
import { z } from 'zod';

const CourseSchema = z.object({
  id: z.string().min(1),
  title: z.string().min(1),
  group: z.string().min(1).optional(),
  priceLabel: z.string().min(1).default('เริ่มต้น 100 บาท/ชม.'),
});

const CourseCardSchema = z.object({
  id: z.string().min(1),
  title: z.string().min(1),
  image: z.string().min(1),
  priceLabel: z.string().min(1).default('เริ่มต้น 100 บาท/ชม.'),
});

const DriveFileSchema = z.object({
  label: z.string().min(1).optional(),
  url: z.string().url(),
});

const SheetSchema = z.object({
  id: z.string().min(1),
  title: z.string().min(1),
  subtitle: z.string().min(1),
  price: z.number().positive(),
  coverImage: z.string().min(1).optional(),
  description: z.string().min(1),
  driveUrls: z.array(DriveFileSchema).min(1),
});

const CatalogSchema = z.object({
  tutor: z.object({
    displayName: z.string().min(1),
    headline: z.string().min(1),
    bio: z.string().min(1),
    highlights: z.array(z.string().min(1)).default([]),
    reviewImages: z.array(z.string().min(1)).default([]),
  }),
  courseRateLabel: z.string().min(1).default('เริ่มต้น 100 บาท/ชม.'),
  courseCards: z.array(CourseCardSchema).default([]),
  courses: z.array(CourseSchema).min(1),
  sheets: z.array(SheetSchema).min(1),
});

export type CourseItem = z.infer<typeof CourseSchema>;
export type CourseCardItem = z.infer<typeof CourseCardSchema>;
export type DriveFileItem = z.infer<typeof DriveFileSchema>;
export type SheetItem = z.infer<typeof SheetSchema>;
export type Catalog = z.infer<typeof CatalogSchema>;

export function loadCatalog(
  catalogPath: string = path.resolve(process.cwd(), 'data/catalog.json')
): Catalog {
  const raw = fs.readFileSync(catalogPath, 'utf-8');
  const parsed = JSON.parse(raw);
  return CatalogSchema.parse(parsed);
}

export function findCourseById(catalog: Catalog, id: string): CourseItem | undefined {
  const fromCourses = catalog.courses.find((c) => c.id === id);
  if (fromCourses) {
    return fromCourses;
  }
  const fromCard = catalog.courseCards.find((c) => c.id === id);
  if (fromCard) {
    return {
      id: fromCard.id,
      title: fromCard.title,
      priceLabel: fromCard.priceLabel || catalog.courseRateLabel,
    };
  }
  return undefined;
}

export function findSheetById(catalog: Catalog, id: string): SheetItem | undefined {
  return catalog.sheets.find((s) => s.id === id);
}
