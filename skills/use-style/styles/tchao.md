# Tchao Style

Warm, calm support-tool aesthetic. Bone paper, deep teal ink, a condensed editorial serif for the big moments, white cards on sand hairlines, pill ink buttons. Feels like a quiet morning, not a cockpit.

**Reference vibe:** tchao.app (landing, sign-in, onboarding: the "Zephyr" art direction) and the Tchao inbox app (inset sidebar, white main panel, compact shadcn controls).

---

## Core vibe

- **Warm paper, never grey.** The canvas is bone `#faf5e7` / stone `#f0ebe0`, cards are pure white, hairlines are sand `#e4dccb`. No zinc, no slate, no cool greys anywhere.
- **Teal ink instead of black.** All text, the primary button and the logo tile are deep teal ink `#294b52`. Secondary text is ink-soft `#516c72`. Near-black only for the footer band.
- **Two voices.** Public Sans for everything functional (14px, tight -0.01em tracking). Instrument Serif, a condensed high-contrast serif, for headlines and big numbers only, with an *italic* second line as the signature move.
- **Inset app shell.** The sidebar sits directly on the stone canvas; the main area is a white panel inset 8px from the edges, rounded 14px, with a faint warm shadow.
- **Pastoral accents, used rarely.** Sky-deep `#3a5672` for chat bubbles and "popular" pills, grass `#9aaa4d` / moss `#606f41` for "open" and success, amber `#d59347` for warnings, gold `#fee39a` as a highlight.
- **Soft, rounded, quiet.** Cards 14-16px, inputs and tiles 10-12px, primary CTAs fully pill. Shadows are warm (brown-tinted) and barely there.
- **Uppercase tracked eyebrows.** 11-12px, weight 500, `letter-spacing:.18em`, ink-soft. They introduce every section.

---

## Color

Portable palette. Map to project tokens when available.

| Role | Hex | CSS var (suggested) | Usage |
|------|-----|---------------------|-------|
| Bone | `#faf5e7` | `--tc-bone` | Page background (marketing, auth), soft fills, text on ink |
| Stone | `#f0ebe0` | `--tc-stone` | App canvas behind the inset panel, sidebar, alternate bands, secondary buttons |
| Sand | `#e4dccb` | `--tc-sand` | Borders, inputs, dividers, chart "previous" series |
| Sand strong | `#d6ccb6` | `--tc-sand-strong` | Hover borders, unchecked checkbox, switch track |
| White | `#ffffff` | `--tc-card` | Cards, inset main panel, inputs, popovers |
| Ink | `#294b52` | `--tc-ink` | Headlines, body, primary button, logo tile, active state |
| Ink soft | `#516c72` | `--tc-ink-soft` | Secondary text, descriptions, eyebrows |
| Ink faint | `#8a9b9c` | `--tc-ink-faint` | Placeholders, axis labels, timestamps |
| Sky deep | `#3a5672` | `--tc-sky-deep` | Agent chat bubble, focus ring, "popular" pill, icon tiles |
| Sky | `#65a0ee` | `--tc-sky` | Typing indicator, info, one chart series |
| Sky pale | `#b7cefa` | `--tc-sky-pale` | Accent surface (selected row, info badge bg) |
| Grass | `#9aaa4d` | `--tc-grass` | "Open" / online dot, success series |
| Moss | `#606f41` | `--tc-moss` | Success text, done checkmark, on grass/15 |
| Gold | `#fee39a` | `--tc-gold` | Highlight, "new" marker |
| Amber | `#d59347` | `--tc-amber` | Warning, pending |
| Red | `#dc2626` | `--tc-danger` | Errors, destructive (on red/10 fill) |
| Night | `#0a0a0a` | `--tc-night` | Footer band only |

### Dark variant

Dark is not the brand: Tchao's landing and auth are always light. For an app dark mode, keep the teal family warm:

| Role | Hex |
|------|-----|
| Canvas | `#121a1b` |
| Panel / card | `#182224` |
| Border | `#2a3638` |
| Text | `#f3eee2` (bone tinted) |
| Muted text | `#9fb0b2` |
| Primary | `#faf5e7` on `#294b52` text, or sky `#65a0ee` |

### Tailwind mapping

```css
@theme inline {
  --color-zephyr-bone: #faf5e7;
  --color-zephyr-stone: #f0ebe0;
  --color-zephyr-sand: #e4dccb;
  --color-zephyr-ink: #294b52;
  --color-zephyr-ink-soft: #516c72;
  --color-zephyr-sky: #65a0ee;
  --color-zephyr-sky-pale: #b7cefa;
  --color-zephyr-sky-deep: #3a5672;
  --color-zephyr-grass: #9aaa4d;
  --color-zephyr-moss: #606f41;
  --color-zephyr-gold: #fee39a;
  --color-zephyr-amber: #d59347;
  --font-sans: "Public Sans Variable", "Public Sans", ui-sans-serif, system-ui, sans-serif;
  --font-elegant: "Instrument Serif", Georgia, serif;
}

.zephyr-surface {
  --background: #faf5e7; --foreground: #294b52;
  --card: #fff; --card-foreground: #294b52;
  --primary: #294b52; --primary-foreground: #faf5e7;
  --secondary: #f0ebe0; --muted: #f0ebe0; --muted-foreground: #516c72;
  --accent: #b7cefa; --accent-foreground: #3a5672;
  --border: #e4dccb; --input: #e4dccb; --ring: #3a5672;
  --destructive: #dc2626; --radius: 0.75rem;
}
```

| Need | Class |
|------|-------|
| Page | `bg-zephyr-bone text-zephyr-ink` |
| Card | `rounded-2xl border border-zephyr-sand bg-white p-6` |
| Secondary text | `text-zephyr-ink-soft` |
| Eyebrow | `text-xs font-medium uppercase tracking-[0.18em] text-zephyr-ink-soft` |
| Headline | `font-elegant text-4xl leading-[1.08] tracking-tight text-zephyr-ink sm:text-5xl` |
| Primary CTA | `h-10 rounded-full bg-zephyr-ink px-6 text-sm font-medium text-zephyr-bone hover:bg-zephyr-ink/90` |
| Icon tile | `size-10 rounded-xl border border-zephyr-sand bg-white text-zephyr-sky-deep` |
| Open pill | `rounded-full bg-zephyr-grass/15 px-2 py-0.5 text-[11px] font-medium text-zephyr-moss` |

**Rule:** if a surface looks grey, it is wrong. Every neutral is either bone, stone, sand or white, and every text colour is a shade of teal ink.

---

## Typography

### Font stacks

| Role | Stack |
|------|-------|
| UI / body | `"Public Sans Variable", "Public Sans", ui-sans-serif, system-ui, sans-serif` |
| Display | `"Instrument Serif", Georgia, serif` (weight 400 only, plus italic) |
| Mono | `"Geist Mono", "JetBrains Mono", ui-monospace, Menlo, monospace` |

### Scale

| Use | Size / line-height | Font | Weight | Tracking |
|-----|--------------------|------|--------|----------|
| Hero h1 | 44px mobile, 60px sm, 72px lg / 1.02 | Instrument Serif | 400 | -0.02em |
| Section h2 | 36px mobile, 48px sm / 1.08 | Instrument Serif | 400 | -0.02em |
| App page title | 30-34px / 1.1 | Instrument Serif | 400 | -0.01em |
| Big numerals (KPI, price, step 01) | 30-48px / 1.05 | Instrument Serif | 400 | -0.01em |
| Card title | 16px / 1.4 | Public Sans | 500-600 | -0.01em |
| Body | 14px / 1.5 | Public Sans | 400 | -0.01em |
| Lead (marketing) | 18px / 1.65 | Public Sans | 400 | -0.01em |
| Small / meta | 13px / 1.45 | Public Sans | 400-500 | -0.005em |
| Eyebrow / label | 11-12px / 1.3 | Public Sans | 500 | 0.18em, uppercase |
| Pill text | 11px / 1.3 | Public Sans | 500-600 | 0.04em |

### Weight & tracking

- The serif is only ever weight 400. Never bold it, never fake-bold it.
- The signature: line one roman, line two *italic* (`The path to <br/><em>your customer.</em>`). Use it once per screen.
- Public Sans stays at 400 for body, 500 for buttons, labels and nav, 600 for card titles and unread names. 700 is not used.
- Numbers in tables use `font-variant-numeric: tabular-nums` in Public Sans; big hero numbers use the serif.

---

## Layout & spacing

| Token | Value | Usage |
|-------|-------|-------|
| Base unit | 4px | All spacing is a multiple of 4 |
| Sidebar width | 240-256px | Sits on stone, no right border |
| Inset gap | 8px | Main panel margin (top, right, bottom) on desktop |
| Panel header | 56px, `border-b` sand, `p-4` | Title row with trigger + h1 |
| Page padding | 16px mobile, 24-28px desktop | Inside the white panel |
| Content max | 1280px (`max-w-7xl`) | App pages |
| Card padding | 20-24px (`p-6`), 28px (`p-7`) for feature cards | |
| Card gap | 16px | Grids of cards |
| Section padding | 80px mobile, 112px lg (`py-20 lg:py-28`) | Marketing bands |
| Marketing widths | 768 / 1152 / 1280px | Text, features, full |

### App shell

```tsx
<div className="flex min-h-svh bg-zephyr-stone">
  <aside className="w-60 shrink-0 p-2">{/* org switcher, search, nav */}</aside>
  <main className="m-2 ml-0 flex-1 overflow-hidden rounded-[14px] bg-white shadow-[0_1px_2px_hsl(25_30%_10%/.06)]">
    <header className="flex h-14 items-center gap-3 border-b border-zephyr-sand px-4">
      <h1 className="font-elegant text-2xl text-zephyr-ink">Inbox</h1>
    </header>
    <div className="mx-auto max-w-7xl p-4 lg:p-6">{children}</div>
  </main>
</div>
```

On mobile the sidebar collapses to a sheet and the panel loses its inset (full bleed, no radius).

---

## Borders, radius & elevation

| Element | Radius | Border | Shadow |
|---------|--------|--------|--------|
| Inset main panel | 14px | none | `0 1px 2px hsl(25 30% 10% / .06)` |
| Card | 14-16px | 1px sand | `--tc-shadow` or none |
| Highlighted card (Pro plan) | 16px | 1px ink | `0 24px 60px -24px rgba(41,75,82,.35)` |
| Hero photo frame | 32px | 1px sand/60 | `0 60px 120px -70px rgba(41,75,82,.6)` |
| Input, select, icon tile | 10-12px | 1px sand | none |
| Default button | 10px | 1px sand (outline) | none |
| Primary CTA | 999px | none | none |
| Badge / pill | 999px | none | none |
| Chat bubble | 16px, 6px on the speaker corner | none | none |
| Popover / floating state | 16px | none | `0 24px 60px -24px rgba(41,75,82,.4)` |

```css
--tc-shadow: 0 4px 15px 0 hsl(25 30% 10% / .06), 0 1px 2px -1px hsl(25 30% 10% / .06);
--tc-shadow-float: 0 24px 60px -24px rgba(41, 75, 82, .4);
--tc-ring: 0 0 0 3px rgba(58, 86, 114, .22);
```

Shadows are brown-tinted (hue 25) or ink-tinted, never neutral black. Optional paper grain on marketing pages: an SVG `feTurbulence` noise tile at 250px, `opacity:.028`, fixed over the page.

---

## Component patterns

### Buttons

```tsx
// Primary CTA (marketing, auth, main action)
<button className="inline-flex h-10 items-center gap-2 rounded-full bg-zephyr-ink px-6 text-sm font-medium text-zephyr-bone transition hover:bg-zephyr-ink/90 active:scale-[0.97]">
  Start free <ArrowRight className="size-4 transition-transform group-hover:translate-x-0.5" />
</button>
// App button (compact shadcn sizing)
<button className="inline-flex h-8 items-center gap-1.5 rounded-[10px] border border-zephyr-sand bg-white px-2.5 text-sm font-medium hover:bg-zephyr-stone active:translate-y-px">Export</button>
```

Sizes: app default h-8 (32px), sm h-7, lg h-9; marketing h-10 with px-6; header CTA h-8 px-4 text-xs. Destructive is `bg-red-600/10 text-red-600`, never solid red.

### Cards & tiles

```tsx
<div className="rounded-2xl border border-zephyr-sand bg-white p-6">
  <div className="grid size-10 place-items-center rounded-xl border border-zephyr-sand bg-white text-zephyr-sky-deep"><Inbox className="size-5" /></div>
  <h3 className="mt-4 text-base font-semibold">Shared inbox</h3>
  <p className="mt-1 text-sm text-zephyr-ink-soft">Every visitor message in one calm list.</p>
</div>
```

### Conversation row (signature app component)

Avatar 40px round, with a 20px site favicon badge (radius 2px) at the bottom-right. Name 14px, 600 when unread. Preview 13px ink-soft, "You: …" prefix for own replies, typing state in sky `#65a0ee` with three bouncing dots. Verified: emerald check; warning: amber triangle. Selected row: `bg-zephyr-stone` with radius 10px.

### Chat bubbles

Agent: `bg-zephyr-sky-deep text-white rounded-2xl rounded-bl-md text-[13px] px-3.5 py-2`. Visitor: `bg-zephyr-stone text-zephyr-ink rounded-2xl rounded-br-md`.

### Inputs

`h-10 rounded-xl border border-zephyr-sand bg-white px-3 text-sm placeholder:text-zephyr-ink-soft/60 focus:ring-3 focus:ring-zephyr-sky-deep/25 focus:border-zephyr-sky-deep`.

### Badges

`h-5 rounded-full px-2 text-[11px] font-medium`. Open: grass/15 + moss. Popular: sky-deep + white, uppercase, tracking-wide. Neutral: stone + ink-soft.

---

## Hero / marketing

- Header: 48px, `bg-zephyr-bone/80 backdrop-blur-md border-b border-zephyr-sand/70`, nav links 13px ink-soft, pill CTA on the right.
- Hero: a small 13px sentence-case kicker ("Agentic live chat · Web + iOS"), then a centred serif h1 with an italic second line, an 18px lead in ink-soft, one pill CTA, then trust signals at 13px separated by thin dashes.
- Visual: a large rounded (32px) dreamy pastoral photo (path, meadow, soft sky) with a white scrim at the bottom, and a white browser mock rising out of it (`-mt-44`).
- Bands alternate bone and stone. Step numbers `01-04` and prices `$0 / $20 / $99` are set in the serif at 36-48px.
- Footer: near-black `#0a0a0a`, white/60 links, a giant faint "Tchao" wordmark in the serif.

---

## Charts

- Series ramp: ink `#294b52`, sand `#e4dccb` (previous period), sky-deep `#3a5672`, grass `#9aaa4d`, amber `#d59347`, then sky `#65a0ee`.
- Line 2px ink, previous period 1.5px sand dashed `4 4`. Area fill ink at 10-14%.
- Gridlines: sand at 70%, horizontal only. Axis labels 11px Public Sans, ink-faint.
- Tooltip: ink background, bone text, radius 10px, float shadow.
- KPI value in the serif at 30-34px; label 12-13px ink-soft; delta pill grass/15 + moss or red/10 + red.
- Donut: 14px stroke, stone track, serif number in the centre.

---

## Motion & effects

- 150-200ms ease-out on colour and background. Buttons press with `active:translate-y-px` (app) or `active:scale-[0.97]` (pill CTA).
- Arrow icons nudge `translate-x-0.5` on hover.
- Typing dots bounce with 150ms staggered delays.
- Marketing reveals: fade + 8px rise, once, 400-500ms. Nothing loops, nothing glows.
- Respect `prefers-reduced-motion`: drop all transforms.

---

## Mode selection

| Context | Mode |
|---------|------|
| Landing, pricing, docs marketing | Bone page, stone bands, serif headlines, pastoral photo, grain on |
| Sign-in, onboarding | Split: bone form left, ink photo panel (28px radius) right |
| Signed-in app | Stone canvas, inset white panel, compact h-8 controls, serif page title |
| Chat widget | White panel, sky-deep agent bubbles, stone visitor bubbles |
| Emails | Bone background, white card, ink pill button |

## When to use

| Good fit | Poor fit |
|----------|----------|
| Customer support, chat, inbox, CRM | Trading, monitoring, dense analytics |
| Calm B2B SaaS for small teams | Developer tools that want a terminal feel |
| Onboarding and auth flows that should feel human | Gaming, nightlife, neon brands |
| Products with a "slow, kind" voice | Enterprise dashboards needing many status colours |

---

## Anti-patterns

| Do not | Do instead |
|--------|------------|
| Zinc/slate greys, `#f4f4f5` muted | Stone `#f0ebe0` and sand `#e4dccb` |
| Pure black text | Teal ink `#294b52` |
| Bold or semibold serif | Instrument Serif at 400, italic for emphasis |
| Serif for body, labels or buttons | Public Sans for all UI text |
| Gradients on buttons, logos or cards | Flat fills; the only gradient is the photo scrim |
| Neutral black drop shadows | Warm `hsl(25 30% 10% / .06)` or ink-tinted shadows |
| Sharp corners or 4px radius | 10px controls, 14-16px cards, pill CTAs |
| Saturated blue primary | Ink primary, sky-deep accent |
| Emojis in UI | Lucide line icons at 1.7 stroke |
| Many accent colours on one screen | Ink plus at most one pastoral accent |

---

## Project overrides

If the repo defines `.agents/styles/tchao.md` or `.agents/styles/tchao-theme.md`, prefer those tokens and components over this portable spec. In the Tchao codebase itself, use the `zephyr-*` Tailwind colours, the `.zephyr-surface` class and `font-elegant` from `src/globals.css`.
