import { defineConfig } from "astro/config";
import { responsiveFigures } from "./src/images.mjs";

export default defineConfig({
  site: "https://zvimeir.github.io",
  output: "static",
  markdown: { remarkPlugins: [responsiveFigures] },
  i18n: { locales: ["en", "he"], defaultLocale: "en", routing: { prefixDefaultLocale: false } },
});
