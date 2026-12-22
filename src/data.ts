import { getCollection, getEntry } from "astro:content";
export async function portfolio(lang: string) {
  const he = lang === "he";
  const about = await getEntry("about", lang);
  const originals = await getCollection("projects");
  const translations = await getCollection("translations");
  for (const t of translations)
    if (!originals.some((p) => p.id === t.id))
      throw Error("Unpaired translation " + t.id);
  const projects = originals
    .filter((p) => !p.data.draft)
    .map((entry) => {
      const p = entry.data;
      if (p.slug !== entry.id) throw Error("Slug mismatch " + entry.id);
      const local = he ? translations.find((t) => t.id === entry.id) : entry;
      if (!local) return null;
      const t = local.data;
      if (t.why && p.slug !== "english-speaking-coach")
        throw Error("Unexpected why section");
      return {
        ...p,
        ...t,
        entry: local,
        translated: translations.some((t) => t.id === entry.id),
        cover: { ...p.cover, alt: t.coverAlt ?? p.cover.alt },
        hero: {
          ...p.hero,
          alt: t.heroAlt ?? p.hero.alt,
          caption: t.caption ?? p.hero.caption,
          transcript: t.transcript ?? p.hero.transcript,
        },
      };
    })
    .filter(Boolean)
    .sort(
      (a, b) =>
        Number(b.featured) - Number(a.featured) ||
        a.order - b.order ||
        b.year - a.year,
    );
  return { projects, about, lang, he, home: he ? "/he/" : "/" };
}
