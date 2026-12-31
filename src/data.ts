import { getCollection, getEntry } from "astro:content";
export const tiers = ["flagship", "core", "more"];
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
        card: t.card ?? p.card,
        cover: {
          ...p.cover,
          src: t.coverSrc ?? p.cover.src,
          alt: t.coverAlt ?? p.cover.alt,
        },
        hero: {
          ...p.hero,
          src: t.heroSrc ?? p.hero.src,
          alt: t.heroAlt ?? p.hero.alt,
          caption: t.caption ?? p.hero.caption,
          transcript: t.transcript ?? p.hero.transcript,
        },
      };
    })
    .filter(Boolean)
    .sort(
      (a, b) =>
        tiers.indexOf(a.tier) - tiers.indexOf(b.tier) ||
        a.order - b.order ||
        (b.year ?? 0) - (a.year ?? 0),
    );
  for (const p of projects)
    if (p.tier !== "more" && !(p.card?.problem && p.card?.built && p.card?.value))
      throw Error("Card needs problem, built and value: " + p.slug + " (" + lang + ")");
  return { projects, about, lang, he, home: he ? "/he/" : "/" };
}
// Hide a field while it is empty or still a placeholder.
export const filled = (s?: string | null) =>
  !!s && !/placeholder|להשלמה/i.test(s);
// Split Hebrew text into Latin runs (rendered in <bdi>) and the rest, so
// punctuation such as the final dot of "B.Sc." stays attached to its word.
export function isolate(s: string, he: boolean) {
  if (!he) return [{ t: s, en: false }];
  const out: { t: string; en: boolean }[] = [];
  let last = 0;
  for (const m of s.matchAll(/(?:\d+(?:\.\d+)?)?[A-Za-z][A-Za-z0-9+&-]*(?:\.[A-Za-z0-9]+)*(?: [A-Za-z][A-Za-z0-9+&-]*(?:\.[A-Za-z0-9]+)*)*/g)) {
    let t = m[0];
    const end = m.index! + t.length;
    if (t.includes(".") && s[end] === ".") t += ".";
    if (m.index! > last) out.push({ t: s.slice(last, m.index), en: false });
    out.push({ t, en: true });
    last = m.index! + t.length;
  }
  if (last < s.length) out.push({ t: s.slice(last), en: false });
  return out;
}
