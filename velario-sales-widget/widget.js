{ const call = connector.call, json = t => { try { const x = typeof t === "string" ? JSON.parse(t) : t; return typeof x === "object" ? x : null; } catch {} }, inner = d => (d && Object.keys(d).join() === "result" ? json(d.result) : null); connector.call = async (tool, input) => { const r = await call(tool, input), d = inner(r.data) ?? json(r.text) ?? (r.text[0] === "{" ? json("[" + r.text.replace(/\}\s*\n\{/g, "},{") + "]") : null) ?? r.data; return { text: r.text, data: d?.result === null && Object.keys(d).length === 1 ? null : inner(d) ?? d }; }; }

const TZ = "America/Chicago";   // the store's own clock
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
const partsOf = day => { const d = new Date(day * DAY); return { year: d.getUTCFullYear(), month: d.getUTCMonth() + 1, n: d.getUTCDate(), weekday: d.getUTCDay() }; };
const sayDay = (day, locale, options = { weekday: "short", month: "short", day: "numeric" }) => formatOf(locale, { ...options, timeZone: "UTC" }).format(new Date(day * DAY));
const count = (n, one, many = one + "s") => n + " " + (+n === 1 ? one : many);
const midnights = (now, n = 3) => Array.from({ length: n }, (_, i) => { const d = new Date(now); return { at: new Date(d.getFullYear(), d.getMonth(), d.getDate() + i + 1).getTime() + 1000, state: {} }; });

const read = async (ctx, tool, input) => { const s = ctx.state; if (s.byTap && !ctx.isTap) return null; if (s.tapUntil > ctx.now) input = s.tapInput; try { const r = await connector.call(tool, input); if (s.tapInput && !s.tapUntil) s.byTap = s.tapInput = null; s.tapUntil = 0; return s.byTap && !r.text && !r.data ? null : r; } catch (e) { if (e.confirm) { s.tapUntil = ctx.now + 20000; s.tapInput = input; } else if (!e.message.endsWith("only in an action, after a tap")) throw e; s.byTap = true; return null; } };

const FULL = { maxWidth: "infinity", maxHeight: "infinity" };
const system = ({ ground = { light: "#FFFFFF", dark: "#1F1F1F" }, well = { light: "#F4F4F4", dark: "#2C2C2C" }, ink = { light: "#1A1A1A", dark: "#EFEFEF" }, gray = { light: "#1A1A1AB3", dark: "#EFEFEFB3" }, accent = ink, muted = { light: "#1A1A1A9E", dark: "#EFEFEF8C" } } = {}) => {
  const t = (s, font, weight, o = {}) => Text(String(s), { font, weight, color: ink, lineLimit: 1, ...o }), pill = (label, color, { icon, font = 15, ...o }) => HStack({ spacing: 6, clip: "capsule", ...o }, icon ? Icon(icon, { font: 17, weight: "semibold", color }) : null, t(label, font, "semibold", { color, padding: { trailing: icon ? 4 : 0 } }));
  return { ground, well, ink, gray, accent, muted, t, second: (s, font = 15, o = {}) => t(s, font, "regular", { color: gray, ...o }),
    main: (label, action, args, o = {}) => Button({ action, args }, pill(label, ground, { height: 40, padding: { horizontal: 16 }, background: ink, ...o })),
    quiet: (label, action, args, o = {}) => Button({ action, args }, pill(label, ink, { height: 32, padding: { horizontal: 12 }, border: { color: { color: ink, opacity: 0.2 }, width: 1 }, ...o })),
    round: (icon, label, action, args, o = {}) => Button({ action, args }, Icon(icon, { label, font: 17, color: gray, width: 32, height: 32, ...o })),
    root: { containerBackground: { linear: [ground, ground] }, tint: accent, color: ink, lineGap: 3, padding: 4, ...FULL } }; };

const GOLD = "#C9A55C", INK = "#F2EBDD", LEFT = { maxWidth: "infinity", frameAlign: "leading" };
const { t, second, main, quiet, round, root, muted } = system({ ground: "#0E0D0B", well: "#1C1A16", ink: INK, gray: "#F2EBDDB3", muted: "#F2EBDD8C", accent: GOLD });

const money = v => v >= 10000 ? "$" + (v / 1000).toFixed(1) + "K" : "$" + Math.round(v).toLocaleString("en-US");
const aovText = v => v == null ? "–" : v < 100 ? "$" + v.toFixed(2) : "$" + Math.round(v);
const Q = from => "{ shop { myshopifyDomain } orders(first: 100, sortKey: CREATED_AT, reverse: true, query: \"created_at:>=" + from + "\") { nodes { legacyResourceId name createdAt cancelledAt test totalPriceSet { shopMoney { amount } } } pageInfo { hasNextPage } } }";

// All figures from the stored orders, by the store's calendar day.
const stats = ctx => {
  const s = ctx.state, today = dayOf(ctx.now, TZ);
  const os = (s.orders || []).filter(o => o[0] <= ctx.now).map(o => ({ t: o[0], amt: o[1], name: o[2], id: o[3], day: dayOf(o[0], TZ) }));
  const first = s.more ? dayOf(s.oldest, TZ) + 1 : s.from ?? today + 1;
  const days = Array.from({ length: 7 }, (_, i) => today - 6 + i).map(day => { const l = os.filter(o => o.day === day); return { day, sum: l.reduce((a, o) => a + o.amt, 0), n: l.length, full: day >= first }; });
  const td = days[6], yd = days[5], yBy = os.filter(o => o.day === today - 1 && o.t <= Math.min(ctx.now, s.at || ctx.now) - DAY).reduce((a, o) => a + o.amt, 0);
  const pct = yd.full && yBy > 0 && td.full ? Math.round((td.sum / yBy - 1) * 100) : null;
  const week = days.filter(d => d.full), wSum = week.reduce((a, d) => a + d.sum, 0), wN = week.reduce((a, d) => a + d.n, 0);
  const todays = os.filter(o => o.day === today);
  return { loaded: !!s.at, plus: !td.full && s.at ? "+" : "", sum: td.sum, n: td.n, aov: td.n ? td.sum / td.n : null, pct, days,
    wSum, wN, wDays: week.length, list: (todays.length ? todays : os).slice(0, 40), isToday: todays.length > 0, shop: s.shop, today };
};

const change = (st, font = 13) => st.pct == null
  ? second(st.loaded ? "– vs yesterday" : "Not loaded yet", font, { color: muted })
  : HStack({ spacing: 4 }, second((st.pct > 0 ? "+" : "") + st.pct + "% vs yesterday", font, { privacy: true }),
      Icon(st.pct > 0 ? "trend-up" : st.pct < 0 ? "trend-down" : "minus", { font: 17, color: st.pct >= 0 ? GOLD : "#F2EBDDB3", label: st.pct > 0 ? "Up" : st.pct < 0 ? "Down" : "Same", privacy: true }));

const heroBlock = (label, st, big) => { const font = big && money(st.sum).length + st.plus.length <= 5 ? 48 : 34; return VStack({ align: "leading", spacing: 2 },
  second(label, 15),
  st.loaded ? t(money(st.sum) + st.plus, font, "bold", { contentTransition: "numericText", accentable: true, privacy: true, minScale: 0.8 })
    : t("–", font, "bold", { color: muted })); };

const ordersLine = (st, font = 13) => HStack({ spacing: 4 }, second(count(st.n, "order") + st.plus + " ·", font, { fixedSize: true }), second("AOV " + aovText(st.aov), font, { privacy: true }));

// 7 days of sales: today in gold, a day with no sale is a dot on the base line.
const bars = (ctx, st, w, h, labels = true) => { const bw = labels ? 10 : 8, cw = labels ? 16 : 8, max = Math.max(1, ...st.days.map(d => d.sum)), gap = (w - 7 * cw) / 6;
  return HStack({ spacing: gap, align: "bottom", label: "Sales of the last 7 days", privacy: true }, st.days.map((d, i) => VStack({ spacing: 4, width: cw },
    ZStack({ align: "bottom", width: bw, height: h }, Capsule({ fill: i === 6 ? GOLD : d.full ? "#F2EBDD4D" : "#F2EBDD1F", width: bw, height: d.full ? Math.max(bw, (d.sum / max) * h) : bw, accentable: i === 6 })),
    labels ? Text(sayDay(d.day, ctx.locale, { weekday: "narrow" }), { font: 13, color: muted, width: cw, textAlign: "center", lineLimit: 1 }) : null))); };

const again = (ctx, side) => { const s = ctx.state;
  if (s.tapUntil > ctx.now) return quiet("Tap again", "refresh", null, { width: 112 });
  if (s.byTap && !s.at) return quiet("Load", "refresh", null, { width: 112 });
  return round("arrow-clockwise", "Refresh", "refresh", null, { frameAlign: side }); };

const stale = (ctx, fs = 13) => ctx.state.at && ctx.now - ctx.state.at > 360 * 60000 ? Text({ date: ctx.state.at, style: "relative", font: fs, color: muted, lineLimit: 1 }) : null;

const timeOf = (ctx, o, st) => formatOf(ctx.locale, { timeZone: TZ, hour: "numeric", minute: "2-digit", ...(o.day === st.today ? {} : { weekday: "short" }) }).format(new Date(o.t));
const row = (ctx, st, h) => o => { const top = o.amt === Math.max(...st.list.map(x => x.amt)); const r = HStack({ spacing: 8, height: h, maxWidth: "infinity" },
    t(o.name, 15, "semibold", { fixedSize: true }), second(timeOf(ctx, o, st), 15, { ...LEFT }),
    t(money(o.amt), 15, "semibold", { color: top ? GOLD : INK, monospacedDigit: true, privacy: true, fixedSize: true }));
  return st.shop && /^\d+$/.test(String(o.id)) ? Link("https://admin.shopify.com/store/" + st.shop + "/orders/" + o.id, r) : r; };

const stat = (label, value, priv) => VStack({ align: "leading", spacing: 4, ...LEFT }, second(label, 13), t(value, 15, "semibold", { privacy: priv, monospacedDigit: true, minScale: 0.8 }));

widget = {
  layout: 2,
  initialState: { at: 0, from: null, more: false, oldest: 0, shop: "", orders: [], byTap: null, tapUntil: 0, tapInput: null },
  refreshMinutes: 180,
  async load(ctx) {
    const p = partsOf(dayOf(ctx.now, TZ) - 6), from = p.year + "-" + String(p.month).padStart(2, "0") + "-" + String(p.n).padStart(2, "0");
    const r = await read(ctx, "graphql_query", { query: Q(from) });
    if (!r) return;
    if (r.data == null && r.text) throw new Error("Shopify sent text: " + r.text.slice(0, 120));
    const d = r.data?.data ?? r.data, nodes = d?.orders?.nodes;
    if (!Array.isArray(nodes)) throw new Error("Shopify sent no orders list");
    const s = ctx.state, keep = nodes.filter(o => o && !o.test && !o.cancelledAt && o.createdAt);
    s.orders = keep.map(o => [Date.parse(o.createdAt), +(o.totalPriceSet?.shopMoney?.amount ?? 0) || 0, String(o.name ?? ""), String(o.legacyResourceId ?? "")]).filter(o => o[0] > 0);
    s.more = !!d.orders.pageInfo?.hasNextPage;
    s.oldest = s.orders.length ? Math.min(...s.orders.map(o => o[0])) : ctx.now;
    s.from = dayOf(from, TZ);
    const dom = d.shop?.myshopifyDomain;
    s.shop = typeof dom === "string" && /^[a-z0-9-]+\.myshopify\.com$/.test(dom) ? dom.split(".")[0] : "";
    s.at = ctx.now;
  },
  actions: { async refresh(ctx) { ctx.isTap = true; return widget.load(ctx); } },
  leftOut: { small: ["refresh"] },
  timeline(ctx) { const h0 = Math.floor(ctx.now / 3600000) * 3600000, out = Array.from({ length: 7 }, (_, i) => ({ at: h0 + (i + 1) * 3600000 + 1000, state: {} })).concat(midnights(ctx.now)).sort((a, b) => a.at - b.at).filter((e, i, a) => !i || e.at - a[i - 1].at > 60000); if (ctx.state.tapUntil > ctx.now) out.unshift({ at: ctx.state.tapUntil, state: {} }); return out; },

  render(ctx) {
    const f = ctx.family, st = stats(ctx), W = ctx.width, col = { ...root, align: "leading", spacing: 0 };
    if (f === "small") {
      const s = ctx.state, byTap = s.byTap || s.tapUntil > ctx.now;
      return VStack(col, heroBlock("Velario today", st), Spacer({ minLength: 0 }),
        byTap ? again(ctx, "leading") : VStack({ align: "leading", spacing: 8 }, stale(ctx) ?? second(count(st.n, "order") + st.plus + (st.pct == null ? "" : " · " + (st.pct > 0 ? "+" : "") + st.pct + "%"), 13, { privacy: st.pct != null }), bars(ctx, st, ctx.width - 40, 22, false)));
    }
    const top = (hb, w, fs = 13) => HStack({ align: "top", spacing: 12, maxWidth: "infinity", height: 122 },
      VStack({ align: "leading", spacing: 0, ...LEFT, maxHeight: "infinity" }, hb, Spacer({ minLength: 0 }), VStack({ align: "leading", spacing: fs > 13 ? 6 : 4 }, ordersLine(st, fs), stale(ctx, fs) ?? change(st, fs))),
      VStack({ align: "trailing", spacing: 0, width: w, maxHeight: "infinity" }, again(ctx, "topTrailing"), Spacer({ minLength: 0 }), bars(ctx, st, w, 64)));
    if (f === "medium") return VStack(col, top(heroBlock("Velario sales today", st, false), 132));
    const xl = f === "extraLarge";
    const week = xl ? VStack({ align: "leading", spacing: 8, height: 64, margin: { top: 16 } }, t("Last " + count(st.wDays, "day"), 15, "semibold"),
      HStack({ spacing: 12, maxWidth: "infinity" }, stat("Sales", st.loaded ? money(st.wSum) : "–", true), stat("Orders", st.loaded ? String(st.wN) : "–"), stat("AOV", st.wN ? aovText(st.wSum / st.wN) : "–", true))) : null;
    const used = 122 + 16 + (xl ? 80 : 0), avail = ctx.height - 40 - used - 32, n = Math.max(1, Math.floor(avail / 36)), rh = avail / n;
    const head = st.isToday ? count(st.n, "order") + st.plus + " today" : "Latest orders";
    const body = st.list.length ? List({ id: "orders", spacing: 0 }, Header({ height: 32 }, t(head, 17, "semibold", { ...LEFT, minScale: 0.8 })), st.list.map(row(ctx, st, rh)))
      : VStack({ ...FULL, align: "center", spacing: 8 }, Icon("receipt", { font: 28, style: "duotone", color: GOLD, fill: "#D4AF6A40" }), second(st.loaded ? "No orders this week" : "Orders show here", 15));
    return VStack(col, top(heroBlock("Velario sales today", st, true), 112, 15), week, VStack({ ...FULL, margin: { top: 16 } }, body));
  },

  lockScreen: {
    circular: ctx => { const st = stats(ctx); return VStack({ spacing: 0 }, Text("Sales", { font: 13, color: "secondary" }), Text(st.loaded ? money(st.sum) : "–", { font: 15, weight: "semibold", lineLimit: 1, minScale: 0.6, privacy: true })); },
    rectangular: ctx => { const st = stats(ctx); return VStack({ align: "leading", spacing: 0, maxWidth: "infinity", frameAlign: "leading" },
      Text("Velario today", { font: 15, weight: "semibold", lineLimit: 1 }),
      Text(st.loaded ? money(st.sum) + st.plus + " sales" : "Waiting for Shopify", { font: 15, lineLimit: 1, minScale: 0.6, privacy: true }),
      Text(count(st.n, "order") + " · AOV " + aovText(st.aov), { font: 15, lineLimit: 1, minScale: 0.6, color: "secondary", privacy: true })); },
    inline: ctx => { const st = stats(ctx); return Text("Velario " + (st.loaded ? money(st.sum) : "–") + " · " + count(st.n, "order"), { lineLimit: 1, privacy: true }); },
  },
};
