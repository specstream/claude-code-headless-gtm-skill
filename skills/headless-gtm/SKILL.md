---
name: headless-gtm
description: Prospecting and enrichment from the live web through SpecStream's MCP server or API. Use when the user asks for a list of companies or people that meet conditions, wants accounts enriched (funding, pricing, vendors, hiring, permits, licenses, filings), wants a signal watched over time, or wants a CSV of prospects with a source URL on every value.
---

# Headless GTM with SpecStream

SpecStream finds data on the live web and returns rows with a source URL and read time on every value. Work through its MCP tools when the `specstream` server is connected; otherwise use the REST API with `SPECSTREAM_API_KEY`.

## Pick the cheapest route that answers

1. **A list of companies or records** (trucking firms in Texas, new liquor licenses, FDA clearances, OSHA citations, funded startups): call `find_ready_list` first. A ready list costs less than a new find and is delivered at once. Show the user the list's title, rows and price before buying.
2. **One fact per account** (latest funding, a launch, a hire): `search_web` with the fast tier, $1 per 1,000 calls. Cite the source URL it returns.
3. **What a named page says** (pricing, security, careers): `read_pages` on up to 20 URLs, $0.80 per 1,000 pages. Pass a question so only the answering passages come back.
4. **Which AI and cloud vendors an account uses**: `get_dora_subprocessors` reads the company's own published subprocessor list, $0.05 a company, nothing when it publishes none.
5. **Filter out dead or parked domains first**: `check_domain_authority`, $0.50 per 1,000 calls of up to 10 domains. Drop rows under 20 before any paid step.
6. **A new list that no ready list covers** (every company that meets several conditions, with contacts): `compile` the request, show the user the reading, then `quote_capacity_work`.

## Spending rules

* Reading, compiling and quoting cost nothing. Only `authorize_capacity_work` and a list purchase spend.
* Never call `authorize_capacity_work` until the user has approved the quote's maximum in this conversation. Pass that maximum as `confirm_max_cents`, and a stable request key so a retry never buys twice.
* A balance, a plan or a schedule is never permission to spend.
* Rows are charged when delivered: 5, 15 or 100 cents a row by what each row needs, plus 5 cents for a person's email and 15 cents for a phone. Duplicates and rows the user already owns are free.

## Output

* Write prospects to a CSV with one column per fact and a `source_url` column beside each value that came from the web.
* State a fact only after reading its source. When no page states it, leave the cell empty and say so; never fill it from memory.
* Put rows that miss a condition in a separate note, not in the list.

## Without MCP

```bash
curl -s -X POST https://api.specstream.ai/v1/web-search \
  -H "Authorization: Bearer $SPECSTREAM_API_KEY" -H "Content-Type: application/json" \
  -d '{"q": "Acme Robotics funding round 2026", "speed": "fast", "num": 5}'

curl -s -X POST https://api.specstream.ai/v1/extract \
  -H "Authorization: Bearer $SPECSTREAM_API_KEY" -H "Content-Type: application/json" \
  -d '{"urls": ["https://acme.com/pricing"], "query": "plans and prices", "max_chars": 3000}'

curl -s "https://api.specstream.ai/v1/data/lists/search?family=carriers&q=texas&limit=5"
```

The list catalog search needs no key. Reference for every route: https://specstream.ai/agents.md
