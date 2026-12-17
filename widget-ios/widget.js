// Coach-Widget: Readiness, heutige Einheit, Woche aus dem Coaching-Dashboard (widget.json schreibt der Generator)
const SRC = "https://hallo-jpg.github.io/coaching-dashboard/widget.json";
const FULL = { maxWidth: "infinity", maxHeight: "infinity" };
const system = ({ ground = { light: "#FFFFFF", dark: "#1F1F1F" }, well = { light: "#F4F4F4", dark: "#2C2C2C" }, ink = { light: "#1A1A1A", dark: "#EFEFEF" }, gray = { light: "#1A1A1AB3", dark: "#EFEFEFB3" }, accent = ink, muted = { light: "#1A1A1A9E", dark: "#EFEFEF8C" } } = {}) => {
  const t = (s, font, weight, o = {}) => Text(String(s), { font, weight, color: ink, lineLimit: 1, ...o });
  return { ground, well, ink, gray, accent, muted, t, second: (s, font = 15, o = {}) => t(s, font, "regular", { color: gray, ...o }),
    round: (icon, label, action, args, o = {}) => Button({ action, args }, Icon(icon, { label, font: 17, color: gray, width: 32, height: 32, ...o })),
    root: { containerBackground: { linear: [ground, ground] }, tint: accent, color: ink, lineGap: 3, padding: 4, ...FULL } }; };
const DAY = 86400000;
const dayAt = (year, month, day) => Date.UTC(year, month - 1, day) / DAY;
const FORMATS = new Map(), formatOf = (locale, options) => { const key = locale + JSON.stringify(options); if (!FORMATS.has(key)) FORMATS.set(key, new Intl.DateTimeFormat(locale, options)); return FORMATS.get(key); };
const dayOf = (when, zone) => {
  if (typeof when === "string" && /^\d{4}-\d{2}-\d{2}([T ][\d:.]+)?$/.test(when)) return dayAt(+when.slice(0, 4), +when.slice(5, 7), +when.slice(8, 10));
  if (typeof when === "number" && Math.abs(when) < 1e7) return when;
  const date = new Date(typeof when === "number" && when >= 1e9 && when < 4e9 ? when * 1000 : when ?? NaN), p = {};
  if (isNaN(date)) return NaN;
  for (const { type, value } of formatOf("en-US", { timeZone: zone, year: "numeric", month: "numeric", day: "numeric" }).formatToParts(date)) p[type] = +value;
  return dayAt(p.year, p.month, p.day);
};
const midnights = (now, n = 3) => Array.from({ length: n }, (_, i) => { const d = new Date(now); return { at: new Date(d.getFullYear(), d.getMonth(), d.getDate() + i + 1).getTime() + 1000, state: {} }; });

const LEFT = { maxWidth: "infinity", frameAlign: "leading" };
const GREEN = "#3DDC84", YELLOW = "#F5C542", RED = "#FF6B5E", TRACK = "#F3F5F726";
const { t, second, round, muted: MUTED, gray: GRAY, root: base } = system({ ground: "#14181D", well: "#222831", ink: "#F3F5F7", gray: "#F3F5F7B3", muted: "#F3F5F78C", accent: GREEN });
const WD = ["So", "Mo", "Di", "Mi", "Do", "Fr", "Sa"];
const rColor = v => (v >= 80 ? GREEN : v >= 60 ? YELLOW : RED);
const rWord = v => (v >= 80 ? "gut" : v >= 60 ? "mittel" : "niedrig");
const num = v => (v == null || isNaN(v) ? "–" : String(Math.round(v)).replace("-", "−"));
const wd = d => WD[new Date(dayOf(d.date) * DAY).getUTCDay()];
const when = (d, today) => { const n = dayOf(d.date) - today; return n === 0 ? "Heute" : n === 1 ? "Morgen" : wd(d); };
const stateWord = d => (d.rest ? "Ruhetag" : d.done ? "erledigt" : d.kern ? "Kern" : d.tss + " TSS");

// Readiness-Ring: dicke Linie auf 15-%-Spur, Wert in der Mitte
const ring = (v, d) => ZStack({ width: d, height: d, label: v == null ? "Readiness offen" : "Readiness " + v + ", " + rWord(v), privacy: true },
  Circle({ stroke: TRACK, lineWidth: d / 9 }),
  v == null ? null : Circle({ trim: [0, Math.max(0.01, v / 100)], stroke: rColor(v), lineWidth: d / 9, lineCap: "round", rotation: -90 }),
  t(v == null ? "–" : v, 28, "bold", { contentTransition: "numericText", accentable: true }));

const kernIcon = on => Icon("target", { font: 17, color: GREEN, label: "Kern-Einheit", hidden: !on });
const statusIcon = d => d.rest ? Icon("moon", { font: 17, color: MUTED, label: "Ruhetag" })
  : Icon(d.done ? "check-circle" : "circle", { font: 17, style: d.done ? "fill" : "regular", color: d.done ? GREEN : MUTED, label: (d.done ? "Erledigt: " : "Offen: ") + d.short });
const weekBar = (data, w) => ZStack({ align: "leading", width: w, height: 6, clip: "capsule" },
  Capsule({ fill: TRACK }), Capsule({ fill: GREEN, width: Math.max(6, Math.min(1, (data?.tss_done ?? 0) / (data?.tss_plan || 1)) * w) }));

// Zeilen: kompakt (small/medium, 2 Zeilen à 13) und Wochenzeile (large+, 1 Zeile à 15)
const twoLine = (d, today, h, icons) => HStack({ height: h, spacing: 8, maxWidth: "infinity" },
  VStack({ align: "leading", spacing: 4, ...LEFT },
    t(d.short, 13, "semibold", { color: d.done || d.rest ? GRAY : base.color, ...LEFT }),
    t(when(d, today) + " · " + stateWord(d), 13, "regular", { color: dayOf(d.date) === today ? GREEN : GRAY, ...LEFT })),
  icons ? kernIcon(d.kern) : null, icons ? statusIcon(d) : null);
const weekRow = (d, today, h) => HStack({ height: h, spacing: 10, maxWidth: "infinity" },
  t(wd(d), 15, "semibold", { color: dayOf(d.date) === today ? GREEN : MUTED, width: 28, frameAlign: "leading" }),
  t(d.short, 15, dayOf(d.date) === today ? "semibold" : "regular", { color: d.done || d.rest ? GRAY : base.color, ...LEFT }),
  kernIcon(d.kern), statusIcon(d));
const fromToday = (days, today) => [...days.filter(d => dayOf(d.date) >= today), ...days.filter(d => dayOf(d.date) < today)];
const open = (days, today) => days.filter(d => !d.done && !d.rest && dayOf(d.date) >= today).length;
const empty = data => VStack({ ...FULL, frameAlign: "center" }, Icon("calendar", { font: 28, style: "duotone", color: MUTED, fill: TRACK }), second(data ? "Kein Plan" : "Lädt …", 13));

widget = {
  layout: 2,
  initialState: { data: null },
  refreshMinutes: 30,
  async load(ctx) {
    const r = await fetch(SRC);
    if (!r.ok) throw new Error("HTTP " + r.status + " for widget.json: " + (await r.text()).slice(0, 200));
    const j = await r.json();
    if (!j || !Array.isArray(j.days)) throw new Error("widget.json ohne days");
    j.days = j.days.slice(0, 7); j.ctl_hist = (j.ctl_hist ?? []).slice(-42); j.ctl_fc = (j.ctl_fc ?? []).slice(0, 15);
    ctx.state.data = j;
  },
  timeline(ctx) { return midnights(ctx.now); },
  actions: { async refresh(ctx) { await widget.load(ctx); } },
  leftOut: { small: ["refresh"] },
  render(ctx) {
    const f = ctx.family, data = ctx.state.data, today = dayOf(ctx.now, ctx.timeZone);
    const v = data?.readiness ?? null, days = data?.days ?? [];
    const root = { ...base, align: "leading", spacing: 0 };
    const refresh = round("arrow-clockwise", "Aktualisieren", "refresh", {}, { frameAlign: "topTrailing" });

    if (f === "small") return VStack(root,
      HStack({ spacing: 6, height: 52 }, ring(v, 52), VStack({ align: "leading", spacing: 4 }, second("Erholung", 13), t(v == null ? "–" : rWord(v), 15, "semibold", { privacy: true }))),
      Spacer({ minLength: 6, maxHeight: 6 }),
      days.length ? List({ id: "s", spacing: 0 }, fromToday(days, today).map(d => twoLine(d, today, 36, false))) : empty(data));

    if (f === "medium") return HStack({ ...root, align: "center", spacing: 16 },
      VStack({ align: "center", spacing: 6, width: 84 }, ring(v, 76), second(v == null ? "Readiness" : rWord(v), 13, { privacy: true })),
      ZStack({ align: "topTrailing", ...FULL },
        days.length ? List({ id: "m", spacing: 0 },
          Header({ height: 32, padding: { trailing: 32 } }, t(open(days, today) ? open(days, today) + " offen" : "Fertig", 15, "semibold", { minScale: 0.8, ...LEFT })),
          fromToday(days, today).map(d => twoLine(d, today, 45, true))) : empty(data),
        round("arrow-clockwise", "Aktualisieren", "refresh", {}, { frameAlign: "trailing" })));

    // large, extraLarge, extraWide
    const head = (r = refresh) => HStack({ align: "top", spacing: 14, height: 72 }, ring(v, 72),
      VStack({ align: "leading", spacing: 6, ...LEFT },
        t("Readiness " + (v == null ? "–" : rWord(v)), 15, "semibold", { privacy: true }),
        second("Form " + num(data?.tsb) + " · Fitness " + num(data?.ctl), 13),
        HStack({ spacing: 8 }, weekBar(data, 60), second(num(data?.tss_done) + " / " + num(data?.tss_plan) + " TSS", 13, { monospacedDigit: true }))), r);
    const week = days.length ? List({ id: "w", spacing: 0 }, days.map(d => weekRow(d, today, 33))) : empty(data);
    const hist = data?.ctl_hist ?? [], fc = data?.ctl_fc ?? [];
    const chart = VStack({ align: "leading", spacing: 6, maxWidth: "infinity" },
      second("Fitness · 6 Wochen + Prognose", 13),
      hist.length ? Chart({ type: "line", data: [...hist, ...fc.slice(1)], split: hist.length - 1, color: GREEN, lineWidth: 2.5, fill: { from: 0.25, to: 0 }, xAxis: false, axisColor: MUTED, mark: { at: hist.length - 1, dot: 8 }, height: 150 })
        : second("Noch kein Verlauf", 13, { height: 150 }));
    const corner = (...kids) => VStack(root, kids);
    if (f === "extraWide") return corner(HStack({ align: "top", spacing: 32, ...FULL },
      VStack({ align: "leading", spacing: 16, ...FULL }, head(null), chart),
      ZStack({ align: "topTrailing", ...FULL }, List({ id: "x", spacing: 0 }, Header({ height: 32, padding: { trailing: 32 } }, t("KW " + (data?.kw ?? "–"), 15, "semibold", LEFT)), days.map(d => weekRow(d, today, 33))), round("arrow-clockwise", "Aktualisieren", "refresh", {}, { frameAlign: "trailing" }))));
    if (f === "large") return corner(head(), Spacer({ minLength: 12, maxHeight: 12 }), week);
    return corner(head(), Spacer({ minLength: 16, maxHeight: 16 }), chart, Spacer({ minLength: 16, maxHeight: 16 }), week);
  },
  extraWide: ctx => widget.render(ctx),
  lockScreen: {
    circular: ctx => { const v = ctx.state.data?.readiness ?? null; return Gauge({ value: v ?? 0, min: 0, max: 100, valueLabel: v == null ? "–" : String(v), label: "Ready", style: "circularCapacity", privacy: true }); },
    rectangular: ctx => { const d = ctx.state.data, now = d?.days?.find(x => dayOf(x.date) === dayOf(ctx.now, ctx.timeZone));
      return VStack({ align: "leading", spacing: 0, maxWidth: "infinity", frameAlign: "leading" },
        Text("Readiness " + (d?.readiness ?? "–"), { font: 15, weight: "semibold", lineLimit: 1, privacy: true }),
        Text("Heute: " + (now ? now.short : "–"), { font: 15, lineLimit: 1, minScale: 0.6 }),
        Text("Form " + num(d?.tsb), { font: 15, lineLimit: 1, color: "secondary" })); },
    inline: ctx => { const d = ctx.state.data, now = d?.days?.find(x => dayOf(x.date) === dayOf(ctx.now, ctx.timeZone)); return Text("Heute: " + (now ? now.short : "–"), { lineLimit: 1, minScale: 0.6 }); },
  },
};
