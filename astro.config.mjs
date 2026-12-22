import {defineConfig} from 'astro/config'
export default defineConfig({output:'static', i18n:{locales:['en','he'],defaultLocale:'en',routing:{prefixDefaultLocale:false}}})
