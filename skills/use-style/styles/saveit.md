# SaveIt Style

Warm cinematic dusk. Plum-black canvas, dreamy sunset landscape panels, Instrument Serif display mixed with Geist, a coral-to-pink gradient for the one action that matters, and glass pills everywhere else. Cozy, calm, a little magical.

**Reference vibe:** SaveIt.now landing (saveit.now): "A home for everything you save." Glowing house on a hill at dusk, portals on ridges, an agent chat window, two pricing cards.

---

## Core vibe

- **Plum-black, never neutral black.** The canvas is `#120a10`, a black with a red-violet undertone. Every gray in the system is warm (rose-taupe), never blue or cool.
- **Dusk photography in big rounded frames.** Hero and section panels are full-bleed sunset landscapes inside `32-40px` rounded cards with a hairline border, darkened by a gradient that melts into the canvas at the bottom, plus a faint film-grain noise layer.
- **Serif + sans pairing.** Instrument Serif (regular and italic) for the wordmark, hero titles, card titles, big numbers and step numbers. Geist for body, labels, buttons. Section headlines are Geist with **one italic serif phrase** at the end ("Saving was never the problem. *Finding it again is.*").
- **Sunset gradient, used twice.** `#ff8f50 → #f0648e` fills the primary CTA, the user chat bubble, the "Most popular" badge. A longer `#ffd9a0 → #ff8f70 → #f0648e → #c9a3e8` gradient colors the italic serif phrase in headlines. Nothing else gets a gradient.
- **Glass pills.** Header, secondary buttons, query chips and segmented controls are `rounded-full` with `white/10` fills, `white/10-15` borders and backdrop blur.
- **Veil cards.** Content cards are not a solid gray: they are `white/[0.03]` over plum with a `white/[0.06]` border and `24px` radius. No drop shadows except on the floating agent window.
- **Coral eyebrows.** Every section opens with a tiny `13px` uppercase label, `tracking-[0.2em]`, coral `#ff8f70` ("THE PROBLEM", "THE AGENTIC SIDE", "PRICING").

---

## Color

Taken from the landing code (`features/marketing/landing/*`, `.landing-dusk` theme). Map to project tokens when available.

| Role | Hex | CSS var (suggested) | Usage |
|------|-----|---------------------|-------|
| Canvas | `#120a10` | `--si-bg` | Page background, footer, gradient fade target |
| Panel | `#160b12` | `--si-panel` | Header glass (at 70%), chat window, step cells |
| Card | `#1a0e15` | `--si-card` | Solid card when a veil is not possible |
| Raised | `#251621` | `--si-raised` | Muted/secondary fill, inputs on solid panels |
| Accent fill | `#2b1a26` | `--si-accent-fill` | Hover on solid panels |
| Phone frame | `#1d1017` | `--si-frame` | Device mockups, tooltips |
| Veil | `rgba(255,255,255,.03)` | `--si-veil` | Default card fill over the canvas |
| Ink | `#f7ede8` | `--si-fg` | Headlines, primary values (warm off-white) |
| Ink on photo | `#ffffff` | `--si-fg-photo` | Titles over landscape images |
| Body on photo | `#f3dfd6` | `--si-body-photo` | Paragraphs over images |
| Peach | `#ffd9c2` | `--si-peach` | Eyebrows over photos, secondary button text, sparkle icons |
| Sand | `#c9a99b` | `--si-sand` | Card labels ("Free", "Pro"), chip text |
| Muted ink | `#a89099` | `--si-muted-fg` | Body copy, nav links, descriptions |
| Faint ink | `#8a7078` | `--si-faint-fg` | Domains, placeholders, meta |
| Border | `rgba(255,255,255,.08)` | `--si-border` | Image frames, header pill, windows |
| Border soft | `rgba(255,255,255,.06)` | `--si-border-soft` | Veil cards, inner dividers |
| Border glass | `rgba(255,255,255,.15)` | `--si-border-glass` | Glass buttons |
| Coral | `#ff8f70` | `--si-coral` | Eyebrows, `.now` in the wordmark, check icons, links, focus ring |
| Coral tag text | `#ffb694` | `--si-coral-text` | Text on coral-tinted tags |
| Coral tag fill | `rgba(255,143,80,.10)` | `--si-coral-soft` | Tag / badge background |
| Gradient start | `#ff8f50` | `--si-grad-a` | CTA gradient left |
| Gradient end | `#f0648e` | `--si-grad-b` | CTA gradient right |
| Online green | `#28c840` | `--si-good` | Status dot, "Online" pill (on `#28c840/15`) |
| Error | `#f75c60` | `--si-bad` | Destructive (the app's dark destructive token) |

### Gradients (the only ones allowed)

```css
--si-grad: linear-gradient(90deg, #ff8f50 0%, #f0648e 100%);              /* CTA, chat bubble, badge */
--si-grad-text: linear-gradient(100deg, #ffd9a0 0%, #ff8f70 40%, #f0648e 70%, #c9a3e8 100%); /* italic serif phrase */
--si-photo-fade: linear-gradient(to bottom, rgba(18,10,16,.5), rgba(18,10,16,.2) 50%, rgba(18,10,16,.9)); /* over hero photos */
--si-featured: linear-gradient(to bottom, rgba(255,143,80,.08), rgba(255,255,255,.03)); /* featured pricing card */
```

### Film grain (used on every photo panel)

```css
.si-noise { pointer-events:none; opacity:.06; background-size:250px;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 600 600'%3E%3Cfilter id='a'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.65' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23a)'/%3E%3C/svg%3E"); }
```

### Light in-app variant (the SaveIt web app itself)

The logged-in product is light and warm, same family: stone canvas `#fbfaf9`, ink `#181613`, muted `#6c6864`, border `#e6e4e2`, secondary `#f1f0ed`, primary orange `#e65719` (`oklch(.64 .19 40)`), radius `12px`, soft warm shadows `0 1px 2px oklch(.2 .01 60/.05)`. Use it for dense app screens when dark dusk is too moody; keep Geist + Instrument Serif.

### Tailwind mapping (when no project tokens)

```css
:root {
  --si-bg:#120a10; --si-panel:#160b12; --si-fg:#f7ede8; --si-muted-fg:#a89099; --si-faint-fg:#8a7078;
  --si-peach:#ffd9c2; --si-sand:#c9a99b; --si-coral:#ff8f70;
  --si-border:rgba(255,255,255,.08); --si-border-soft:rgba(255,255,255,.06);
}
```

| Tailwind | Value |
|----------|-------|
| `bg-[#120a10]` | Canvas |
| `bg-white/[0.03] border-white/[0.06]` | Veil card |
| `bg-[#160b12]/70 backdrop-blur-xl` | Header / window glass |
| `text-[#f7ede8]` | Ink |
| `text-[#a89099]` | Body / muted |
| `text-[#ff8f70]` | Coral accent |
| `bg-gradient-to-r from-[#ff8f50] to-[#f0648e]` | Primary CTA |
| `bg-white/10 border-white/10` | Glass button |

**Rule:** 90% of the page is plum-black, warm grays and photography. Coral marks structure (eyebrows, checks, links); the sunset gradient marks the single most important action on screen. Never a cool gray, never a blue accent.

---

## Typography

### Font stacks

| Role | Stack |
|------|-------|
| Display | `"Instrument Serif", Georgia, serif` (400, normal + italic) |
| Sans (body, UI) | `Geist, ui-sans-serif, system-ui, sans-serif` |
| Mono (IDs, code) | `"Geist Mono", ui-monospace, SFMono-Regular, monospace` |

All three are on Google Fonts. Instrument Serif only exists in weight 400: never fake-bold it.

### Scale

| Level | Pattern |
|-------|---------|
| Hero title | `font-display text-5xl sm:text-6xl lg:text-7xl tracking-tight text-white` + second line in `<em>` italic, `text-shadow:0 2px 40px rgba(18,10,16,.55)` |
| Section headline | `text-4xl sm:text-6xl leading-[1.05] tracking-tight text-[#f7ede8]` (Geist 400) + `<em class="font-display italic gradient-text">` phrase |
| Eyebrow | `text-[13px] font-medium uppercase tracking-[0.2em] text-[#ff8f70]` (`#ffd9c2` over photos) |
| Card title | `font-display text-2xl text-[#f7ede8]` |
| Big number / price | `font-display text-4xl` to `text-5xl tracking-tight` ("0 folders", "$5") |
| Step number | `font-display text-lg text-[#ff8f70]` ("01", "02") |
| Body | `text-base leading-relaxed text-[#a89099]`, max `max-w-md` to `max-w-xl` |
| Card body | `text-sm leading-relaxed text-[#a89099]` |
| Label | `text-sm font-medium text-[#c9a99b]` |
| Meta | `text-[11px]` to `text-[13px] text-[#8a7078]` |
| Wordmark | `font-display text-lg tracking-tight` "SaveIt" + `<span class="text-[#ff8f70]">.now</span>` |

### Weight & tracking

- Serif always 400; contrast comes from size and italics, not weight.
- Geist headlines 400 with `tracking-tight`; UI labels 500; buttons 500, gradient CTA 600.
- Uppercase only for eyebrows (0.2em tracking). Everything else sentence case.

---

## Layout tokens

| Token | Value |
|-------|-------|
| `SI_SHELL` | `mx-auto max-w-6xl px-6` |
| `SI_SECTION` | `py-24 sm:py-32` (pb only when the previous section already has top space) |
| `SI_CARD` | `rounded-3xl border border-white/[0.06] bg-white/[0.03] p-7` |
| `SI_PHOTO_PANEL` | `relative overflow-hidden rounded-[2.5rem] border border-white/[0.08]` (hero `rounded-[2rem]`) |
| `SI_GRID_3` | `grid gap-4 sm:grid-cols-3` |
| `SI_SPLIT` | `grid items-center gap-12 lg:grid-cols-2` (copy left, demo right) |

### Page rhythm

1. Floating pill header (fixed, `mt-4`, `max-w-6xl`).
2. Photo hero card, centered serif title, two pill buttons, a dash-separated trust line.
3. Text section: eyebrow + headline with serif phrase + 3 veil cards.
4. Photo panel with title anchored bottom-left, then a 3-cell strip joined by `gap-px bg-white/[0.06]` hairlines.
5. Split section: copy + small photo left, product demo window right.
6. Pricing (2 cards), FAQ (title left `lg:w-72`, accordion right), photo CTA, footer on `#120a10`.

```tsx
<div className="bg-[#120a10] text-[#f7ede8]">
  <header className="fixed inset-x-0 top-0 z-50">
    <div className="mx-4 mt-4 flex h-12 max-w-6xl items-center justify-between rounded-full border border-white/[0.08] bg-[#160b12]/70 px-5 backdrop-blur-xl lg:mx-auto">...</div>
  </header>
  <section className="px-6 pt-24 sm:pt-28">
    <div className="relative mx-auto max-w-6xl overflow-hidden rounded-[2rem] border border-white/[0.08]">
      <img className="absolute inset-0 size-full object-cover" />
      <div className="absolute inset-0 bg-gradient-to-b from-[#120a10]/50 via-[#120a10]/20 to-[#120a10]/90" />
      <div className="si-noise absolute inset-0" />
      <div className="relative px-6 pb-20 pt-16 text-center sm:px-12 sm:pb-28 sm:pt-24">...</div>
    </div>
  </section>
</div>
```

For a dashboard: keep a quiet plum sidebar with pill nav, make the top bar the floating glass pill, and turn the page header into a dusk panel (sky gradient + grain) that holds the serif greeting.

---

## Borders, radius & elevation

| Context | Radius | Border | Fill / shadow |
|---------|--------|--------|---------------|
| Photo panel / big section card | `32-40px` | `white/[0.08]` | photo + fade, no shadow |
| Content / pricing card | `24px` (`rounded-3xl`) | `white/[0.06]` | `white/[0.03]` |
| Featured card | `24px` | `#ff8f70/30` | `--si-featured` gradient |
| List row inside a window | `12px` (`rounded-xl`) | `white/[0.06]` | `white/[0.03]`, hover `white/[0.05]` |
| Icon tile | `8px` | none | `white/[0.06]` |
| Buttons, chips, header, inputs in pills | `999px` | `white/10-15` | glass |
| Floating demo window | `24px` | `white/[0.08]` | `#160b12` + `shadow-2xl shadow-black/40` |

Depth comes from photography, veils and blur. The demo window and phone mockup are the only things that cast a shadow.

---

## Component patterns

### Primary CTA (sunset gradient pill)

```tsx
<a className="inline-flex h-11 items-center justify-center rounded-full bg-gradient-to-r from-[#ff8f50] to-[#f0648e] px-7 text-sm font-semibold text-white transition-transform hover:scale-[1.02] active:scale-[0.96]">Go Pro</a>
```

### Glass button (default secondary, also on photos)

```tsx
<button className="h-10 rounded-full border border-white/10 bg-white/10 px-6 text-sm font-medium text-white backdrop-blur-sm transition-[background-color,transform] hover:bg-white/20 active:scale-[0.96]">Start saving free →</button>
```

### Outline peach button / white solid button

```tsx
<a className="h-10 rounded-full border border-white/10 px-6 text-sm font-medium text-[#ffd9c2] hover:bg-white/5 hover:text-white">Get the iOS app</a>
<button className="h-11 rounded-full bg-white px-7 text-sm font-semibold text-[#120a10] hover:bg-white/90">Start saving free</button>
```

White solid is reserved for the final CTA over a photo.

### Section headline with serif phrase

```tsx
<span className="text-[13px] font-medium uppercase tracking-[0.2em] text-[#ff8f70]">The agentic side</span>
<h2 className="mt-4 text-4xl leading-[1.05] tracking-tight sm:text-6xl">
  Your bookmarks <em className="font-display italic bg-[linear-gradient(100deg,#ffd9a0,#ff8f70_40%,#f0648e_70%,#c9a3e8)] bg-clip-text text-transparent">work for you</em> now.
</h2>
```

### Veil card

```tsx
<div className="rounded-3xl border border-white/[0.06] bg-white/[0.03] p-7">
  <h3 className="font-display text-2xl">Folders rot</h3>
  <p className="mt-3 text-sm leading-relaxed text-[#a89099]">Every folder system dies the day you're too busy to file.</p>
</div>
```

### Agent / app window

macOS traffic lights (`#ff5f57`, `#febc2e`, `#28c840`, `size-3`), sparkle icon in `#ffd9c2`, "Online" pill (`bg-[#28c840]/15 text-[#28c840] text-[10px]`), user bubble in the sunset gradient with `rounded-2xl rounded-br-md`, result rows as `rounded-xl` veils with a favicon tile, title, faint domain and a coral tag.

### Tag / query chip

```tsx
<span className="rounded-full bg-[#ff8f50]/10 px-2.5 py-0.5 text-[10px] font-medium text-[#ffb694]">Article</span>
<span className="rounded-full border border-white/20 bg-[#120a10]/50 px-4 py-2 text-[13px] text-[#ffd9c2] backdrop-blur-md">"that pink landing page"</span>
```

### Pricing card

Label in sand, serif price `text-5xl`, period in muted, a bullet dot (coral when featured, `white/30` otherwise) before the billing note, coral `Check` icons, full-width pill button. Featured card adds the gradient badge `absolute -top-3 right-8`.

### Trust line

`Free forever - 20 bookmarks - No credit card - Web + iOS` in `text-[13px] text-[#e8cfc4]/70`, separated by plain hyphens.

### FAQ accordion

Rows separated by `border-white/[0.08]`, question `text-[15px] text-[#f7ede8]`, answer `text-sm text-[#a89099]`, chevron right. No card around it.

---

## Charts

- Lead series coral `#ff8f70` (2-2.25px line, area fill coral at ~30% fading to 0).
- Previous period: dashed muted plum `#6e5560`; bars for previous `#5a4450`.
- Categorical ramp follows the sunset: `#ff8f70`, `#f0648e`, `#ffd9a0`, `#c9a3e8`, `#5a4450`.
- Grid `white/5`, axis text Geist `11px #8a7078`. Tooltip `#1d1017`, `12px` radius, `white/8` border.
- Big chart numbers (totals, donut center) in Instrument Serif.

---

## Motion & effects

- Sections fade up on scroll: `opacity 0 → 1`, `y 16 → 0`, `0.5s`, ease `[0.25, 0.4, 0.25, 1]`, children staggered `0.08s`.
- Every button presses in: `active:scale-[0.96]`, transitions `150ms` on transform, background, color.
- Gradient CTA grows `hover:scale-[1.02]`; glass buttons brighten `white/10 → white/20`.
- Agent demo types character by character (`45ms`), with a pulsing caret and spinning loader.
- Respect `prefers-reduced-motion`: drop the fade-ups and the typing.

---

## Mode selection

| Surface | Treatment |
|---------|-----------|
| Landing / marketing | Full dusk: photo panels, grain, serif heroes |
| Dashboard / app shell (dark) | Plum canvas, veil cards, dusk gradient header panel, serif numbers |
| Dense logged-in app | Light in-app variant (stone + orange), same fonts |
| Pricing / checkout | Two veil cards, featured one with coral border + gradient CTA |

---

## Anti-patterns

| Avoid | Why |
|-------|-----|
| Neutral `#000` / `#0a0a0a` / cool zinc grays | SaveIt's darks are plum `#120a10` and its grays are rose-taupe |
| Solid gray cards | Cards are a `white/[0.03]` veil over plum, not a flat `#1a1a1a` |
| Bold serif or all-serif headlines | Serif is 400 only, and section headlines are Geist with one italic serif phrase |
| Gradient on everything | Only the CTA/bubble/badge gradient and the italic-phrase text gradient |
| Blue or purple primary | The accent is coral; lilac only appears at the tail of the text gradient |
| Small radius (`4-8px`) on cards | Cards are `24px`, photo panels `32-40px`, buttons fully round |
| Stock office photos or 3D blobs | Imagery is calm dusk landscapes with a glowing place (house, portal, observatory) |
| Heavy shadows on cards | Only the floating demo window and phone mockup cast shadows |
| Square buttons | Every button is a pill |
| Dense uppercase labels everywhere | Uppercase is reserved for the coral eyebrow |

---

## Project overrides

If the repo defines `.agents/styles/saveit.md` or `.agents/styles/saveit-theme.md`, prefer those tokens and components over this portable spec.
