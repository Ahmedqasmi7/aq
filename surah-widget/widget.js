// Short surahs, by number. Their text comes from api.alquran.cloud: Uthmani Arabic and the Sahih International English.
const SURAHS = [[1, "Al-Fatiha"], [93, "Ad-Duha"], [94, "Ash-Sharh"], [95, "At-Tin"], [97, "Al-Qadr"], [99, "Az-Zalzala"], [100, "Al-Adiyat"], [101, "Al-Qaria"],
  [102, "At-Takathur"], [103, "Al-Asr"], [104, "Al-Humaza"], [105, "Al-Fil"], [106, "Quraysh"], [107, "Al-Maun"], [108, "Al-Kawthar"], [109, "Al-Kafirun"],
  [110, "An-Nasr"], [111, "Al-Masad"], [112, "Al-Ikhlas"], [113, "Al-Falaq"], [114, "An-Nas"]];
const DAILY = "A new one each day", CHOICES = [DAILY, ...SURAHS.map(([n, name]) => name + " (" + n + ")")];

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
const count = (n, one, many = one + "s") => n + " " + (+n === 1 ? one : many);

const settingsOf = ctx => ctx.settings ?? Object.fromEntries(Object.entries(widget.settings).map(([key, s]) => [key, s.default]));

const FULL = { maxWidth: "infinity", maxHeight: "infinity" };
const system = ({ ground = { light: "#FFFFFF", dark: "#1F1F1F" }, well = { light: "#F4F4F4", dark: "#2C2C2C" }, ink = { light: "#1A1A1A", dark: "#EFEFEF" }, gray = { light: "#1A1A1AB3", dark: "#EFEFEFB3" }, accent = ink, muted = { light: "#1A1A1A9E", dark: "#EFEFEF8C" } } = {}) => {
  const t = (s, font, weight, o = {}) => Text(String(s), { font, weight, color: ink, lineLimit: 1, ...o }), pill = (label, color, { icon, font = 15, ...o }) => HStack({ spacing: 6, clip: "capsule", ...o }, icon ? Icon(icon, { font: 17, weight: "semibold", color }) : null, t(label, font, "semibold", { color, padding: { trailing: icon ? 4 : 0 } }));
  return { ground, well, ink, gray, accent, muted, t, second: (s, font = 15, o = {}) => t(s, font, "regular", { color: gray, ...o }),
    main: (label, action, args, o) => Button({ action, args, hidden: o?.hidden }, pill(label, ground, { height: 40, padding: { horizontal: 16 }, background: ink, ...o, hidden: undefined })),
    quiet: (label, action, args, o) => Button({ action, args, hidden: o?.hidden }, pill(label, ink, { height: 32, padding: { horizontal: 12 }, border: { color: { color: ink, opacity: 0.2 }, width: 1 }, ...o, hidden: undefined })),
    round: (icon, label, action, args, o) => Button({ action, args, hidden: o?.hidden }, Icon(icon, { label, font: 17, color: gray, width: 32, height: 32, ...o, hidden: undefined })),
    root: { containerBackground: { linear: [ground, ground] }, tint: accent, color: ink, lineGap: 3, padding: 4, ...FULL } }; };

const GOLD = "#C9A55C", INK = "#F2EBDD", LEFT = { maxWidth: "infinity", frameAlign: "leading" };
const { t, second, main, quiet, round, root, muted } = system({ ground: "#0F1A2B", well: "#1A2740", ink: INK, gray: "#F2EBDDB3", muted: "#F2EBDD8C", accent: GOLD });

// Which surah: the setting, else one a day (plus the taps on "Another surah").
const wanted = ctx => { const pick = SURAHS[CHOICES.indexOf(settingsOf(ctx).option) - 1];
  if (pick) return pick[0]; const d = dayOf(ctx.now, ctx.timeZone) || 0; return SURAHS[((d + (ctx.state.skip || 0)) % SURAHS.length + SURAHS.length) % SURAHS.length][0]; };

// The API puts the Basmala in front of verse 1 of each surah but Al-Fatiha (where it is verse 1) and At-Tawba: take it off there.
const MARKS = /[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640\uFEFF]/g;
const strip = (n, s) => { const w = s.replace(/^\uFEFF/, "").trim().split(/\s+/);
  return n !== 1 && n !== 9 && w.length > 4 && w[0].replace(MARKS, "") === "بسم" ? w.slice(4).join(" ") : w.join(" "); };

const surahOf = ctx => { const s = ctx.state; return s.n && s.ar?.length ? s : null; };
const posOf = (ctx, q) => Math.min(Math.max(ctx.state.pos?.[ctx.family] ?? 0, 0), q.ar.length - 1);

// The motif: the round verse-end marker that holds the verse number.
// With `of`, the ring fills to the share of the surah read so far.
const marker = (n, d, on = true, of = 0, font = d >= 40 ? 17 : 13) => ZStack({ width: d, height: d, label: of ? "Verse " + n + " of " + of : "Verse " + n },
  of ? Circle({ stroke: "#F2EBDD26", lineWidth: 4, width: d - 4, height: d - 4 }) : null,
  Circle({ stroke: on ? GOLD : "#F2EBDD40", lineWidth: of ? 4 : 2, lineCap: "round", trim: [0, of ? n / of : 1], rotation: -90, width: d - (of ? 4 : 2), height: d - (of ? 4 : 2), accentable: true }),
  Text(String(n), { font, weight: "semibold", color: on ? GOLD : muted, lineLimit: 1, minScale: 0.7 }));
const place = (q, i, w) => { const n = q.ar.length, d = Math.min(10, (w - (n - 1) * 6) / n);
  return HStack({ spacing: 6, label: "Verse " + (i + 1) + " of " + n }, q.ar.map((_, k) => Circle({ fill: k === i ? GOLD : "#F2EBDD33", width: d, height: d, accentable: k === i }))); };
const arabic = (s, font, lines) => Text(s, { font, color: INK, textAlign: "trailing", maxWidth: "infinity", frameAlign: "trailing", lineLimit: lines, minScale: 0.5, accentable: true });
const english = (s, font, lines, scale = 0.85) => Text(s, { font, color: "#F2EBDDB3", lineLimit: lines, minScale: scale, ...LEFT });
const verseLink = (q, i, ...kids) => Link("https://quran.com/" + q.n + "/" + (i + 1), VStack({ align: "leading", spacing: 8, maxWidth: "infinity" }, kids));
const nav = q => [round("caret-right", "Next verse", "next", null, { frameAlign: "topTrailing" })];
const waiting = ctx => VStack({ ...root, align: "center", spacing: 12 }, marker(1, 44), t("Daily surah", 17, "semibold"), second(ctx.loadError ? "Not loaded yet" : "Loading verses", 15));

widget = {
  layout: 2,
  settings: { option: { title: "Surah", type: "list", choices: CHOICES, default: DAILY, reload: true } },
  perSettings: ["n", "name", "arName", "meaning", "kind", "ar", "en", "pos", "at"],
  initialState: { n: null, name: "", arName: "", meaning: "", kind: "", ar: [], en: [], pos: {}, skip: 0, at: 0 },
  refreshMinutes: 360,
  async load(ctx) {
    const s = ctx.state, n = wanted(ctx);
    if (s.n === n && s.ar.length) return;
    const r = await fetch("https://api.alquran.cloud/v1/surah/" + n + "/editions/quran-uthmani,en.sahih");
    if (!r.ok) throw new Error("HTTP " + r.status + " for the surah: " + (await r.text()).slice(0, 200));
    const d = (await r.json())?.data;
    if (!Array.isArray(d) || d.length < 2) throw new Error("no editions in the reply");
    const ar = d.find(e => e?.edition?.identifier === "quran-uthmani") ?? d[0], en = d.find(e => e?.edition?.identifier === "en.sahih") ?? d[1];
    if (!Array.isArray(ar?.ayahs) || !Array.isArray(en?.ayahs) || !ar.ayahs.length || ar.ayahs.length !== en.ayahs.length) throw new Error("verses missing");
    s.n = n; s.name = String(ar.englishName ?? SURAHS.find(x => x[0] === n)[1]); s.arName = String(ar.name ?? ""); s.meaning = String(en.englishNameTranslation ?? ar.englishNameTranslation ?? "");
    s.kind = String(ar.revelationType ?? ""); s.ar = ar.ayahs.map((a, i) => i === 0 ? strip(n, String(a.text ?? "")) : String(a.text ?? ""));
    s.en = en.ayahs.map(a => String(a.text ?? "")); s.pos = {}; s.at = ctx.now;
  },
  actions: {
    next(ctx) { const q = surahOf(ctx); if (!q) return; ctx.state.pos = { ...ctx.state.pos, [ctx.family]: (posOf(ctx, q) + 1) % q.ar.length }; },
    prev(ctx) { const q = surahOf(ctx); if (!q) return; ctx.state.pos = { ...ctx.state.pos, [ctx.family]: (posOf(ctx, q) - 1 + q.ar.length) % q.ar.length }; },
    async another(ctx) { ctx.state.skip = (ctx.state.skip + 1) % SURAHS.length; await widget.load(ctx); },
  },
  leftOut: { small: ["prev", "another"], medium: ["prev", "another"] },

  render(ctx) {
    const q = surahOf(ctx), f = ctx.family;
    if (!q) return waiting(ctx);
    const i = posOf(ctx, q), of = "Verse " + (i + 1) + " of " + q.ar.length, col = { ...root, align: "leading", spacing: 0 };
    if (f === "small") return VStack(col,
      HStack({ spacing: 8, height: 32, maxWidth: "infinity" }, VStack({ align: "leading", spacing: 4, ...LEFT }, t(q.name, 13, "semibold"), second(of, 13)), round("caret-right", "Next verse", "next", null, { frameAlign: "topTrailing" })),
      Spacer({ minLength: 6 }), arabic(q.ar[i], 17, 2), Spacer({ minLength: 4 }), english(q.en[i], 15, 3, 0.6));
    const head = (font, extra) => HStack({ spacing: 12, maxWidth: "infinity" }, marker(i + 1, 44, true, q.ar.length),
      VStack({ align: "leading", spacing: 6, ...LEFT }, t(q.name, font, "semibold", { minScale: 0.8 }), second((q.meaning ? q.meaning + " · " : "") + of, 15, { minScale: 0.8 })), extra);
    if (f === "medium") return VStack(col,
      HStack({ spacing: 8, height: 32, maxWidth: "infinity" }, t(q.name, 15, "semibold", { fixedSize: true }), HStack({ ...LEFT }, place(q, i, 96)), HStack({ spacing: 4, align: "top" }, nav(q))),
      Spacer({ minLength: 6 }),
      HStack({ spacing: 12, align: "center", maxWidth: "infinity" }, marker(i + 1, 64, true, q.ar.length, 28), verseLink(q, i, arabic(q.ar[i], 20, 2), english(q.en[i], 15, 2, 0.7))));
    const big = f === "extraLarge", wide = f === "extraWide";
    const facts = VStack({ align: "leading", spacing: 8 }, t("About this surah", 15, "semibold"),
      HStack({ spacing: 12, maxWidth: "infinity" }, [["Surah", String(q.n)], ["Revealed in", q.kind === "Medinan" ? "Madinah" : q.kind === "Meccan" ? "Makkah" : "–"], ["Verses", String(q.ar.length)]]
        .map(([a, b]) => VStack({ align: "leading", spacing: 4, ...LEFT }, second(a, 13), t(b, 15, "semibold")))));
    const controls = HStack({ spacing: 8, maxWidth: "infinity" }, place(q, i, 120), Spacer({ minLength: 8 }), round("caret-left", "Previous verse", "prev"), main("Next verse", "next"));
    const verse = big ? verseLink(q, i, VStack({ height: 72, maxWidth: "infinity" }, arabic(q.ar[i], 28, 2)), VStack({ height: 68, maxWidth: "infinity", align: "leading" }, english(q.en[i], 17, 3, 0.7)))
      : verseLink(q, i, arabic(q.ar[i], 28, 3), english(q.en[i], 17, 4));
    const top = HStack({ align: "top", spacing: 8, maxWidth: "infinity" }, head(17), round("shuffle", "Another surah", "another", null, { frameAlign: "topTrailing" }));
    const topXL = HStack({ align: "top", spacing: 4, maxWidth: "infinity" }, head(17), round("caret-left", "Previous verse", "prev"), round("caret-right", "Next verse", "next"), round("shuffle", "Another surah", "another", null, { frameAlign: "topTrailing" }));
    if (wide) return HStack({ ...root, align: "top", spacing: 32 },
      VStack({ align: "leading", spacing: 0, ...FULL }, top, Spacer({ minLength: 16 }), verse, Spacer({ minLength: 16 }), controls),
      VStack({ align: "leading", spacing: 16, ...FULL }, facts, Spacer({ minLength: 0 }), english(q.en.map((e, k) => (k + 1) + ". " + e).join("  "), 15, 8)));
    if (big) return VStack(col, topXL, Spacer({ minLength: 16, maxHeight: 16 }), verse, Spacer({ minLength: 12, maxHeight: 12 }),
      List({ id: "verses", spacing: 0 }, Header({ height: 32 }, t("The whole surah · " + count(q.ar.length, "verse"), 15, "semibold", { maxWidth: "infinity", frameAlign: "leading", minScale: 0.8 })),
        q.ar.map((a, k) => Link("https://quran.com/" + q.n + "/" + (k + 1), HStack({ height: 56, spacing: 12, maxWidth: "infinity" }, marker(k + 1, 36, k === i, 0, 15),
          VStack({ align: "leading", spacing: 8, maxWidth: "infinity" }, arabic(a, 15, 1), english(q.en[k], 15, 1, 0.7)))))));
    return VStack(col, top, Spacer({ minLength: 16 }), verse, Spacer({ minLength: 16 }), controls);
  },
  extraWide: ctx => widget.render(ctx),

  lockScreen: {
    circular: ctx => { const q = surahOf(ctx); if (!q) return VStack({ spacing: 0 }, Text("Surah", { font: 13, color: "secondary" }), Text("–", { font: 15, weight: "semibold" }));
      const i = posOf(ctx, q); return Gauge({ value: i + 1, min: 0, max: q.ar.length, valueLabel: String(i + 1), label: "Verse", style: "circularCapacity" }); },
    rectangular: ctx => { const q = surahOf(ctx); const i = q ? posOf(ctx, q) : 0;
      return VStack({ align: "leading", spacing: 0, maxWidth: "infinity", frameAlign: "leading" },
        Text(q ? q.name + " · verse " + (i + 1) : "Surah of the day", { font: 15, weight: "semibold", lineLimit: 1, minScale: 0.6 }),
        Text(q ? q.en[i] : "Loading the verses", { font: 15, lineLimit: 2, minScale: 0.6 })); },
    inline: ctx => { const q = surahOf(ctx); return Text(q ? q.name + " · verse " + (posOf(ctx, q) + 1) : "Surah of the day", { lineLimit: 1, minScale: 0.6 }); },
  },
};
