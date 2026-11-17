# Codelynx Style

A course sales letter. A white page, one narrow centered reading column and one bright blue `#258eff`. Bold tight Inter headlines carry a light-blue highlighter block on the key phrase. The header is a floating pill island, and buttons are round. The page uses hairlines instead of shadows, with a faint blue pixel texture in the hero gutters. It feels like a friendly, persuasive, very readable letter, not a marketing site.

**Reference vibe:** Codelynx course sales pages (codelynx.dev `/aibuilder`, `/assistant`, `/agents`, `/nowstack`), the "super simple" sales-letter layout. It reads top to bottom:
- Hero: island header, trust row, centered hero with a marked headline, then a blue pill CTA.
- Proof and offer: "for you / not for you" cards, a numbered curriculum and pricing cards.
- Close: FAQ, review wall and a solid blue final CTA card.

---

## Core vibe

- **A letter, not a landing.** Everything sits in one centered column, `max-w-[720px]`. Text is big (17px body, 1.7 line height). The page is read top to bottom like an email from a person, never as a grid of feature tiles.
- **One blue, used like a pen.** `#258eff` is the only strong color: primary buttons, check bullets, numerals, links, the popular plan border and the final CTA card. Everything else is ink on white.
- **Highlighter marks.** The signature move is a light-blue block (`#d0e8ff`, 4px radius) behind one phrase of a headline: "Tout ce que tu vas apprendre avec **[AI Builder]**". Use one mark per heading at most, on the phrase that sells.
- **Hairlines, not shadows.** Sections are split by 1px `#ececee` rules and generous `py-14 sm:py-20` rhythm. Cards are flat gray `#f4f5f7` or tinted washes. Only three things get a shadow: the island header, the offer card and the final CTA.
- **Round and soft.** Buttons, header and chips are pills. Cards are `rounded-2xl` (16px). Hero offer and CTA cards go to `28px`. Nothing is square.
- **Plus / minus washes.** Pros live on a pale blue wash with `+` bullets. Cons live on a pale coral wash with `×` bullets. This pair is the second most recognisable element.
- **Quiet motion.** Blocks fade up out of a blur on enter. The island drops in once, with one shine sweep. Buttons get pressed with a scale of .97.

---

## Color

Portable palette. Map these to project tokens when the project has them.

| Role | Hex | CSS var (suggested) | Usage |
|------|-----|---------------------|-------|
| Canvas | `#ffffff` | `--cx-bg` | Page background |
| Ink | `#111111` | `--cx-ink` | Headings, values, strong text |
| Body | `#3f3f46` | `--cx-body` | Paragraphs, list items |
| Lead | `#5c5c66` | `--cx-lead` | Subtitles under headings, footer |
| Quote | `#6b6b74` | `--cx-quote` | Eyebrows, header links, testimonials |
| Muted | `#8b8b93` | `--cx-muted` | Meta, "INCLUS" labels, strike prices |
| Kicker | `#8a8a8e` | `--cx-kicker` | FAQ / table kickers (uppercase) |
| Line | `#ececee` | `--cx-line` | Hairlines, card borders, dividers |
| Card | `#f4f5f7` | `--cx-card` | Plan cards, offer shell, pill tracks |
| Accent | `#258eff` | `--cx-accent` | Primary CTA, checks, numerals, links |
| Accent ink | `#1d6fd6` | `--cx-accent-ink` | Blue text on light blue (pills, wash titles) |
| Mark | `#d0e8ff` | `--cx-mark` | Highlighter block, "Populaire" pill, selection |
| Popular bg | `#f7fbff` | `--cx-popular` | Popular plan card fill |
| Field border | `#b7d4f4` | `--cx-field` | Inputs, focused fields |
| Plus wash | `#eef6ff` | `--cx-plus` | "C'est pour toi si" card, positive pills |
| Plus body | `#3f4f66` | `--cx-plus-body` | Text inside the plus wash |
| Minus wash | `#fff4f2` | `--cx-minus` | "Ce n'est PAS pour toi" card, errors |
| Minus title | `#9a3b32` | `--cx-minus-title` | Title / text on the minus wash |
| Minus mark | `#d45a4c` | `--cx-minus-mark` | `×` bullets, error dots |
| Check muted | `#d6d6dc` | `--cx-check-muted` | Disabled checks, off switch |

**Dark warm variant** (Agents Config PRO, NowStack): canvas `#262624`, ink `#f4f1ea`, body `#c3c0b6`, lead `#a4a4a0`, line `#3a3a30`, card `#1f1f1d`, accent terracotta `#d97757` with `#111` text, mark `#5a3228`, plus wash `#32261f`, popular `#2c241f`, CTA card `#8a3a28` with `#fff8f3` text, header `rgba(31,31,29,.82)`. It keeps the same layout, only the palette changes. Use it for developer-tool and agent products.

**Dark blue variant:** canvas `#0e1014`, ink `#f4f4f5`, line `#27272f`, card `#16181d`, mark `#1a3a66`, plus wash `#152033`, accent stays `#258eff`.

```css
:root {
  --cx-bg:#ffffff; --cx-ink:#111111; --cx-body:#3f3f46; --cx-lead:#5c5c66; --cx-quote:#6b6b74;
  --cx-muted:#8b8b93; --cx-kicker:#8a8a8e; --cx-line:#ececee; --cx-card:#f4f5f7;
  --cx-accent:#258eff; --cx-accent-ink:#1d6fd6; --cx-mark:#d0e8ff; --cx-popular:#f7fbff; --cx-field:#b7d4f4;
  --cx-plus:#eef6ff; --cx-plus-body:#3f4f66; --cx-minus:#fff4f2; --cx-minus-title:#9a3b32; --cx-minus-mark:#d45a4c;
  --cx-ease:cubic-bezier(.19,1,.22,1);
}
::selection { background:var(--cx-mark); }
```

### Tailwind mapping

| Role | Tailwind |
|------|----------|
| Ink / body / lead | `text-[#111]` / `text-[#3f3f46]` / `text-[#5c5c66]` |
| Line | `border-[#ececee]`, `divide-[#ececee]` |
| Card | `bg-[#f4f5f7]` |
| Accent | `bg-[#258eff] text-white`, `text-[#258eff]` |
| Mark | `bg-[#d0e8ff] rounded px-[.28em] py-[.05em] [box-decoration-break:clone]` |
| Plus / minus wash | `bg-[#eef6ff]` + `text-[#1d6fd6]` / `bg-[#fff4f2]` + `text-[#9a3b32]` |

**Rule:** one strong color per page. Green, purple or gradients never show up, apart from the Trustpilot stars in the trust row. A status that needs amber (pending) is the only allowed exception: `#b45309` on `#fff7e8`.

---

## Typography

- **Font:** Inter, from Google Fonts with the optical size axis: `Inter:ital,opsz,wght@0,14..32,400..800;1,14..32,400`. Stack: `Inter, ui-sans-serif, system-ui, sans-serif`.
- **Mono:** `"JetBrains Mono", ui-monospace, SFMono-Regular, monospace`. Use it only in terminal blocks, code and order ids.
- No display font, no serif. Headlines are just Inter 700 with tight tracking.

| Role | Size | Weight | Line height | Tracking | Color |
|------|------|--------|-------------|----------|-------|
| H1 hero | `2rem` / `2.5rem` sm / `2.75rem` md | 700 | 1.15 | `-0.025em` (tight) | ink |
| H2 section | `1.65rem` / `2rem` sm | 700 | 1.2 | tight | ink |
| H3 | `1.25rem` / `1.35rem` sm | 700 | 1.3 | tight | ink |
| Lead | 17px / 18px sm | 400 | 1.7 | 0 | `#5c5c66` |
| Body | 17px | 400 | 1.7 | 0 | `#3f3f46`, `<b>` in ink |
| Eyebrow | 15px | 400 | 1.5 | 0 | `#6b6b74`, may hold a small mark |
| Card title | 14-16px | 700 | 1.4 | tight | ink |
| List item | 13-15px | 400 | 1.6 | 0 | body |
| Kicker | 11px | 600-700 | 1.4 | `0.1em`-`0.14em` uppercase | `#8a8a8e` / `#9a9aa3` |
| Price | `text-3xl` | 700 | 1.1 | tight, tabular | ink |
| Microcopy | 13px | 400-500 | 1.5 | 0 | muted |

- Bold the last sentence of a lead or paragraph to land the point: "...**Du vrai code qu'il possède à 100%.**"
- Body copy is written in the second person ("tu"). Headings are short, concrete and promise an outcome.

---

## Layout

| Token | Value | Usage |
|-------|-------|-------|
| Letter column | `mx-auto w-full max-w-[720px] px-5 sm:px-6` | Every text section |
| Wide column | `max-w-4xl` / `max-w-5xl` | Pricing pair, review wall, app screens only |
| Section rhythm | `py-14 sm:py-20` | Vertical space between sections |
| Section split | `border-t border-[#ececee]` | Between testimonial / story blocks |
| Card padding | `p-5` plans, `p-6 sm:p-8` washes, `px-6 py-8 sm:px-10 sm:py-10` CTA | |
| Gaps | 8 / 12 / 16 / 24px | Lists 8-12, card grids 16, blocks 24 |

- The hero is **centered**: eyebrow, H1, lead, social proof pill, CTA, video, then the logos kicker. Every section after it is **left aligned** inside the same 720px column.
- Two-column moments (plus/minus cards, pricing, story video + text) collapse to one column under `sm`.

### Borders, radius, elevation

| Element | Radius | Border | Shadow |
|---------|--------|--------|--------|
| Buttons, header, chips, inputs | `999px` | none / `#ececee` | none |
| Cards, video, screenshots | `16px` (`rounded-2xl`) | `1px #ececee` | none |
| Offer shell / final CTA | `28px` (inner `22px`) | none | see below |
| Mark | `4px` | none | none |
| Numeral tile | `12px` (`rounded-xl`) | none | none |

- Island: `0 0 0 1px rgba(0,0,0,.04), 0 8px 30px -12px rgba(17,17,17,.25)`
- Offer inner card: `0 18px 40px -28px rgba(17,17,17,.35)`
- CTA card: `0 24px 60px -24px rgba(37,142,255,.55)`

---

## Signature elements

- **Island header:**
  - Shell: sticky, `pt-3`, a centered pill `h-10 sm:h-11` with `bg-white/80 backdrop-blur-xl`, ring and island shadow.
  - Left: 28px logo + brand in `text-sm font-semibold`.
  - Center: 13px `#6b6b74` links, gap 20px, hidden on mobile.
  - Right: a blue CTA pill `h-8 px-4 text-[13px] font-semibold`.
- **Trust row:** 40px round avatar, then the author name in semibold, a gray `•`, green Trustpilot stars and `4.7`.
- **Social proof pill:** `rounded-full ring-1 ring-black/5 px-3 py-1.5` holding stacked 24px avatars and "255 élèves ont déjà rejoint".
- **Logos kicker:** `text-[11px] font-medium tracking-[0.14em] uppercase text-[#9a9aa3]` above a row of grayscale tool logos.
- **Pixel texture:** square 3-4px blue pixels at about 50% opacity, dithered. They sit only in the left and right gutters of the hero, fade out before the fold, and come with a faint radial glow `rgba(37,142,255,.10)` from the top. They never go behind text.

---

## Components

```tsx
// Primary button: blue pill, presses in
<a className="inline-flex h-12 items-center rounded-full bg-[#258eff] px-7 text-[15px] font-semibold text-white transition duration-150 hover:brightness-105 active:scale-[0.97] sm:px-8">
  Rejoindre AI Builder
</a>
// Secondary: white pill with a hairline
<a className="inline-flex h-12 items-center rounded-full bg-white px-7 text-[15px] font-semibold text-[#111] ring-1 ring-[#ececee] hover:bg-[#f7fbff]">Voir le programme</a>

// Highlighted headline
<h2 className="text-[1.65rem] font-bold leading-[1.2] tracking-tight sm:text-[2rem]">
  Tout ce que tu vas apprendre avec{" "}
  <mark className="rounded bg-[#d0e8ff] px-[.28em] py-[.05em] text-inherit [box-decoration-break:clone]">AI Builder</mark>
</h2>

// Plus / minus cards
<div className="grid gap-4 sm:grid-cols-2">
  <div className="rounded-2xl bg-[#eef6ff] p-5">
    <p className="font-semibold text-[#1d6fd6]">C'est pour toi si</p>
    <ul className="mt-3 space-y-2 text-[15px] text-[#3f4f66]"><li className="flex gap-2"><span className="text-[#258eff]">+</span>…</li></ul>
  </div>
  <div className="rounded-2xl bg-[#fff4f2] p-5">
    <p className="font-semibold text-[#9a3b32]">Ce n'est PAS pour toi si</p>
    <ul className="mt-3 space-y-2 text-[15px] text-[#5c4542]"><li className="flex gap-2"><span className="text-[#d45a4c]">×</span>…</li></ul>
  </div>
</div>
```

- **Check list:** each item gets a `size-4`/`size-5` blue circle with a white check, text 13-15px body. Extras that are not included get `#d6d6dc` gray checks.
- **Pricing cards:**
  - Base card: `rounded-2xl border border-[#ececee] bg-[#f4f5f7] p-5`. The popular one becomes `border-[#258eff] bg-[#f7fbff]` with a `Populaire` pill (`bg-[#d0e8ff] text-[#1d6fd6] text-[11px] font-semibold`).
  - Inside: an "INCLUS" label in 12px semibold uppercase `#8b8b93`. The price is `text-3xl font-bold tabular-nums`, with a discount pill on the mark color and the old price struck through in 13px muted.
- **Curriculum:** hairline rows. Each row has a big blue numeral (or a `size-12 rounded-xl` numeral tile), a 15px bold title, a 14px lead description, and on the right "6 leçons · 8 vidéos" in 13px muted with a chevron.
- **Steps / days timeline:** a vertical `w-px bg-[#ececee]` rail with blue uppercase labels ("JOUR 1") and blue dot bullets `size-1.5`.
- **Testimonial:** `border-y` hairlines, `py-10 sm:py-12`, a centered 15-16px quote in `#6b6b74` with one bold phrase, then a 40px avatar, the name in `text-sm font-semibold` and the role in `text-xs` muted.
- **Story block:** a `rounded-2xl` video thumbnail on the left. On the right: an H3 with a mark on the role ("Vincent, [dentiste] de +40 ans"), two paragraphs and a smaller blue pill CTA.
- **FAQ:** an 11px uppercase kicker, then questions in 15-16px bold. Rows are split by hairlines, with a `size-3.5` chevron in the kicker color.
- **Final CTA card:** `rounded-[28px] bg-[#258eff] text-white`, with two soft white radial highlights and the CTA shadow. Title is `1.65rem`/`2rem` bold. The button is an inverted white pill `h-12 px-8` with `#1d6fd6` text. Microcopy is 13px `text-white/70` ("Paiement unique via Stripe · Accès à vie").
- **Terminal block:** a dark `#111` `rounded-2xl` box with three traffic-light dots and a 13px mono body. Errors are `#d45a4c`. It is the only dark surface on a light page.
- **Footer:** `border-t`, 13px lead color, "© Codelynx, LLC" with a legal links row. No mega footer.

### Applying it to an app or dashboard

- The sidebar becomes the island: a centered pill nav, with the account as a blue CTA pill on the right.
- The page head is centered: eyebrow, then an H1 with a mark on the last word, the lead, and pill actions (segmented track `#f4f5f7` with a white active segment).
- KPI cards look like plan cards: gray `#f4f5f7` with an uppercase label. The headline metric is the "popular" one, with a blue border on `#f7fbff`.
- Content cards are white with an `#ececee` border, 16px radius and no shadow. One supporting card can use the plus wash.
- Statuses: paid is `#1d6fd6` on `#eef6ff`, failed is `#9a3b32` on `#fff4f2`, refunded is `#6b6b74` on `#f4f5f7`.

---

## Charts

- Series: `#258eff`, `#b7d4f4` (previous / comparison), `#7eb6ff`, `#1d6fd6`, `#d6d6dc` (other). These are all blue tints plus one gray.
- Area fill: accent at 12-16% fading to 0. Grid is solid `#ececee`, axis labels 11px `#8b8b93`.
- Tooltip: a white card with radius 12px, ring `rgba(0,0,0,.04)` and the offer shadow. Bars use 4px radius and round legend dots.

---

## Motion

```css
@keyframes cx-enter { from { opacity:0; transform:translateY(18px); filter:blur(8px); } }
.cx-enter { animation:cx-enter 720ms cubic-bezier(.19,1,.22,1) both; } /* stagger 80ms */
@keyframes cx-drop { from { opacity:0; transform:translateY(-140%) scale(.96); filter:blur(6px); } }
.cx-island { animation:cx-drop 900ms cubic-bezier(.16,1,.3,1) 120ms both; }
/* one shine sweep: ::after, 100deg gradient, rgba(37,142,255,.14) to rgba(255,255,255,.5), 1100ms, delay 780ms */
```

- Buttons: `transition 150ms`, hover `brightness(1.05)`, active `scale(.97)`. There are no lifts, no glow pulses and no parallax.
- Respect `prefers-reduced-motion`: remove all enter, drop and shine animations.

---

## When to use

- A course, coaching, info-product or SaaS **sales page**, a waitlist, a launch letter or a checkout recap.
- Long persuasive pages where reading comfort matters more than visual density.
- An app that should feel like the Codelynx sales pages: friendly, light, one blue.
- Pick the dark warm variant for developer and agent tools. Pick `grid` instead for Codelynx's square blueprint look (rails, Science Gothic, mono).

## Anti-patterns

| Don't | Do instead |
|-------|-----------|
| Multi-column feature grids with icons | One 720px column, numbered rows, check lists |
| Drop shadows on every card | Hairlines and flat `#f4f5f7`; shadows only on island, offer and CTA |
| Several accent colors or gradients | One blue `#258eff` plus its tints |
| Marking whole paragraphs or several phrases | One mark per heading, on the selling phrase |
| Square buttons or 6px radius | Full pills; 16px cards; 28px hero cards |
| Gray 14px body copy | 17px / 1.7 body, bold closing sentence |
| Pixel texture behind text | Texture in gutters only, faded before the fold |
| Display or serif headline fonts | Inter 700, tight tracking |
| Marketing voice ("Unlock your potential") | Direct "tu", concrete outcome, real numbers |

---

## Project overrides

If the repo defines `.agents/styles/codelynx.md`, a `super-simple` theme or its own `--ss-*` / `--cx-*` tokens, prefer those values over this file. Keep the structure (letter column, island, marks, plus/minus washes, blue CTA card) and swap only the palette: blue on white by default, terracotta on warm dark for developer-tool products.
