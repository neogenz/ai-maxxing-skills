Read from the money upward and fix the one step that limits profit most, not every rate at once. Look at volumes before rates: 50 % of 4 people means nothing.

| step | metric | how |
|---|---|---|
| reach | CPM | spend / impressions × 1000 |
| stop the scroll | hook rate | 3-second video views (`actions` video_view) / impressions |
| keep watching | hold rate | ThruPlays (`video_thruplay_watched_actions`) / 3-second video views |
| click | CTR link | inline_link_clicks / impressions |
| page | page conversion | leads / landing_page_view (or link clicks if no LPV) |
| lead | CPL | spend / leads (Meta) or sign-ups in the CRM |
| quality | qualified CPL | spend / leads above the threshold (CRM, by `utm_content`) |
| then | attendance, offer clicks, sales, cash, CAC, ROAS | see the funnel reference |

For a creative, read in this order: hook rate, then hold rate, then CTR, then page conversion; the first one below target is the problem. What each symptom means:

- High CPM: market and audience (end-of-year season, exclusions of the cheapest people, rich countries cost more). Not a creative problem by itself; act on it only if CPL suffers.
- Low hook rate (under about 25 %, good above 30 %): the first 3 seconds. Test new hooks on the same video before a new video.
- Good hook, low hold rate (under about 15 %, good 20 to 25 %): the video loses people after the hook; cut the slow part, show the proof sooner.
- Good hook and hold, low CTR (under 1 %): the body or the CTA does not sell the next step.
- Good CTR, low page conversion: the page, or a mismatch between ad and page. The most common real cause: when CPL rises much faster than CPM, look at the page first. Compare page conversion per ad: an ad far below the others promises something the page does not say.
- Cheap leads, poor quality: the ad attracts the wrong people (freebies, tips, "free"). Make it filter: say who it is for and who it is not for, announce the paid offer at the end.
- Country check: join CRM leads to a country (browser time zone recorded on the sign-up event, else phone prefix) and compute qualified CPL per country. Cheap-CPM countries often convert badly on the page: judge countries on qualified CPL, never on CPM.
- Fatigue: frequency rising with flat reach and rising CPL on an ad that used to win. See cut-and-scale.md.
- Placements: Reels carry the spend. Cutting Audience Network or in-stream for a few percent of the spend is not worth restarting learning.

Compare like with like: same period, same campaign, same attribution window, paid separated from the mailing list, each live date separated. Compare first to the project's own past launches, then to the funnel reference.
