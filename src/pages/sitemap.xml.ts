import { portfolio } from "../data";

export async function GET({ site }) {
  const { projects } = await portfolio("en");
  const paths = ["", "projects/", ...projects.map(p => "projects/" + p.slug + "/")];
  const entries = paths.map(path => {
    const languages = !path || path === "projects/" || projects.find(p => path === "projects/" + p.slug + "/")?.translated
      ? ["en", "he"] : ["en"];
    const url = lang => new URL((lang === "he" ? "/he/" : "/") + path, site).href;
    const links = [...languages, "x-default"].map(lang =>
      `<xhtml:link rel="alternate" hreflang="${lang}" href="${url(lang)}"/>`).join("");
    return languages.map(lang => `<url><loc>${url(lang)}</loc>${links}</url>`).join("\n");
  });
  return new Response(`<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
${entries.join("\n")}
</urlset>`, { headers: { "Content-Type": "application/xml" } });
}
