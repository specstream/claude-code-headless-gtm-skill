# Headless GTM skill for Claude Code, Cursor and Codex

A ready to install agent skill and MCP config for prospecting and enrichment from the live web. Your coding agent gets SpecStream's tools and a playbook for using them: ready lists before new finds, the fast tier for single facts, page reads with a question, vendor lookups from subprocessor lists, an authority filter before any paid step, and a hard stop before anything spends money without your yes.

Every value comes back with the page it was read from, so the CSV your agent writes can be checked row by row.

## What is in it

| Path | For | What it does |
|---|---|---|
| [`skills/headless-gtm/SKILL.md`](skills/headless-gtm/SKILL.md) | Claude Code (and any agent that reads skills) | when to use which tool, the spending rules, the output format |
| [`.mcp.json`](.mcp.json) | Claude Code | connects the `specstream` MCP server; the key comes from your environment |
| [`cursor/mcp.json`](cursor/mcp.json) | Cursor | the same server for Cursor |
| [`codex/config.toml`](codex/config.toml) | Codex CLI | the same server, and Codex asks you before the one tool that starts a paid run |
| [`check_mcp.py`](check_mcp.py) | any machine | checks the connection without running a tool |

## Install

### Claude Code

```bash
git clone https://github.com/specstream/claude-code-headless-gtm-skill
mkdir -p ~/.claude/skills && cp -r claude-code-headless-gtm-skill/skills/headless-gtm ~/.claude/skills/
claude mcp add --transport http --scope user specstream https://api.specstream.ai/mcp    # then /mcp to sign in with OAuth
```

Or, with a key instead of OAuth, copy `.mcp.json` into your project and set `SPECSTREAM_API_KEY`. Claude Code fills `${SPECSTREAM_API_KEY}` from your environment, so the file holds no key and can be committed. For one project only, copy `skills/headless-gtm` to `.claude/skills/` in that project.

### Cursor

Merge [`cursor/mcp.json`](cursor/mcp.json) into `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project) and set `SPECSTREAM_API_KEY`. Copy the body of `SKILL.md` into a Cursor rule so the agent follows the same playbook.

### Codex CLI

Paste [`codex/config.toml`](codex/config.toml) into `~/.codex/config.toml` and set `SPECSTREAM_API_KEY`. Copy `SKILL.md` to your project's `AGENTS.md` or into `~/.codex/skills/headless-gtm/`.

### Check the connection

```bash
python check_mcp.py                                  # no key: the server answers 401 and names its OAuth sign in
SPECSTREAM_API_KEY=your_key python check_mcp.py      # with a key: initialize, then count your tools
```

## Prompts that work

```text
Find every trucking company in Texas with 10 or more power units that registered in 2026. Start with a ready list,
show me the price before buying, and write the rows to prospects.csv with the source URL of each value.

For each domain in accounts.csv, drop those under domain authority 20, then add the latest funding round and the
AI vendors on their subprocessor list. One source URL per value.

Read the pricing page of each company in competitors.txt and tabulate plan names, seat prices and the enterprise tier.
```

## What it costs

| Tool | Price |
|---|---|
| `find_ready_list`, `compile`, `quote_capacity_work` | free |
| `search_web`, fast tier | $1 per 1,000 calls |
| `read_pages` | $0.80 per 1,000 pages |
| `check_domain_authority` | $0.50 per 1,000 calls of up to 10 domains |
| `get_dora_subprocessors` | $0.05 a company with a published list |
| ready lists | from $15 |
| new finds (`authorize_capacity_work`, after your yes) | 5, 15 or 100 cents a delivered row, plus 5 cents for an email and 15 cents for a phone |

New accounts get $2 of credit with no card, at [specstream.ai/workspace](https://specstream.ai/workspace). Monthly plans turn their full fee into credit: Starter $49, Growth $199, Scale $499, Enterprise from $2,500 a month.

## Tested

Checked on December 4, 2026: both JSON configs parse, the TOML parses, the skill's front matter is valid, and `check_mcp.py` reaches `https://api.specstream.ai/mcp` and gets its `401` with the OAuth resource metadata. No tool was run.

## Read more

* Headless GTM data for agents and pipelines: [specstream.ai/headless-gtm-data-engine](https://specstream.ai/headless-gtm-data-engine)
* MCP server setup for every client: [specstream.ai/docs/mcp](https://specstream.ai/docs/mcp)
* Find a ready dataset by describing it: [specstream.ai/tools/dataset-finder](https://specstream.ai/tools/dataset-finder)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)

## License

MIT
