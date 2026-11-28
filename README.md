# RSXigital SEO

Internal SEO pipeline for RSXigital's small-ticket SEO clients. One process, run the same way for every client, with a human approving the risky steps.

## How it runs

```
URL + target location
        │
   Coordinator (agent 0)
        │
   ┌────┴─────┐
 Audit (1)  Keywords (2)        run side by side
   └────┬─────┘
  CHECKPOINT 1: human approves keywords + audit
        │
 Implementation (3)  → change plan + branch/backup
  CHECKPOINT 2: human approves the change plan
        │
 Changes go live (merge + deploy, or WordPress update)
        │
 Content (4)  every 15 days
  CHECKPOINT 3: human approves topic + article
        │
 Reporting (5)  every 2 weeks
```

## Folders

| Folder | What lives there |
|---|---|
| `agents/` | One file per agent. Copy into `~/.claude/agents/` to use them in Claude Code. |
| `config/` | Location groups (e.g. Delhi NCR → Delhi, Gurgaon, Noida…) and shared settings. |
| `templates/` | Output formats every agent must follow, so the next agent can read them. |
| `clients/<client-slug>/` | Everything for one client: brief, audit, keywords, change plan, change log, articles, reports. |
| `scripts/` | Small helpers, e.g. location keyword expansion. |

## Start a new client

1. Copy `clients/_template/` to `clients/<client-slug>/`.
2. Fill `client.yaml` (domain, location, services, platform, OpenSEO project id).
3. In Claude Code: `Use rsx-seo-coordinator to start <client-slug>`.

## Rules every agent follows

- Never change a live site without an approved `change-plan.md` (checkpoint 2).
- Never publish an article without approval (checkpoint 3).
- Never store passwords or logins in this repo. Logins live in the password vault; the repo only says which vault item to use.
- Every change is logged in `clients/<slug>/change-log.md` so it can be undone.
- Content is simple English, humanised, keyword-focused, and written for both Google and AI search.
- Each outside article is a unique rewrite on a relevant site, never a copy-paste.
