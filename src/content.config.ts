import { defineCollection, z } from "astro:content";
import { glob } from "astro/loaders";
import { domain, tech, status } from "./content/taxonomy";
const text = z.string().trim().min(1);
const keys = (map: object) => z.enum(Object.keys(map) as [string, ...string[]]);
const image = z.object({
  src: text,
  alt: text,
  fit: z.enum(["cover", "contain"]).optional(),
});
const media = image
  .extend({
    type: z.enum(["image", "loop", "video", "youtube"]),
    caption: text,
    poster: text.optional(),
    captions: text.regex(/\.vtt$/).optional(),
    transcript: text.optional(),
  })
  .refine((m) => m.type === "image" || m.poster, "Missing poster")
  .refine(
    (m) => m.type !== "video" || m.captions,
    "Video requires VTT captions",
  )
  .refine(
    (m) => m.type !== "youtube" || /^[\w-]{11}$/.test(m.src),
    "Use YouTube ID",
  );
// Home-page card. Text is translated; problem/built/value are required for
// lead and core tiers (checked in data.ts), short is enough for the rest.
const card = z
  .object({
    eyebrow: text.optional(),
    meta: text.optional(),
    short: text.max(190),
    problem: text.max(240).optional(),
    complexity: text.max(240).optional(),
    built: text.max(280).optional(),
    value: text.max(240).optional(),
    facts: z.array(z.object({ value: text, label: text })).max(4).optional(),
    image: text.optional(),
    imageAlt: text.optional(),
  })
  .strict();
const copy = z.object({
  title: text.max(40),
  summary: text.max(160),
  pitch: text.max(120),
  role: text,
  stack: z.array(z.object({ name: text, why: text })).min(1),
  keywords: z.array(text).optional(),
  why: text.optional(),
  duration: text.optional(),
  contributions: z.array(text).min(2).max(4).optional(),
  steps: z.array(text).min(3).max(5).optional(),
  card: card.optional(),
});
const translated = copy
  .extend({
    coverAlt: text,
    heroAlt: text,
    // Localised image (e.g. Hebrew text in the picture); falls back to the original.
    coverSrc: text.optional(),
    heroSrc: text.optional(),
    caption: text,
    transcript: text.optional(),
  })
  .strict();
const url = z.string().url().nullable().optional();
const original = copy
  .extend({
    slug: text.regex(/^[a-z0-9]+(-[a-z0-9]+)*$/),
    variant: z.enum(["product", "tool", "research"]),
    domain: z.array(keys(domain)).min(1).max(2),
    tech: z.array(keys(tech)).max(6),
    status: keys(status),
    year: z.number().int().nullable(),
    logo: text.optional(),
    cover: image,
    hero: media,
    links: z
      .object({ code: url, demo: url, readme: url, docs: url, video: url })
      .strict(),
    // Home placement: lead = first row (two large cards), core = second row
    // (three cards), more = carousel. Re-tier by changing this one line.
    tier: z.enum(["lead", "core", "more"]).default("more"),
    // Kept for older entries; the home page uses tier + order.
    featured: z.boolean().default(false),
    order: z.number().default(999),
    draft: z.boolean().default(false),
    longform: z.boolean().default(false),
    // "case": wide case-study layout; the Markdown body carries its own hero and sections.
    layout: z.enum(["case"]).optional(),
    devStatus: z.enum(["live", "testing", "inUse"]).optional(),
    availability: z.enum(["repo", "private", "site"]).optional(),
    license: text.optional(),
    metrics: z
      .array(z.object({ value: text, label: text }))
      .max(3)
      .optional(),
    gallery: z.array(media).optional(),
    quickStart: z.object({ lang: text, code: text }).optional(),
  })
  .strict()
  .refine(
    (p) =>
      p.tech.length > 0 ||
      [
        "english-speaking-coach",
        "competitive-intelligence-skill",
      ].includes(p.slug),
    "Technology required",
  );
const collection = (lang: string, schema: any) =>
  defineCollection({
    loader: glob({ base: "./src/content/projects/" + lang, pattern: "*.md" }),
    schema,
  });
export const collections = {
  projects: collection("en", original),
  translations: collection("he", translated),
  about: defineCollection({
    loader: glob({ base: "./src/content/about", pattern: "*.md" }),
    schema: z.object({
      name: text,
      eyebrow: text,
      lead: z.string().trim(),
      email: z.string().trim(),
      linkedin: text,
      stats: z
        .array(z.object({ value: text, label: text, source: text, href: text }))
        .max(4)
        .optional(),
      award: z
        .object({ title: text, project: text, source: text, href: z.string().url() })
        .optional(),
      timeline: z
        .array(
          z.object({
            year: text,
            title: text,
            detail: text,
            // major: a venture; method: how I work; current: active now.
            kind: z.enum(["major", "method"]).optional(),
            current: z.boolean().optional(),
            href: text.optional(),
          }),
        )
        .min(3)
        .max(8),
    }),
  }),
};
