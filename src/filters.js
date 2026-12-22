const $ = (s) => document.querySelector(s);
const he = document.documentElement.lang === "he";
const q = $("#q"),
  url = new URL(location.href),
  params = url.searchParams;
const words = (s) =>
  s
    .normalize("NFD")
    .replace(/\p{M}/gu, "")
    .toLowerCase()
    .split(/[^\p{L}\p{N}]+/u)
    .filter(Boolean);
const cards = [...document.querySelectorAll(".card")].map((el) => ({
  el,
  tags: JSON.parse(el.dataset.tags),
  terms: words(el.dataset.search),
}));
const chips = [...document.querySelectorAll("[data-k]")];
const groups = ["domain", "tech", "status"];
const selected = new Set(
  chips.filter((b) =>
    params.get(b.dataset.g)?.split(",").includes(b.dataset.k),
  ),
);
const more = $(".more"),
  initial = more?.textContent;
let expanded = false;
q.value = params.get("q") || "";
function update() {
  const query = words(q.value);
  const hits = cards.filter((c) =>
    query.every((w) => c.terms.some((t) => t.startsWith(w))),
  );
  function matches(c, ignore) {
    return groups.every((g) => {
      const active = [...selected].filter((b) => b.dataset.g === g);
      return (
        ignore === g ||
        !active.length ||
        active.some((b) => c.tags[g].includes(b.dataset.k))
      );
    });
  }
  const visible = hits.filter((c) => matches(c));
  for (const c of cards) c.el.hidden = !visible.includes(c);
  for (const b of chips) {
    const { g, k, extra } = b.dataset;
    const n = hits.filter((c) => matches(c, g) && c.tags[g].includes(k)).length;
    b.querySelector(".n").textContent = n;
    b.setAttribute("aria-pressed", selected.has(b));
    b.setAttribute("aria-disabled", !n && !selected.has(b));
    b.hidden = !!extra && !expanded && !selected.has(b);
  }
  const n = visible.length,
    total = cards.length;
  $("#count").textContent =
    (n === total ? total : n + (he ? " מתוך " : " of ") + total) +
    (he ? " פרויקטים" : " projects");
  $(".empty").hidden = !!n;
  $(".empty p").textContent =
    (he ? "אין פרויקטים מתאימים" : "No projects match") +
    (q.value ? " “" + q.value + "”" : "") +
    (he ? " במסננים האלה." : " with these filters.");
  $(".clear-all").hidden = !q.value && !selected.size;
  $("#resetF").hidden = !selected.size;
  $("#resetQ").hidden = $(".clear-q").hidden = !q.value;
  $(".kbd").hidden = !!q.value;
  for (const g of groups) {
    const v = [...selected]
      .filter((b) => b.dataset.g === g)
      .map((b) => b.dataset.k)
      .join(",");
    v ? params.set(g, v) : params.delete(g);
  }
  q.value ? params.set("q", q.value) : params.delete("q");
  history.replaceState(null, "", url);
  document.querySelectorAll(".seg a").forEach((a) => (a.search = url.search));
  try {
    sessionStorage.setItem("filters", url.search);
  } catch {}
}
for (const b of chips)
  b.onclick = () => {
    if (b.getAttribute("aria-disabled") === "true") return;
    selected.has(b) ? selected.delete(b) : selected.add(b);
    update();
  };
if (more)
  more.onclick = () => {
    expanded = !expanded;
    more.setAttribute("aria-expanded", expanded);
    more.textContent = expanded ? (he ? "פחות" : "Show less") : initial;
    update();
  };
let timer;
q.oninput = () => {
  clearTimeout(timer);
  timer = setTimeout(update, 120);
};
function reset(value = "", filters = true) {
  if (filters) selected.clear();
  q.value = value;
  update();
  q.focus();
}
$(".clear-q").onclick = $("#resetQ").onclick = () => reset("", false);
$("#resetF").onclick = () => reset(q.value);
$(".clear-all").onclick = () => reset();
document
  .querySelectorAll("[data-try]")
  .forEach((b) => (b.onclick = () => reset(b.dataset.try)));
addEventListener("keydown", (e) => {
  if (
    e.key === "/" &&
    e.target !== q &&
    !e.ctrlKey &&
    !e.metaKey &&
    !e.altKey
  ) {
    e.preventDefault();
    q.focus();
  }
  if (e.key === "Escape" && e.target === q) reset("", false);
});
update();
$("#controls").hidden = false;
