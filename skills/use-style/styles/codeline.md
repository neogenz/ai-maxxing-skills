# Codeline Style

Dark developer-course landing. Charcoal canvas framed by dashed rails, square geometry, heavy tight Inter headlines, one confident blue, and loud red / green verdict boxes.

**Reference vibe:** codeline.app marketing landing (course platform for developer-creators): dot-grid hero, scribbled underline, boxed keyword, comparison boxes, bento of product snippets, pricing cards with a moving border beam.

---

## Core vibe

- **Charcoal, not black.** The canvas is `#171717` (Tailwind neutral-900), cards step up to `#262626`. Never pure `#000`; it reads softer and more "editor" than `black-grid`.
- **Dashed rails frame everything.** Every section is a centered column (`max-w-6xl`) with dashed left/right borders, and every section ends with a full-bleed dashed horizontal line, so the page reads like a stack of framed panels. Dashes are `1px dashed rgba(229,229,229,.2)`.
- **Square geometry.** The landing forces `--radius: 0`: cards, badges, buttons, tiles, inputs are all square. The single exception is the hero CTA, a fully rounded blue shimmer pill.
- **Heavy, tight headlines.** Inter at `800` with `-0.025em` tracking, 48-60px on desktop. Display type is chunky and confident, body is light and gray.
- **One blue.** `#3b82f6` (blue-500) for the hero CTA, the scribble underline, solid square icon tiles, active tab bars, check marks, and the popular tier button. Everything else is neutral gray.
- **Verdict colors are allowed to be loud.** Comparison boxes use red-500 / green-500 at 20% fill with an 80% border. This "other tools vs us" red/green pairing is part of the brand, not just status.
- **Developer texture.** Dot-grid pattern behind the hero, code snippets with syntax colors, mono for code only.

---

## Color

Exact values from the product tokens (shadcn variables in OKLCH, converted to hex).

| Role | Hex | CSS var (suggested) | Usage |
|------|-----|---------------------|-------|
| Canvas | `#171717` | `--cl-bg` | Page background, header, section fill |
| Muted surface | `#1f1f1f` | `--cl-muted` | Sunken blocks, card footers, segmented tracks |
| Card | `#262626` | `--cl-card` | Pricing cards, popovers, KPI blocks |
| Ink | `#e5e5e5` | `--cl-fg` | Headlines, primary text |
| Muted ink | `#a3a3a3` | `--cl-muted-fg` | Subtitles, descriptions, nav links |
| Subtle ink | `#737373` | `--cl-subtle` | Axis labels, captions, `/month` suffix |
| Border | `#404040` | `--cl-border` | Bento grid lines, inputs, outline buttons |
| Card ring | `rgba(229,229,229,.10)` | `--cl-ring` | 1px ring around cards |
| Rail | `rgba(229,229,229,.20)` | `--cl-rail` | Dashed section rails and dividers |
| Primary | `#3b82f6` | `--cl-primary` | CTA, icon tiles, active tab, checks |
| Primary hover | `rgba(59,130,246,.8)` | `--cl-primary-hover` | `hover:bg-primary/80` |
| Accent (deep blue) | `#1e3a8a` | `--cl-accent` | Bundle tiles, selected chips |
| Accent ink | `#bfdbfe` | `--cl-accent-fg` | Text on deep-blue accent |
| Beam purple | `#9c40ff` | `--cl-beam` | Border-beam gradient end (popular card) |
| Red | `#ef4444` | `--cl-red` | "Other tools" verdict, X icons, destructive |
| Red ink | `#fecaca` | `--cl-red-fg` | Text inside red verdict boxes (red-200) |
| Green | `#22c55e` | `--cl-green` | "Codeline" verdict, check icons in verdicts |
| Green ink | `#bbf7d0` | `--cl-green-fg` | Text inside green verdict boxes (green-200) |
| Warning | `#f97316` | `--cl-warn` | Pending states |

Chart ramp (product `--chart-*` in dark): `#60a5fa → #3b82f6 → #2563eb → #1d4ed8 → #1e40af`.

### Tailwind mapping (when no project tokens)

```css
:root {
  --cl-bg:#171717; --cl-muted:#1f1f1f; --cl-card:#262626;
  --cl-fg:#e5e5e5; --cl-muted-fg:#a3a3a3; --cl-subtle:#737373;
  --cl-border:#404040; --cl-rail:rgba(229,229,229,.2);
  --cl-primary:#3b82f6; --cl-accent:#1e3a8a; --cl-accent-fg:#bfdbfe;
  --cl-red:#ef4444; --cl-green:#22c55e;
  --radius:0;
}
```

| Tailwind | Value |
|----------|-------|
| `bg-neutral-900` | Canvas `#171717` |
| `bg-neutral-800` | Card `#262626` |
| `text-neutral-200` | Ink |
| `text-neutral-400` | Muted ink |
| `border-neutral-700` | Structure `#404040` |
| `border-dashed border-neutral-200/20` | Section rails |
| `bg-blue-500` | Primary |
| `bg-blue-900 text-blue-200` | Accent tile |
| `border-red-500/80 bg-red-500/20` | Red verdict box |
| `border-green-500/80 bg-green-500/20` | Green verdict box |

**Rule:** 90% neutral charcoal. Blue marks the action and the brand moments; red and green appear only as the verdict pair or status. Never a gradient background.

---

## Typography

### Font stacks

| Role | Stack |
|------|-------|
| Sans (everything) | `"Inter Variable", Inter, ui-sans-serif, system-ui, sans-serif` |
| Mono (code only) | `"Commit Mono", "JetBrains Mono", ui-monospace, monospace` |

Inter is loaded as a variable font (100-900). Commit Mono is not on Google Fonts; JetBrains Mono is the portable fallback the product itself declares.

### Scale

| Level | Pattern |
|-------|---------|
| Hero h1 | `text-4xl md:text-5xl lg:text-6xl font-extrabold tracking-tight lg:leading-tight` (60px / 800 / -1.5px) |
| Section h2 | `text-4xl lg:text-5xl font-extrabold tracking-tight` (48px / 800 / -1.2px), `leading-none` when it wraps |
| Card / tier title | `text-xl font-semibold tracking-tight` (20px / 600) |
| Price | `text-5xl font-extrabold tracking-tight` + `text-sm text-muted-foreground` `/month` glued to the baseline |
| Subtitle under h2 | `text-lg font-light text-[#a3a3a3]` (hero: `md:text-xl lg:text-2xl font-normal`) |
| Feature title | `text-base font-semibold leading-7 text-[#e5e5e5]` |
| Body / description | `text-sm md:text-base leading-7 text-[#a3a3a3]` |
| Badge | `text-sm font-medium` |
| Code | mono `text-sm`, syntax tinted (blue keywords, green strings, red numbers) |

### Weight & tracking

- Display: `800`, `tracking-tight` (`-0.025em`). Headings are dense and blocky, never light or condensed.
- Subtitles: `300`-`400`, normal tracking, gray. The weight contrast (800 vs 300) is the signature pairing.
- Sentence case everywhere. No uppercase letter-spaced labels.

---

## Layout tokens

| Token | Value |
|-------|-------|
| `CL_RAIL_ROW` | outer `div`: `border-b border-dashed border-neutral-200/20` (full bleed) |
| `CL_SECTION` | inner: `mx-2 md:mx-4 lg:mx-12 xl:mx-auto max-w-6xl border-x border-dashed border-inherit bg-[#171717] px-4 lg:px-8` |
| `CL_PAD_LG` | `py-20 lg:py-28` |
| `CL_PAD_XL` | `py-24 lg:py-32` |
| `CL_HERO` | `py-12 md:py-20 lg:py-32 md:min-h-[800px] flex items-center` |
| `CL_HEAD` | centered `max-w-xl flex flex-col items-center gap-2 text-center` (badge, h2, subtitle) |
| `CL_GAP` | `gap-8 md:gap-16 lg:gap-20` between head and content |

### Section shell (the signature frame)

```tsx
export function Section({ children, className }) {
  return (
    <div className="border-b border-dashed border-neutral-200/20">
      <section className={cn("mx-2 max-w-6xl border-x border-dashed border-inherit bg-[#171717] px-4 md:mx-4 lg:mx-12 lg:px-8 xl:mx-auto", className)}>
        {children}
      </section>
    </div>
  );
}
```

Every section, header and footer included, uses this shell, so the dashed vertical rails run unbroken from top to bottom of the page.

### Header

Thin (`py-2 md:py-4`), inside the same rails: logo + name, one muted link (`Pricing`), spacer, ghost `Sign in` + outline `Get started` (both `size-sm`, square). Mobile: outline square menu button opening a top sheet.

---

## Borders, radius & elevation

| Context | Radius | Border | Fill |
|---------|--------|--------|------|
| Section frame | 0 | `1px dashed rgba(229,229,229,.2)` | canvas |
| Bento grid | 0 | `1px solid #404040` outer + internal cell lines | canvas |
| Card (pricing, KPI) | 0 | `ring-1 ring-[#e5e5e5]/10` | `#262626` |
| Card footer | 0 | `border-t #404040` | `#1f1f1f` at 50% |
| Badge | 0 | `1px solid #404040` | canvas |
| Button | 0 | outline: `#404040` | blue / `#404040` at 30% |
| Hero CTA | `999px` | none | blue + shimmer |
| Icon tile | 0 (product: `rounded-lg` collapses to ~0) | none | blue |

No drop shadows as structure. The verdict boxes carry a faint `shadow-md`; everything else is flat. Depth = one fill step (`#171717 → #262626`) plus a thin ring.

---

## Component patterns

### Badge (eyebrow above every h2)

Square, bordered, with a tiny gray dot. Sits above each section title.

```tsx
<span className="inline-flex items-center gap-2 border border-[#404040] bg-[#171717] px-2 py-1 text-sm font-medium text-[#e5e5e5]">
  <span className="size-1.5 rounded-full bg-[#a3a3a3]" /> Turn your passion into profits
</span>
```

Solid variant ("Human sized team"): `bg-[#3b82f6] px-2 py-0.5 text-xs font-medium text-white`, no dot.

### Hero headline treatments

Two decorations, used together on one line:

```tsx
<h1 className="text-6xl font-extrabold tracking-tight">
  <span className="relative">
    {/* hand-drawn zigzag underline, 4px blue stroke */}
    <svg viewBox="0 0 219 24" className="absolute inset-x-0 -bottom-3 w-full text-[#3b82f6]" fill="none">
      <path d="M0.5 2H218L21 12.5H182.5L48.5 21.5H151" stroke="currentColor" strokeWidth="4" />
    </svg>
    <span className="relative">Empower</span>
  </span>{" "}
  Developers with Your{" "}
  <span className="-mx-2 -my-1 border border-[#e5e5e5]/40 bg-[#e5e5e5]/10 px-2 py-1">Knowledge</span>
</h1>
```

### Dot-grid backdrop

```css
.bg-dot-pattern {
  background-image: radial-gradient(circle, rgba(229,229,229,.3) 1px, transparent 1px);
  background-size: 8px 8px;
}
/* layer: dots at opacity .5 inset 16px, then a fade */
/* bg-gradient-to-b from-transparent via-[#171717]/80 to-[#171717] */
```

### Buttons

| Variant | Classes |
|---------|---------|
| Hero CTA (shimmer pill) | `rounded-full bg-[#3b82f6] px-6 py-3 text-base text-white` + rotating conic shimmer border (`shimmerSize 0.1em`) |
| Primary | `h-8 bg-[#3b82f6] px-2.5 text-sm font-medium text-white hover:bg-[#3b82f6]/80` |
| Outline | `h-8 border border-[#404040] bg-[#404040]/30 px-2.5 text-sm font-medium text-[#e5e5e5] hover:bg-[#404040]/50` |
| Ghost | `h-8 px-2.5 text-sm font-medium hover:bg-[#1f1f1f]/50` |
| Press | `active:translate-y-px`; focus `ring-3 ring-[#3b82f6]/50` |

### Verdict box (Other tools vs Codeline)

```tsx
<div className="border border-red-500/80 bg-red-500/20 p-4 shadow-md md:p-8">
  <h3 className="text-xl font-semibold">Video focused</h3>
  <p className="mt-2 text-red-200">In typical courses, you only have videos.</p>
  <ul className="mt-4 space-y-2"><li className="flex gap-2"><X className="text-red-500" /> No reminders</li></ul>
</div>
// green twin: border-green-500/80 bg-green-500/20, text-green-200, Check text-green-500
```

Laid out as a two-column grid (`max-w-4xl gap-4 md:gap-8`) with column headings `Other tools` / `Codeline`; on mobile one heading `<red>Other tools</red> VS <green>Codeline</green>`.

### Feature list with icon tiles

```tsx
<div className="relative pl-16">
  <div className="absolute left-0 top-0 grid size-10 place-items-center bg-[#3b82f6]">
    <Mail className="size-6 text-white" />
  </div>
  <dt className="text-base font-semibold leading-7">Weekly Email</dt>
  <dd className="mt-2 text-base leading-7 text-[#a3a3a3]">Receive an AI-generated summary…</dd>
</div>
```

### Bento grid

One outer `border-[#404040]` box split into cells by internal borders (`lg:grid-cols-6`, spans 4+2 then 3+3). Each cell: `p-4 sm:p-8`, title `text-xl font-semibold tracking-tight`, gray description, then a real product snippet (code playground, pricing dropdown, deep-blue bundle tiles `bg-[#1e3a8a] text-[#bfdbfe]` joined by `+` / `=`).

### Feature tabs (top-bar indicator)

Horizontal row of text buttons; the active one gets a `2px` blue bar on its top edge and blue title text; descriptions are muted. Followed by a large screenshot or video with `border-2 border-[#404040] shadow-xl`.

```tsx
<button className="relative flex flex-col gap-2 px-6 pt-6 text-start">
  {active && <span className="absolute inset-x-0 top-0 h-0.5 bg-[#3b82f6]" />}
  <span className={active ? "text-[#3b82f6]" : ""}>Create discount</span>
  <span className="text-sm text-[#a3a3a3]">Create discount for your customers.</span>
</button>
```

### Pricing card

`#262626` square card, `ring-1 ring-white/10`. Tier name `text-xl font-semibold`, price `text-5xl font-extrabold` with muted `/month`, muted description, blue check list, footer strip (`border-t`, `#1f1f1f`) with a right-aligned button: outline for regular tiers, solid blue for the popular one. The popular card adds a **border beam**: a short gradient line (`#3b82f6 → #9c40ff`) travelling around the card edge (15s loop).

### Footer

Inside the rails: logo column (copyright, "Made by…") + four link columns (`Support`, `Legal`, `Ressources`, `Plateforme`), titles `text-lg font-semibold`, links `text-sm text-[#a3a3a3]`.

---

## Logo motif

Codeline's mark is a 3x3 grid of squares forming a "C": full top row, left column, bottom row, with the bottom-right square at 50% opacity. When you need a brand glyph in this style, build it from square pixel blocks, never rounded shapes.

---

## Charts (dashboards in this style)

- Primary series `#3b82f6`, comparison series neutral `#525252` dashed; extra series walk the blue ramp `#60a5fa / #1d4ed8 / #bfdbfe`.
- Flat square bars (`rx: 0`), no glow. Area fill: blue at 18% fading to 0.
- Gridlines `rgba(229,229,229,.08)` or dashed rail color; axis text Inter `11px #737373`.
- Tooltip: `#262626` fill, `#404040` border, square, white bold date.
- Donut: square-ended segments on a `#1f1f1f` track.

---

## Motion & effects

- **Shimmer** on the hero CTA (conic gradient spinning around the pill border) and **border beam** on the popular pricing card: the only two animated decorations.
- Dot pattern fades on hover (`opacity 1 → .2`, `0.5s`).
- Tab indicator slides between tabs (`layoutId` shared animation).
- Buttons: `transition-all`, `active:translate-y-px`, hover darkens to `/80`.
- Respect `prefers-reduced-motion`: stop shimmer and beam.

---

## When to use

| Surface | Fit |
|---------|-----|
| Course / education landing for developers | Strong fit |
| Dev tool or creator SaaS marketing page | Strong fit |
| "Us vs them" comparison and pricing pages | Strong fit |
| Dark admin dashboard for a creator product | Good fit (keep the rails, square cards) |
| Light consumer app, payments UI | Use `stripe` |
| Austere pure-black data tool | Use `black-grid` |
| Condensed blueprint spec landing | Use `grid` |

---

## Anti-patterns

| Avoid | Why |
|-------|-----|
| Pure black `#000` canvas | Codeline is charcoal `#171717`; black turns it into `black-grid` |
| Solid section borders | The frame is dashed at 20% ink; solid lines lose the signature |
| Rounded cards / badges | Radius is 0; only the hero CTA is a pill |
| Light or condensed display type | Headlines are Inter 800, tight, chunky |
| Mono for labels, nav, prices | Mono is for code snippets only |
| A second brand hue (purple, teal) | One blue; purple appears only inside the border beam |
| Gradient section backgrounds or glass | Flat charcoal; texture comes from the dot grid |
| Using red/green as decoration | They are the verdict pair and status, always with 20% fill + 80% border |
| Heavy shadows on cards | Depth is a fill step and a 10% ring |
| Uppercase tracked eyebrows | Eyebrows are sentence-case bordered badges with a dot |

---

## Project overrides

If the repo defines `.agents/styles/codeline.md` or `.agents/styles/codeline-theme.md`, prefer those tokens and components over this portable spec.
