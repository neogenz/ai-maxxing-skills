# Lumail Style

Warm friendly SaaS marketing. Paper canvas, ink type, one flare-red action, peach pills and hatched frame rails.

**Reference vibe:** lumail.io landing and pricing. Email-marketing SaaS for creators: centered hero over an orange halftone dither, product mocks on peach wash pads, pricing cards with a red "selected" ring, a full red CTA band at the bottom.

---

## Core vibe

- **Warm paper, not white.** Page is `#F8F7F4` paper, cards are pure white, ink is a warm near-black `#1A1614`. Never cold gray.
- **One flare-red action per view.** `#FF3300` is the only filled color button on a screen. Everything else is a white or paper pill with a hairline border.
- **Peach is the friendly second voice.** `#FFE3D9` for eyebrow pills, chips, badges, checklist circles. `#FBEEE7` wash behind product mocks.
- **Framed column.** Content sits in a centered `1190px` column with 1px warm rules and 40px diagonal-hatched rails on both sides (desktop only).
- **Light display type.** Headlines in Inter **400** with tight tracking (`-0.03em`), not bold. UI and body in Geist. Kicker labels in Geist Mono uppercase.
- **Hairlines over shadows.** `1px #E6E1DA` borders define cards; shadows are barely there. Dashed dividers inside lists.
- **Tactile hero CTA.** The big red button has a darker 3px ledge under it and presses down on click.

---

## Color

Portable palette. Map to project tokens when available.

| Role | Hex | CSS var (suggested) | Usage |
|------|-----|---------------------|-------|
| Paper | `#F8F7F4` | `--lm-bg` | Page background, table header, secondary buttons |
| Card | `#FFFFFF` | `--lm-card` | Cards, inputs, pricing tiers, FAQ items |
| Ink | `#1A1614` | `--lm-fg` | Headlines, values, body on light |
| Muted ink | `#5F5853` | `--lm-muted-fg` | Body copy, nav links, descriptions |
| Subtle ink | `#8F8780` | `--lm-subtle-fg` | Placeholders, mono kickers, axis labels |
| Secondary | `#F0EDE8` | `--lm-secondary` | Hover fill, segmented track |
| Muted surface | `#F2F0EC` | `--lm-muted` | Quote section band, "Included" boxes |
| Border | `#E6E1DA` | `--lm-border` | Every card, input, divider |
| Flare (primary) | `#FF3300` | `--lm-primary` | The one filled CTA, active nav, slider, selected ring, focus ring |
| Flare ledge | `#C72800` | `--lm-primary-ledge` | 3px bottom ledge under the hero CTA (primary mixed 78% with black) |
| Ember | `#C4320A` | `--lm-ember` | Red text on light where flare is too bright |
| Coral | `#F26A4B` | `--lm-coral` | Highlighted words inside headlines, secondary chart series |
| Peach | `#FFE3D9` | `--lm-peach` | Eyebrow pills, chips, badges, check circles |
| Accent tint | `#FFF1EC` | `--lm-accent` | Hovered or selected rows |
| Wash | `#FBEEE7` | `--lm-wash` | Pad behind product mocks and screenshots |
| Void | `#08090A` | `--lm-void` | Rare dark surfaces (code, video frames) |

Email metric colors (charts, stat legends): sent `#8B8F97`, delivered `#3F7FD4`, opened `#2F9E6D`, clicked `#C2762A`, bounced `#C0453A`, complained `#A8324F`, unsubscribed `#7A5BC4`.

### Tailwind mapping (when no project tokens)

```css
:root {
  --lm-bg: #f8f7f4;
  --lm-card: #fff;
  --lm-fg: #1a1614;
  --lm-muted-fg: #5f5853;
  --lm-secondary: #f0ede8;
  --lm-muted: #f2f0ec;
  --lm-border: #e6e1da;
  --lm-primary: #ff3300;
  --lm-peach: #ffe3d9;
  --lm-wash: #fbeee7;
  --lm-radius: 0.625rem; /* 10px base */
  --lm-hatch: repeating-linear-gradient(-45deg,
    color-mix(in oklab, var(--lm-fg) 8%, transparent) 0 1px, transparent 1px 8px);
}
```

| Tailwind | Value |
|----------|-------|
| `bg-[#f8f7f4]` | Paper canvas |
| `bg-white` | Card / input |
| `text-[#1a1614]` | Ink |
| `text-[#5f5853]` | Muted copy |
| `border-[#e6e1da]` | Every hairline |
| `bg-[#ff3300] text-white` | The one CTA |
| `bg-[#ff3300]/10 text-[#ff3300]` | Active nav link |
| `bg-[#ffe3d9]` | Eyebrow pill, chip, check circle |
| `bg-[#fbeee7]` | Mock wash pad |

**Rule:** The layout is paper, white and ink. Red is a single drop per view (one CTA, one selected state, one highlighted word). Peach softens; it never replaces red for the main action.

---

## Typography

### Font stacks

| Role | Stack |
|------|-------|
| Sans (UI, body, hero h1) | `Geist, Inter, ui-sans-serif, system-ui, sans-serif` |
| Display (section headings, prices, quotes) | `Inter, ui-sans-serif, system-ui, sans-serif` with `font-feature-settings: "cv01","cv02","cv03","cv04","ss03"` |
| Mono (kickers, window titles, ticks, IDs) | `"Geist Mono", ui-monospace, SFMono-Regular, monospace` |
| Wordmark only | `"Plus Jakarta Sans"` 600, `-0.034em` |
| Handwritten note (optional) | `Caveat`, for one arrow annotation in the hero |

All on Google Fonts. Never use Plus Jakarta or Caveat for body text.

### Scale

| Level | Pattern |
|-------|---------|
| Hero h1 | Geist 500, `text-[38px] sm:text-[clamp(3rem,5.6vw,4.375rem)] leading-[1.06] tracking-[-0.035em]` |
| Section heading | Inter 400, `text-[1.75rem] sm:text-[2.25rem] leading-[1.15] tracking-[-0.03em]` |
| Card title | Inter 400, `text-xl tracking-[-0.025em]` |
| Lead | Geist 400, `text-base sm:text-lg leading-relaxed text-[#5f5853]` |
| Body | Geist 400, `text-sm sm:text-[15px] leading-relaxed` |
| Kicker / fig label | Geist Mono, `text-xs uppercase tracking-[0.12em] text-[#5f5853]` |
| Price / big metric | Inter 400, `text-4xl tracking-[-0.03em] tabular-nums` + `/month` in `text-sm text-[#5f5853]` |
| Quote | Inter 400, `text-xl leading-snug` |

### Weight & tracking

- Display is light: Inter **400**, never bold. The contrast comes from size and tight tracking.
- Hero h1 is Geist **500**; UI labels and buttons Geist **500**; body 400.
- Negative tracking on everything above 20px (`-0.025em` to `-0.035em`); mono kickers go the other way (`+0.12em`).
- Numbers: `tabular-nums`.

---

## Layout tokens

| Token | Value |
|-------|-------|
| `LM_SHELL` | `mx-auto w-full max-w-[1190px] px-6 lg:px-10` |
| `LM_RAILS` | at `xl`: 40px hatched columns left and right of the shell, `border-x border-[#1a1614]/10` |
| `LM_SECTION` | `py-16 sm:py-24`, sections separated by `border-t border-[#e6e1da]` |
| `LM_CARD_PAD` | `px-6 py-8 sm:px-7 sm:py-10` (pricing), `p-6` (content cards) |
| `LM_WASH_PAD` | `rounded-2xl bg-[#fbeee7] p-5 sm:p-8` |
| `LM_NAV_H` | `h-14` (56px) |

### Page shell (marketing)

- Frosted sticky nav, 56px: `bg-[#f8f7f4]/50 backdrop-blur-[24px] backdrop-saturate-150` + bottom hairline.
- Hero: centered, eyebrow pill, h1, lead, input + CTA row, then a product mock on a wash pad.
- Alternating bands: paper sections, one `bg-[#f2f0ec]` quotes band, a white `border-y` "migrate from" logo strip, a full red CTA band last.
- Rails hatch is the frame of the whole site; drop it below `xl`.

### App shell (dashboard)

- Same paper canvas, 240px sidebar on paper with a right hairline, white cards in a 16px gap grid.
- Sticky frosted top bar 56px. Page head: peach eyebrow pill, Inter 400 title, muted lead, actions on the right.

---

## Borders, radius & elevation

| Element | Radius | Border | Shadow |
|---------|--------|--------|--------|
| Base (`--radius`) | `10px` | | |
| Cards, pricing, FAQ, inputs | `rounded-xl` (14px) | `1px #e6e1da` | none or `0 1px 2px rgba(26,22,20,.04)` |
| Wash pad | `rounded-2xl` (18px) | none | none |
| Product mock frame | `rounded-[20px]` | `1px #e6e1da` | soft |
| Pills, nav buttons, chips | `rounded-full` | | |
| Hero input + CTA | `rounded-xl` | | ledge on CTA |
| Selected pricing card | `rounded-xl` | `2px #ff3300` | none |

Quote card shadow: `0 1px 2px rgb(0 0 0/.05), 0 8px 24px -16px rgb(0 0 0/.15)`.
Headline chip shadow: `0 1px 2px rgba(26,22,20,.05), 0 6px 18px -10px rgba(26,22,20,.2)`.

---

## Component patterns

### Hero CTA (the ledge button)

```css
.lm-cta {
  height: 56px; padding: 0 24px; border-radius: 14px;
  background: #ff3300; color: #fff; font: 500 16px Geist, sans-serif;
  box-shadow: inset 0 1px 0 rgb(255 255 255 / .34), 0 3px 0 #c72800;
  transition: transform .16s cubic-bezier(.16,1,.3,1), box-shadow .16s, filter .16s;
}
.lm-cta:hover { filter: brightness(1.06); }
.lm-cta:active { transform: translateY(3px); box-shadow: inset 0 1px 0 rgb(255 255 255 / .2), 0 0 0 #c72800; }
```

### Pill buttons (nav, cards, secondary)

- Primary: `rounded-full min-h-10 px-5 text-sm font-medium bg-[#ff3300] text-white hover:opacity-90 active:scale-[0.97]`.
- Secondary: `rounded-full min-h-10 px-5 text-sm font-medium border border-[#e6e1da] bg-[#f8f7f4] hover:bg-[#f0ede8]`.
- Log in: plain muted text link, no box.

### Hero input

`h-14 rounded-xl border border-[#e6e1da] bg-white`, left icon cell `w-14 border-r`, focus: `border-[#1a1614]/30` + `box-shadow: 0 0 0 3px rgba(255,51,0,.12)`. Sits in a row with the ledge CTA.

### Eyebrow pill

`inline-flex items-center gap-2 rounded-full bg-[#ffe3d9] px-3 py-1 text-xs font-medium text-[#1a1614]`, preceded by a 6px ink dot. Above every section heading.

### Headline chip

A white bordered chip inline inside the h1: filled icon + red word, `rounded-[0.26em] border border-[#e6e1da] bg-white px-[0.2em]`, chip shadow above. The last words of the headline go `text-[#ff3300]` (or coral `#f26a4b` on large type).

### Nav

Links `rounded-md px-3 py-1.5 text-sm text-[#5f5853] hover:bg-[#f0ede8]`; active `bg-[#ff3300]/10 text-[#ff3300] font-medium`. Right side: muted "Log in", red pill "Sign up". Logo: red rounded square (`#ff3300`, ~20% radius) with a white letter, wordmark in Plus Jakarta Sans 600.

### Wash frame + window bar

Product screenshots never float: they sit in `rounded-2xl bg-[#fbeee7] p-5 sm:p-8`, inside a white `rounded-xl border` panel whose top bar has three `#d9d2c9` dots and a Geist Mono title in `text-xs text-[#5f5853]`.

### Pricing card

White `rounded-xl border px-7 py-10`. Tier name Geist 500, price Inter 400 `text-4xl tabular-nums` + `/month` muted, secondary pill CTA, check-icon list `text-sm text-[#5f5853]`. The card matching the slider volume gets `border-2 border-[#ff3300]` and a peach "For this volume" pill.

### Volume slider (calculator)

Red filled track and thumb on a `#e6e1da` track; mono tick labels (`1K 10K 100K 1M`) in `text-xs text-[#8f8780]`; the number input is square (`rounded-none`), Inter `text-2xl`, right aligned.

### Checklist

Items separated by `border-b border-dashed border-[#e6e1da]`, each with a `size-5 rounded-full bg-[#ffe3d9]` circle holding a red check.

### FAQ

White `rounded-xl border` accordion items, Geist 500 question, a `+` icon that rotates 45deg when open.

### Quotes band

`bg-[#f2f0ec]` section, white quote cards `rounded-xl` with the quote card shadow, quote text Inter 400 `text-xl`, avatar + name + role in muted `text-sm`.

### Final CTA band

Full-width `bg-[#ff3300]`, white Inter 400 heading, white pill button (red text) next to an outlined white pill (`border-white/40 text-white`).

### Status chips (app)

`rounded-full px-2.5 py-0.5 text-xs font-medium` with a 6px dot: paid `#2f9e6d` on `#e6f4ec`, pending `#c2762a` on `#fbefe2`, failed `#c0453a` on `#fbe9e6`, neutral ink on `#f2f0ec`.

### Table (app)

Header row on paper `#f8f7f4`, Geist Mono `11px uppercase tracking-[0.12em] text-[#8f8780]`; rows white with hairlines, hover `#fbfaf8`; IDs in Geist Mono.

---

## Signature backgrounds

- **Hatched rails:** `background-image: repeating-linear-gradient(-45deg, rgba(26,22,20,.08) 0 1px, transparent 1px 8px)` in 40px columns framing the shell.
- **Halftone dither:** the hero sits on an orange pixel/halftone noise (Lumail renders it in WebGL, wave color `rgb(255,37,0)` on white). Portable CSS substitute: `radial-gradient(rgba(255,51,0,.22) 1px, transparent 1.3px)` at `7px 7px`, masked with a radial fade so it only lives behind the hero.
- No gradients on cards, no glows, no glass except the nav frost.

---

## Charts

- Main series flare `#ff3300` 2px line with a soft flare area (8 to 14% opacity); comparison series dashed `#cfc8bf`.
- Categorical order: flare `#ff3300`, ink `#1a1614`, coral `#f26a4b`, peach `#ffc9b8`, stone `#d6d0c8`.
- For email metrics use the metric palette above, always the same color per metric.
- Gridlines `#ece8e2`, axis ticks Geist Mono 10px `#8f8780`. Values Inter 400 tabular.
- Donut track `#f2f0ec`, center value Inter 400.

---

## Motion & effects

- Default ease `cubic-bezier(0.16, 1, 0.3, 1)`, 160ms for buttons and inputs, 200 to 300ms for accordion and tabs.
- Hover: `brightness(1.06)` or `opacity-90` on red, `bg-[#f0ede8]` on neutral.
- Press: pills `scale(0.97)`; ledge CTA `translateY(3px)` with the ledge collapsing.
- Focus: `outline 2px #ff3300, offset 2px` or the `0 0 0 3px rgba(255,51,0,.12)` ring on inputs.
- Sections fade/slide up 8 to 12px on scroll, once. Respect `prefers-reduced-motion`.

---

## Mode selection

| Surface type | Background | Accent | Notes |
|--------------|------------|--------|-------|
| Landing / marketing | paper + hatched rails, halftone hero | one red ledge CTA | peach eyebrows, wash pads, red CTA band |
| Pricing | paper, white tier cards | red selected ring + slider | Inter prices, mono ticks |
| Dashboard / app | paper, white cards | red active nav + one CTA | mono table headers, peach chips |
| Docs / blog | paper, 680px column | red links only on hover | Inter 400 headings |

---

## Anti-patterns

| Avoid | Why |
|-------|-----|
| Pure white page background | The canvas is warm paper `#f8f7f4`; white is for cards |
| Cool grays (`#f3f4f6`, `#6b7280`) | Every neutral is warm (brown-tinted) |
| Two red buttons in one view | Flare is a single drop; secondary actions are paper pills |
| Bold display headlines (600/700) | Lumail headings are Inter 400 with tight tracking |
| Big drop shadows to separate cards | Hairline borders do the work |
| Peach as the main CTA | Peach is for pills and chips; the action is red |
| Square sharp corners on cards | 14px cards, full pills, 18px wash pads |
| Floating screenshots with no pad | Mocks always sit on the `#fbeee7` wash pad |
| Gradient or neon accents | Only the halftone dither and the hatch carry texture |
| Plus Jakarta or Caveat as body font | Wordmark and one hand-drawn note only |
| Orange-brown or salmon in place of `#ff3300` | The flare is a pure, hot red-orange |

---

## Project overrides

If the repo defines `.agents/styles/lumail.md` or `.agents/styles/lumail-theme.md`, prefer those tokens and components over this portable spec.
