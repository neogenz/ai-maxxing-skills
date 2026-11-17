#!/usr/bin/env python3
"""Facebook Ads (Meta Marketing API) CLI: one file, Python 3 standard library only. Made with connect-tool."""

import getpass, hashlib, hmac, json, os, re, sys, urllib.error, urllib.parse, urllib.request
from pathlib import Path

# Fill these from the official API docs.
TOOL = "facebook-ads"
ENV_KEY = "FACEBOOK_ADS_TOKEN"
BASE_URL = "https://graph.facebook.com/v25.0"
KEY_URL = "https://business.facebook.com/latest/settings/system_users"  # system user > Generate token
SETTINGS = {"ad_account": "Ad account id (act_...)"}
# Optional: "app_secret" in the config adds appsecret_proof (needed if the app requires it).


def auth_headers(key):
    return {"Authorization": f"Bearer {key}"}


def secret_proof(key, cfg):
    secret = os.environ.get("FACEBOOK_ADS_APP_SECRET") or cfg.get("app_secret")
    return hmac.new(secret.encode(), key.encode(), hashlib.sha256).hexdigest() if secret else None


# name: (METHOD, path, help). {0}, {1} = positional args, {setting} = saved setting.
CAMPAIGN_FIELDS = "id,name,status,effective_status,objective,daily_budget,lifetime_budget,created_time"
ADSET_FIELDS = "id,name,status,effective_status,campaign_id,daily_budget,optimization_goal,billing_event,targeting,promoted_object"
AD_FIELDS = "id,name,status,effective_status,adset_id,creative{id,name}"
INSIGHT_FIELDS = "campaign_name,adset_name,ad_name,spend,impressions,clicks,ctr,cpc,cpm,actions,cost_per_action_type"

COMMANDS = {
    "check": ("GET", "/me?fields=id,name", "Check the token works"),
    "account": ("GET", "/{ad_account}?fields=id,name,currency,account_status,amount_spent,timezone_name", "The ad account"),
    "accounts:list": ("GET", "/me/adaccounts?fields=id,name,currency,account_status", "Ad accounts the token can see"),
    "pages:list": ("GET", "/me/accounts?fields=id,name", "Facebook pages the token can see"),
    "pixels:list": ("GET", "/{ad_account}/adspixels?fields=id,name,last_fired_time", "Pixels / datasets"),
    "campaigns:list": ("GET", f"/{{ad_account}}/campaigns?fields={CAMPAIGN_FIELDS}", "List campaigns"),
    "campaigns:create": ("POST", "/{ad_account}/campaigns", "Create a campaign: --data JSON (always status PAUSED)"),
    "adsets:list": ("GET", f"/{{ad_account}}/adsets?fields={ADSET_FIELDS}", "List ad sets"),
    "adsets:create": ("POST", "/{ad_account}/adsets", "Create an ad set: --data JSON"),
    "ads:list": ("GET", f"/{{ad_account}}/ads?fields={AD_FIELDS}", "List ads"),
    "ads:create": ("POST", "/{ad_account}/ads", "Create an ad: --data JSON"),
    "creatives:list": ("GET", "/{ad_account}/adcreatives?fields=id,name,object_story_spec", "List creatives"),
    "creatives:create": ("POST", "/{ad_account}/adcreatives", "Create a creative: --data JSON"),
    "videos:list": ("GET", "/{ad_account}/advideos?fields=id,title,length,created_time", "List uploaded videos"),
    "insights": ("GET", f"/{{ad_account}}/insights?fields={INSIGHT_FIELDS}", "Account stats: --query level=ad --query date_preset=last_7d"),
    "get": ("GET", "/{0}", "Any object: get <id> [--query fields=a,b]"),
    "update": ("POST", "/{0}", "Update any object: update <id> --data '{\"status\": \"PAUSED\"}'"),
    "delete": ("DELETE", "/{0}", "Delete an object: delete <id> --yes"),
}

CONFIG = Path.home() / ".config" / f"{TOOL}-cli" / "config.json"


def fail(msg):
    sys.exit(f"Error: {msg}")


def load():
    return json.loads(CONFIG.read_text()) if CONFIG.exists() else {}


def save(cfg):
    CONFIG.parent.mkdir(parents=True, exist_ok=True)
    with os.fdopen(os.open(CONFIG, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w") as f:
        json.dump(cfg, f, indent=2)
    CONFIG.chmod(0o600)


def fill(template, args, cfg):
    def sub(m):
        name = m.group(1)
        value = args[int(name)] if name.isdigit() and int(name) < len(args) else cfg.get(name)
        if value is None:
            fail(f"missing {'argument ' + str(int(name) + 1) if name.isdigit() else name}")
        return urllib.parse.quote(str(value), safe="")
    return re.sub(r"\{(\w+)\}", sub, template)


def call(method, path, args, opts):
    cfg = load()
    key = os.environ.get(ENV_KEY) or cfg.get("api_key")
    if not key:
        fail(f"no API key. Run: login (create one at {KEY_URL})")
    if method == "DELETE" and "yes" not in opts:
        fail("this deletes data, add --yes")
    url = fill(BASE_URL, [], cfg).rstrip("/") + fill(path, args, cfg)
    query = list(opts.get("query") or [])
    if dict(query).get("fields") and "fields=" in url:  # --query fields=... replaces the default fields
        url = re.sub(r"[?&]fields=[^&]*", "", url)
    proof = secret_proof(key, cfg)
    if proof:
        query.append(("appsecret_proof", proof))
    if query:
        url += ("&" if "?" in url else "?") + urllib.parse.urlencode(query)
    data = opts.get("data")
    if data == "-":
        data = sys.stdin.read()
    headers = {"Accept": "application/json", "User-Agent": f"{TOOL}-cli", **auth_headers(key)}
    if data:
        try:
            data = json.dumps(json.loads(data)).encode()
        except ValueError:
            fail("--data must be valid JSON")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data or None, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req) as res:
            body, ok = res.read().decode(), True
    except urllib.error.HTTPError as e:
        body, ok = e.read().decode(), False
        print(f"HTTP {e.code} on {method} {path}", file=sys.stderr)
    try:
        body = json.dumps(json.loads(body), indent=2, ensure_ascii=False)
    except ValueError:
        pass
    print(body, file=sys.stdout if ok else sys.stderr)
    sys.exit(0 if ok else 1)


def login(opts):
    cfg = load()
    if sys.stdin.isatty():
        print(f"Create your key here: {KEY_URL}")
        cfg["api_key"] = getpass.getpass("API key (hidden): ").strip()
    else:
        cfg["api_key"] = sys.stdin.read().strip()  # printf '%s' "$KEY" | tool.py login
    for name, question in SETTINGS.items():
        cfg[name] = opts.get(name) or (input(question + ": ").strip() if sys.stdin.isatty() else cfg.get(name))
    if not cfg["api_key"] or not all(cfg.get(n) for n in SETTINGS):
        fail(f"missing key or setting ({', '.join(['key', *SETTINGS])})")
    save(cfg)
    print(f"Saved to {CONFIG}")
    call(*COMMANDS["check"][:2], [], {})


def usage():
    rows = [("login", "Save the API key" + (" and " + ", ".join(SETTINGS) if SETTINGS else "")),
            ("logout", "Forget the key"),
            *((n, c[2]) for n, c in COMMANDS.items()),
            ("api", "api <METHOD> <path> (any endpoint)")]
    print(f"Usage: {sys.argv[0]} <command> [args] [--data JSON|-] [--query k=v] [--yes]\n")
    print("\n".join(f"  {n:<20} {h}" for n, h in rows))


def main():
    args, opts, argv = [], {"query": []}, sys.argv[1:]
    while argv:
        a = argv.pop(0)
        if a == "--yes":
            opts["yes"] = True
        elif a.startswith("--"):
            name, _, value = a[2:].partition("=")
            value = value or (argv.pop(0) if argv else fail(f"--{name} needs a value"))
            if name == "query":
                opts["query"].append(tuple(value.split("=", 1) + [""])[:2])
            else:
                opts[name] = value
        else:
            args.append(a)
    cmd, rest = (args[0], args[1:]) if args else ("help", [])
    if cmd == "login":
        login(opts)
    elif cmd == "logout":
        CONFIG.unlink(missing_ok=True)
        print("Key removed.")
    elif cmd == "api" and len(rest) >= 2:
        call(rest[0].upper(), "/" + rest[1].lstrip("/"), rest[2:], opts)
    elif cmd in COMMANDS:
        call(*COMMANDS[cmd][:2], rest, opts)
    else:
        usage()


if __name__ == "__main__":
    main()
