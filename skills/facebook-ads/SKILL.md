---
name: facebook-ads
description: Meta Ads (Facebook / Instagram) from the terminal with the user's own Meta app and a never-expiring token - campaigns, ad sets, ads, creatives, audiences, pixels, stats. Use when the user asks to connect Meta Ads, create or pause a campaign, build ad sets, read ad performance, list pixels or audiences, or check what is running on Meta.
---

`<cli>` below is `python3 <this skill's folder>/scripts/facebook-ads.py` (usually `~/.agents/skills/facebook-ads/` or `~/.claude/skills/facebook-ads/`). Run `<cli> <command> < /dev/null` (`help` lists them). Talk to the user in their language, one short step at a time, no jargon.

If you got this skill from a link instead of a local folder, install it first so the script exists: `mkdir -p ~/.agents/skills/facebook-ads/scripts && curl -fsSL https://raw.githubusercontent.com/neogenz/ai-maxxing-skills/main/skills/facebook-ads/scripts/facebook-ads.py -o ~/.agents/skills/facebook-ads/scripts/facebook-ads.py`, then the same for `SKILL.md`, and link it for Claude Code (`mkdir -p ~/.claude/skills && ln -sfn ~/.agents/skills/facebook-ads ~/.claude/skills/facebook-ads` unless `~/.claude/skills` already links to `~/.agents/skills`).

## Connect (once)

`check` fails with "no API key": set up the token. If `dev-browser` is set up, open each page in Chrome AI and do the clicks yourself; the user signs in and copies the token themselves.

1. A Meta app: https://developers.facebook.com/apps, Create app, use case "Create & manage ads with Marketing API", linked to their business portfolio. Reuse an existing app if they have one.
2. A system user: https://business.facebook.com/latest/settings/system_users, Add, name `Claude`, role Admin.
3. Give it access: on that system user, Assign assets: the ad account (full control), the Facebook Page and the pixel / dataset they advertise with.
4. Generate token: pick the app, expiration Never, permissions `ads_management`, `ads_read`, `business_management`, `pages_show_list`, `pages_read_engagement`. The token shows once.
5. Find the ad account id (`act_` followed by digits) in Ads Manager's URL, then the user runs in their own Terminal (Cmd+Space, "Terminal"; PowerShell on Windows) and pastes the token at the hidden prompt: `<cli> login --ad_account act_<id>`, with `<cli>` written as the full path. The token never goes in the chat; if they paste it anyway, pipe it straight in with `printf '%s' '<token>' | <cli> login --ad_account act_<id>`, never repeat it, and tell them to generate a new one later.
6. Prove it: `check`, `account` (note the currency), `campaigns:list`.

## Use

- Account: `check`, `account`, `accounts:list`, `pages:list`, `pixels:list`
- List: `campaigns:list`, `adsets:list`, `ads:list`, `creatives:list`, `videos:list`; narrow with `--query fields=a,b`
- Read one object: `get <id> --query fields=name,status,targeting`
- Children / anything else: `api GET /<campaign_id>/adsets --query fields=...`, `api GET /act_<id>/customaudiences`
- Create (always `"status":"PAUSED"`): `campaigns:create --data '{"name":...,"objective":"OUTCOME_LEADS","special_ad_categories":[],"is_adset_budget_sharing_enabled":false}'`, `adsets:create --data '{...}'`, `ads:create`, `creatives:create`
- Stats: `insights --query level=ad --query date_preset=last_7d`
- Change: `update <id> --data '{"status":"PAUSED"}'`; delete: `delete <id> --yes`

Deciding what to cut, scale or how to structure a launch is the `media-buying` skill's job; this skill executes it.

Copy an existing ad set's settings (`api GET /<campaign>/adsets --query fields=targeting,promoted_object,attribution_spec`) before creating new ones. Budgets are in cents of the account's currency (read it with `account`). Read before writing. Ask before activating, raising a budget, deleting, or anything that spends money. Docs: https://developers.facebook.com/docs/marketing-api
