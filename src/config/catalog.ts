import fs from 'node:fs';
import path from 'node:path';
import { z } from 'zod';

const CourseSchema = z.object({
  id: z.string().min(1),
  title: z.string().min(1),
  subtitle: z.string().min(1),
  schedule: z.string().min(1),
  priceLabel: z.string().min(1),
  description: z.string().min(1),
});

const SheetSchema = z.object({
  id: z.string().min(1),
  title: z.string().min(1),
  subtitle: z.string().min(1),
  price: z.number().positive(),
  description: z.string().min(1),
  driveUrl: z.string().url(),
});

const CatalogSchema = z.object({
  tutor: z.object({
    displayName: z.string().min(1),
    headline: z.string().min(1),
    bio: z.string().min(1),
    highlights: z.array(z.string().min(1)).min(1),
  }),
  courses: z.array(CourseSchema).min(1),
  sheets: z.array(SheetSchema).min(1),
});

export type CourseItem = z.infer<typeof CourseSchema>;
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
  return catalog.courses.find((c) => c.id === id);
}

export function findSheetById(catalog: Catalog, id: string): SheetItem | undefined {
  return catalog.sheets.find((s) => s.id === id);
}
