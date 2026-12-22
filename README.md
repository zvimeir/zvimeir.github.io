# Zvi Meir portfolio

Static Astro site in English at `/` and Hebrew at `/he/`. Use a current Node 22 LTS release and npm.

```sh
npm ci
npm run dev
npm run build
npm run preview
```

The build validates the Markdown collections and writes static files to `dist/`. The Pages workflow builds pushes to main. Select GitHub Actions as the Pages source when ready to publish.

## Add a project

1. Copy `templates/en.md` and `templates/he.md` to `src/content/projects/en/my-project.md` and `src/content/projects/he/my-project.md`. Use the same kebab-case filename in both languages and match the English slug to it.
2. Replace the example text, metadata and links. Choose keys from `src/content/taxonomy.ts`. Keep shared fields in English. The Hebrew file supplies translated text and image descriptions. The three section headings and paragraphs form the story.
3. Put approved assets in `public/` and use root-relative URLs. Provide a 16:10 cover, 16:9 hero and descriptive alt text. For MP4 use a hero like the example below. YouTube uses type `youtube` and an 11-character video ID as src. Supply a poster and enable captions on YouTube.
4. Remove `draft: true` when ready. Run the build and check both routes. Featured entries appear first, followed by ascending order and descending year.

```yaml
hero:
  type: video
  src: /demo.mp4
  poster: /poster.webp
  alt: A walkthrough of the editor
  caption: Creating a page
  captions: /demo.vtt
  transcript: Replace with the full transcript.
```

Optional fields include steps, gallery, quickStart, metrics and contributions. See `src/content.config.ts` for their shapes. Update biography, timeline, public email and LinkedIn URL in `src/content/about/en.md` and `he.md`. Contact placeholders stay inactive until replaced.
