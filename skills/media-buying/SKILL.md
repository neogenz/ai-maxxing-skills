---
name: media-buying
description: Media buying judgment for Meta ads (cut, scale, structure, diagnosis) with targets per funnel type. Use when the user says audite mes pubs, est-ce que je coupe cette pub, je monte le budget, prépare la structure du lancement, pourquoi mon CPL a monté, or asks what to shoot next.
---

This skill decides; a Meta tool executes (the `facebook-ads` skill if installed, else the Marketing API or Ads Manager). All amounts are in US dollars; convert the account's numbers to $ before comparing them to the references. Talk to the user in their language, short and concrete.

If you got this skill from a link instead of a local folder, install nothing else from the repo: fetch a reference only when a step needs it, with `curl -fsSL https://raw.githubusercontent.com/neogenz/ai-maxxing-skills/main/skills/media-buying/<path> -o <scratch>/<file>`, and read another skill it names only when you reach it, from `https://raw.githubusercontent.com/neogenz/ai-maxxing-skills/main/skills/<skill-name>/SKILL.md`.

1. Find the project's notes: its decisions, its past launch numbers and its ads log if it has one (in the brain, the project's `About.md`; ask the user where they are if you cannot find them). Never redo a rejected option without new numbers.
2. Name the funnel type and open its targets: live or webinar sold after the event [funnel-webinar.md](references/funnel-webinar.md), free lead magnet [funnel-lead-magnet.md](references/funnel-lead-magnet.md), ad to sales page [funnel-direct-sale.md](references/funnel-direct-sale.md), SaaS sign-up or trial [funnel-saas.md](references/funnel-saas.md). If the project has its own past numbers, they beat the reference.
3. Pull the data from Meta: `insights` at level ad and adset, `date_preset=maximum` plus `today`/`yesterday` for the trend, with fields spend, impressions, cpm, inline_link_clicks, inline_link_click_ctr, frequency, reach, actions, video_thruplay_watched_actions, cost_per_action_type. Then pull lead quality from the CRM or email tool (contacts of the launch, joined to each ad by `utm_content` / `utm_term`). How to compute hook rate, hold rate and page conversion is in [diagnosis.md](references/diagnosis.md). No Meta access yet: run the `facebook-ads` skill first.
4. Do the job asked:
   - Audit or cut: apply [cut-and-scale.md](references/cut-and-scale.md): ad by ad in test ad sets, at ad set level in consolidated ones. Pause on your own every ad that meets the cut rule, because pausing only saves money.
   - Scale: apply the scale part of [cut-and-scale.md](references/cut-and-scale.md). Propose, never apply: raising a budget or a minimum spend, reactivating, creating an ad set or an ad waits for the user's Go.
   - Structure of a launch, or where to put new ads: [structure.md](references/structure.md).
   - A number moved (CPL, CPM, page): walk the path in [diagnosis.md](references/diagnosis.md) from the money up to the first step that breaks.
   - What to shoot next: [creatives.md](references/creatives.md).
5. Return one table per level (ad set, then ad): spend, leads, CPL, qualified leads, CPL qualified, hook rate, hold rate, CTR, frequency, page conversion, verdict (keep, cut, watch, not judged yet). Under it, what you paused with ids, and what you propose with the expected effect. Say in one line which step of the funnel limits profit most today.
6. Write what changed and why in the project's ads log (date, ids, numbers, reason), and every new decision or rejected option in the project's decisions. When a launch ends, record its real numbers in the project notes so the next launch starts from them.

Stop after the report. Respect Meta's limit of one budget change per ad set every 30 seconds (error #613).

This skill is a starting point: the references hold market benchmarks. Once you have your own launch numbers, ask your agent to rewrite the targets with them, and to grill you on your own rules ("when do I cut", "what is a qualified lead for me") so the skill thinks like you.
