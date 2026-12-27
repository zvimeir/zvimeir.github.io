import images from "./images.json" with { type: "json" };

export function imageAttrs(src, sizes) {
  return images[src] ? { ...images[src], sizes } : {};
}

// Raw HTML figures in Markdown bypass Astro's image components.
export function responsiveFigures() {
  function visit(node) {
    if (node.type === "html") {
      node.value = node.value.replace(/<img src="([^"]+)"([^>]*?)\s*\/?>/g, (tag, src, attrs) => {
        if (!images[src] || attrs.includes("srcset=")) return tag;
        const sizes = src.includes("logo") ? "64px" :
          attrs.includes('width="260"') || node.value.includes('class="phone"') ? "250px" :
          src.endsWith("/sms-send.webp") ? "(max-width: 460px) 92vw, 420px" :
          "(max-width: 800px) 94vw, 760px";
        const rest = attrs.replace(/ (width|height|loading|decoding)="[^"]*"/g, "");
        const {width,height,srcset} = imageAttrs(src, sizes);
        return `<img src="${src}"${rest} width="${width}" height="${height}" loading="lazy" decoding="async" srcset="${srcset}" sizes="${sizes}" />`;
      });
    }
    node.children?.forEach(visit);
  }
  return visit;
}
