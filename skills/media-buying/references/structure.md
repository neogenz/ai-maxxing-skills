Targeting today is broad: the creative does the targeting (Meta's Andromeda retrieval matches each ad to the people who respond to it). Every split into more campaigns or ad sets divides the conversion data, so keep few of them. Two ways to organise the ads, pick by what the account needs now and say which one you use:

- Angle mode (one ad set = one angle = one audience pocket). 3 to 5 ads of the same angle per ad set, ideally in different formats (face camera, fake comment answer, motion design, static) or several hooks of the same video. Readable: each angle gets its own numbers, and a freelance ad never steals budget from a big-company ad. Best for testing, small budgets, short launches where you must know fast which angle sells.
- Consolidated mode (market default since Andromeda). One broad ad set, or very few, holding 6 to 15 really different ads: different angles, formats and messengers mixed. Meta finds the pocket for each ad itself and the ad set exits learning faster with pooled data. Best for scaling proven creatives and evergreen campaigns. You lose the per-angle reading: read it per ad with `utm_term`.

The usual setup combines them: a test campaign in angle mode (ABO) and a scale campaign in consolidated mode where the winners go. Different means a new angle, format or messenger; changing colours, a CTA button or subtitles is not a new ad for Meta. Launch with 3 to 5 really different angles: a common mistake, an unknown opportunity, a limiting belief, a frustrating problem, a demo or case study. Meta caps an ad set at 50 ads.

Budget level (Meta now calls CBO "Advantage+ campaign budget", and new Leads and Sales campaigns open in the Advantage+ flow by default; check the setup before publishing):

- ABO (budget per ad set) when you need control and a fair comparison: testing new angles or creatives, a test ad set for a video that worked organically, a small budget where Meta would starve some ad sets. Each ad set is guaranteed its spend.
- CBO (budget on the campaign) when the creatives are proven and you want Meta to push money to what converts: scaling, usually once the campaign reaches about 50 results a week. You lose control of the split. Keep retargeting out of it, CBO feeds the cheaper warm audience first.
- Hybrid: CBO with a minimum spend per ad set (`daily_min_spend_target`, about 10 % of the campaign budget each), so every angle gets read while Meta still pushes the winners. Raise the minimum of the winners to steer.

Adding new ads: never drop them into an existing ad set where an incumbent winner already takes the budget. Meta keeps feeding the incumbent; most new ads never get enough spend to be judged. Put new ads in a dedicated test ad set (ABO or with a minimum spend), 3 to 5 ads per test ad set, and move the winners into the scale campaign keeping their post id. Same for a winner stifled by a neighbour ad: its own ad set.

Fix before launch, because Meta cannot change them on an existing ad set and everything must be recreated:

- The optimisation event. Use the one Ads Manager shows as Results and that fires on every sign-up (`Lead`); send the qualification event (for example `SubmitApplication` when revenue is above the threshold) as a custom column, not as the objective, unless volume is high enough. Switching event later means rebuilding the campaign, its ad sets and its ads.
- Countries, language and age. Write the list down and check it before launch: a wrong country removed later restarts learning. Some countries refuse young ages with a language target (Thailand: 20 minimum).
- Exclusions: buyers, past launches' leads (hashed customer lists, refreshed by hand) and a pixel audience of new sign-ups on the page URL so they stop seeing ads automatically.

Every ad gets its own tracked link (`utm_term=angle-<n>`, `utm_content=<format>_<ad>-<slug>_<cta>`) so each lead in the CRM traces back to its ad; to change where an ad lands, change the link, never the ad. Five texts, five titles, five descriptions on every ad, no date, no "free", no tool named, no claim about the viewer's income (Meta rule). Check the AI-generated content label when the ad has generated faces, voices or characters.
