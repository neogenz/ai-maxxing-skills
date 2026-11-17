# Thumbfast Style

Bold creator SaaS on a white canvas. Warm stone neutrals, one deep "record" red used only for the action and the danger, black-weight Inter headlines with tight tracking, big friendly radii, hairlines before shadows, and alternating near-black bands on the marketing side. Feels like a YouTube studio tool: punchy, confident, built for creators.

**Reference vibe:** Thumbfast (thumbfa.st) - AI YouTube thumbnail generator: landing, pricing, variation picker, app shell with inset sidebar.

---

## Core vibe

- **White canvas, warm grays.** Page and cards are pure white `#ffffff`. Neutrals are warm stone (`#f3f1f1` muted fill, `#e8e4e3` hairline, `#7c6d67` muted ink), never cool slate or blue-gray.
- **One red, two jobs.** Record red `#c10007` marks the primary action (and the active choice), and the destructive red `#e7000b` marks danger. Nothing else is red in the product chrome: no red headings, no red cards, no red sidebars. Scarcity makes every red press-worthy.
- **Black-weight headlines.** Hero and page titles are Inter 800-900 with `tracking-tighter` (-0.05em). One word of the headline can be red with a thick, faded red underline. Body stays Inter 400 in muted warm gray.
- **Big friendly radius.** Base radius is 14px: buttons 14px, cards 18px, big CTA 16px, badges are full pills. Never sharp.
- **Hairline before shadow.** Cards are outlined with a 1px `rgba(12,10,9,.1)` ring and at most a `shadow-xs`. The only real shadow is the red-tinted glow under the primary CTA.
- **Inset app shell.** The sidebar sits on a warm off-white `#fbfaf9`; the content is a white rounded panel inset 8px from the window with its own hairline border.
- **Dark bands for rhythm (marketing).** The landing alternates white sections with near-black `#09090b` bands where highlight words turn `#fb2c36` (red-500). Use one dark block per screen in product, at most.
- **Data in mono.** IDs, counts and keyboard hints use JetBrains Mono; everything else is Inter.

---

## Color

Portable palette (light). Values are the real tokens converted from OKLCH. Map to project tokens when available.

| Role | Hex | CSS var (suggested) | Usage |
|------|-----|---------------------|-------|
| Canvas | `#ffffff` | `--tf-bg` | Page, content panel, cards |
| Sidebar / bench | `#fbfaf9` | `--tf-sidebar` | App sidebar and the area around the inset panel |
| Muted fill | `#f3f1f1` | `--tf-muted` | Hover, active nav, tab track, kbd, secondary pill |
| Ink | `#0c0a09` | `--tf-fg` | Headings, values, primary text |
| Secondary ink | `#44403c` | `--tf-fg-2` | Nav items, table body |
| Muted ink | `#7c6d67` | `--tf-muted-fg` | Leads, labels, captions, table headers |
| Subtle ink | `#a8a29e` | `--tf-subtle` | Placeholders, axis labels |
| Hairline | `#e8e4e3` | `--tf-border` | Inputs, dividers, outline buttons |
| Card ring | `rgba(12,10,9,.10)` | `--tf-ring-card` | Card outline (`ring-1 ring-foreground/10`) |
| Focus ring | `#aba09c` @ 50% | `--tf-ring` | 3px focus ring, never blue |
| Record red | `#c10007` | `--tf-primary` | Primary button, active choice, links, eyebrows |
| On red | `#fef2f2` | `--tf-primary-fg` | Text on the red button |
| Red wash | `rgba(193,0,7,.10)` | `--tf-primary-soft` | Icon tiles, plan badge, nav count |
| Destructive | `#e7000b` | `--tf-destructive` | Delete, failed, error text |
| Success | `#2fa26a` on `#e5fbeb` | `--tf-success` | Paid, done, positive delta |
| Warning | `#f76808` on `#feeadc` | `--tf-warning` | Pending, quota alerts |
| Info | `#2563eb` | `--tf-info` | Rare: info toasts only. No blue anywhere else |
| Dark band | `#09090b` | `--tf-band` | Marketing bands, one highlighted dark card |
| Dark band line | `#27272a` | `--tf-band-border` | Borders and tracks inside the band |
| Band highlight | `#fb2c36` | `--tf-band-red` | Highlight words and progress inside dark bands |

### Chart ramp (all red, one family)

`#ffa2a2` → `#fb2c36` → `#e7000b` → `#c10007` → `#9f0712`. For "previous period" use stone `#d6d3d1` dashed. Never introduce a second hue for a series.

### Dark variant (app dark mode)

| Role | Hex |
|------|-----|
| Canvas | `#0c0a09` |
| Card | `#1d1816` |
| Muted fill | `#2b2422` |
| Ink | `#fbfaf9` |
| Muted ink | `#aba09c` |
| Border | `rgba(255,255,255,.10)` |
| Primary | `#9f0712` (deeper, so it does not glow) |
| Destructive | `#ff6467` |

### Tailwind mapping (when no project tokens)

```css
:root {
  --radius: 0.875rem;            /* 14px */
  --background: #ffffff;
  --foreground: #0c0a09;
  --muted: #f3f1f1;
  --muted-foreground: #7c6d67;
  --border: #e8e4e3;
  --input: #e8e4e3;
  --ring: #aba09c;
  --primary: #c10007;            /* oklch(0.505 0.213 27.518) */
  --primary-foreground: #fef2f2;
  --destructive: #e7000b;
  --sidebar: #fbfaf9;
  --success: #2fa26a;
  --warning: #f76808;
}
```

| Tailwind | Value |
|----------|-------|
| `bg-background` / `bg-white` | Canvas, cards |
| `bg-sidebar` (`#fbfaf9`) | Sidebar bench |
| `bg-muted` | Hover, active nav, tab track |
| `text-muted-foreground` | Leads, labels |
| `border-border` | Hairlines |
| `ring-1 ring-foreground/10` | Card outline |
| `bg-primary hover:bg-primary/80` | Primary action |
| `bg-primary/10 text-primary` | Icon tile, soft badge |
| `bg-zinc-950 text-white` + `text-red-500` | Dark band |

**Rule:** Two jobs only. If something red is neither "do it" nor "danger", make it ink or muted.

---

## Typography

### Font stacks

```css
--font-sans: "Inter Variable", Inter, ui-sans-serif, system-ui, -apple-system, sans-serif;
--font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
```

One family for everything. Google Fonts: `Inter:wght@400;500;600;700;800;900` + `JetBrains+Mono:wght@400;500`.

### Scale

| Role | Size / line-height | Weight | Tracking |
|------|--------------------|--------|----------|
| Hero (landing) | 48-60px / 1.05 | 900 | -0.05em (`tracking-tighter`) |
| Section title | 36-48px / 1.1 | 800-900 | -0.04em |
| Page title (app) | 28-34px / 1.05 | 800-900 | -0.05em |
| Card title | 15-16px / 1.3 | 600 | -0.015em |
| Big stat | 30-40px / 1.1 | 700-800 | -0.04em |
| Body / lead | 15-18px / 1.6 | 400 | 0 |
| UI label, button | 14px / 1.4 | 500-600 | 0 |
| Eyebrow | 12-13px | 700 | 0.05em, uppercase, red |
| Dark-band kicker | 11px | 700 | 0.12em, uppercase, zinc-500 |
| Data / IDs | 13px mono | 500 | 0 |

### Weight & tracking

- The weight jump is the signature: 900 headlines next to 400 muted body. Do not use 600 for hero titles.
- Highlight one hero word in red with `underline decoration-primary/30 decoration-4 underline-offset-4` (8px decoration on desktop).
- Sentence case for buttons, nav, table headers. Uppercase only for the red eyebrow and dark-band kickers.
- `tabular-nums` on stats, amounts and tables.

---

## Layout tokens

| Token | Value |
|-------|-------|
| Spacing base | 4px |
| Card padding | 16px (app) / 24-32px (marketing) |
| Card gap | 16px |
| Page padding (app) | 24-32px |
| Landing container | `max-w-7xl`, 24px gutter |
| Section rhythm (landing) | 96-128px vertical |
| Header height | 80px landing, 64px app |
| Sidebar width | 240-256px |
| Control height | 32px default, 36px large |

### App shell (inset sidebar)

```text
┌──────────────┬──────────────────────────────────────┐
│ #fbfaf9      │ ┌──────────────────────────────────┐ │  8px inset
│ logo  Pro    │ │ white panel, 1px #e8e4e3, r 18px │ │
│ nav (muted   │ │ breadcrumb pill · search · bell  │ │
│ active fill) │ │ page title 900                   │ │
│              │ │ cards ...                        │ │
│ user card    │ └──────────────────────────────────┘ │
└──────────────┴──────────────────────────────────────┘
```

- Sidebar has no right border: the white panel's own edge separates it.
- Active nav = `bg-muted` + ink text, icon may turn red. Never a red bar or red fill.
- Breadcrumb or org switcher = small pill `h-8 rounded-lg border shadow-xs`.
- Under 860px drop the inset: the panel goes full-bleed, no radius, no border.

### Landing shell

Sticky header `h-20 bg-background/80 backdrop-blur-md border-b`, logo left, text links center, small outline "Sign in" + red "Get started" right. Then: hero → thumbnail marquee → stats band (`bg-muted/50`) → dark band → white features → dark pricing band → FAQ → footer.

---

## Borders, radius & elevation

| Element | Radius | Edge |
|---------|--------|------|
| Button | 14px (`rounded-lg`) | 1px border on outline |
| Big CTA | 16px (`rounded-2xl`) | red glow shadow |
| Card | 18px (`rounded-xl`) | `ring-1 ring-foreground/10` |
| Input | 14px | 1px `#e8e4e3` |
| Icon tile | 10-12px | none, red wash fill |
| Badge / status / step pill | full | none |
| Thumbnail tile | 10px | 1px border + `shadow-md` |

```css
--tf-shadow-xs: 0 1px 3px 0 hsl(0 0% 0% / .05);
--tf-shadow-sm: 0 1px 3px 0 hsl(0 0% 0% / .10), 0 1px 2px -1px hsl(0 0% 0% / .10);
--tf-shadow-cta: 0 10px 15px -3px rgb(193 0 7 / .25);   /* shadow-lg shadow-primary/25 */
```

Shadows stay tiny. The red CTA glow is the only colored shadow.

---

## Component patterns

### Primary button
`h-9 px-4 rounded-[14px] bg-[#c10007] text-[#fef2f2] font-semibold text-sm hover:bg-[#c10007]/80 shadow-sm`. Focus: `ring-3 ring-[#aba09c]/50`.

### Big CTA (landing)
`rounded-2xl px-10 py-5 text-lg font-semibold bg-primary text-primary-foreground shadow-lg shadow-primary/25 hover:-translate-y-0.5 transition`. Secondary next to it: `border-2 border-border bg-background hover:border-primary/50`.

### Outline / ghost / invert
- Outline: `border border-[#e8e4e3] bg-white hover:bg-[#f3f1f1]`.
- Ghost: no border, `hover:bg-muted`.
- Invert: `bg-[#0c0a09] text-white` for "neutral strong" actions instead of a second red.
- Destructive: `bg-[#e7000b]/10 text-[#e7000b]` (soft, not solid).

### Variation selector (signature)
Small separate tiles `min-w-9 h-8 rounded-lg border border-border bg-white text-sm` in a row with 6px gap. The active tile is solid red with white text. Use it for counts, ranges (`7d 30d 90d`) or "number of variations 1 2 3 4".

### Segmented tabs
Track `bg-muted rounded-xl p-1`, items `rounded-[9px] px-3 h-7`, active item `bg-white shadow-sm text-foreground`. Muted, never red.

### Card
`bg-white rounded-[18px] ring-1 ring-black/10 p-4`. Title 600, muted subline. Feature card hover: faint `from-primary/5` gradient wash + icon tile scales 1.1.

### Icon tile
`size-10 rounded-lg bg-primary/10 text-primary grid place-items-center` with a 20px Lucide icon (2px stroke). In stats: `size-12 rounded-full`.

### Step / highlight pill
`bg-primary text-white rounded-full px-4 py-2 text-sm font-bold` ("Step 01", "Most popular", progress %). One per group.

### Badge / status
Pill `h-5 px-2 text-xs font-medium rounded-full`. Paid `#2fa26a` on `#e5fbeb`, pending `#d65a06` on `#feeadc`, failed `#e7000b` on `#fef2f2`, neutral `#7c6d67` on `#f3f1f1`. Mention pills: violet / green / amber at 15% fill, 25% border.

### Input
`h-9 rounded-[14px] border border-[#e8e4e3] bg-white px-3 text-sm placeholder:text-[#a8a29e]`, focus `border-[#aba09c] ring-3 ring-[#aba09c]/50`. Kbd hint: `bg-muted rounded-md px-1.5 font-mono text-xs`.

### Thumbnail grid / marquee
16:9 tiles `aspect-video rounded-lg border shadow-md`, two rows scrolling in opposite directions on the landing. In the app: 2-4 column grid, hover lifts 2px. In dark bands: `border-2 border-red-500/60`.

### Dark band block
`bg-[#09090b] text-white` section (or one dark card in a dashboard). Inside: borders `#27272a`, nested tiles `#18181b`, highlight words `text-[#fb2c36]`, soft pill `bg-red-500/20 text-red-400`, kickers uppercase zinc-500, progress fill `#fb2c36`.

### Logo
The real mark is three overlapping red chevrons (opacity 1 / .75 / .5) next to a heavy wordmark. When you build a new product in this style, keep a red rounded-square monogram instead: do not copy the Thumbfast mark.

---

## Hero / marketing

- Hero: centered or left, 900-weight headline, one red underlined word, muted 18px lead, big red CTA + bordered secondary, social proof line below.
- Two soft red orbs behind the hero only: `radial-gradient(circle, rgba(255,0,0,.3) 0%, transparent 70%)`, `blur(100px)`, opacity .2-.3. Marketing only; in the app keep it at 10% or drop it.
- Real output thumbnails carry the color. Never decorative illustrations, 3D blobs or stock photos.
- Stats band: icon circles + 36-40px bold values + muted labels on `bg-muted/50`.
- Pricing on a dark band: white highlighted "Pro" card with a red "Most popular" pill and red check icons; other cards dark.

---

## Charts

- Current series `#c10007` 2px line, area at 12-15% opacity; previous series stone `#d6d3d1` dashed.
- Donut and stacked bars use the red ramp, stone gray for "other".
- Grid lines `#f0eeed`, axis labels 11px `#a8a29e`, mono optional for values.
- Tooltip dark: `bg-[#0c0a09] text-[#fafaf9] rounded-[10px]`, no border.

---

## Motion & effects

- `transition-colors duration-200` on everything interactive.
- Primary CTA lifts `-translate-y-0.5` with a stronger red glow on hover.
- Feature cards: gradient wash fades in over 300ms, icon tile `scale-110`.
- Landing marquees drift slowly (30-40s loop); pause on hover; disable on `prefers-reduced-motion`.
- No bouncy springs, no glassmorphism on product surfaces (header blur is the one exception).

---

## When to use

| Surface | Fit |
|---------|-----|
| Creator / YouTube / social-media tool | Strong fit |
| Bold light SaaS landing with one strong action | Strong fit |
| AI generator app (gallery of outputs + settings) | Strong fit |
| Fintech / trust dashboard | Use `stripe` |
| Dark developer tool | Use `vercel`, `linear` or `raycast` |
| Editorial / reading | Use `new-york-times` |

---

## Anti-patterns

| Avoid | Why |
|-------|-----|
| Red headings, red cards, red sidebar | Red has two jobs: action and danger |
| Bright pure `#ff0000` as the UI red | The product red is deep `#c10007`; bright red only in orbs and dark bands |
| Blue links or blue focus rings | No-blue rule: links are red or ink, focus ring is warm gray |
| Cool slate grays (`#64748b`, `#e2e8f0`) | Neutrals are warm stone |
| Medium-weight (500-600) hero titles | The signature is 800-900 with tight tracking |
| Sharp corners | 14px base radius, pills for badges |
| Heavy drop shadows on cards | Hairline ring + `shadow-xs`; only the CTA glows |
| Gradients on app surfaces | Gradients live in the landing hero orbs only |
| Multi-hue charts | One red ramp + stone gray |
| Emojis as icons | Lucide line icons, 2px stroke |
| A second font family | Inter for everything, JetBrains Mono for data |

---

## Project overrides

If the repo defines `.agents/styles/thumbfast.md` or `.agents/styles/thumbfast-theme.md`, prefer those tokens and components over this portable spec.
