# Foursquare MCP Fork Notes

**Checked:** 2026-12-31, at upstream commit `5a29ba3`

## Status: not forked yet

| | |
|---|---|
| Original | [foursquare/foursquare-places-mcp](https://github.com/foursquare/foursquare-places-mcp) |
| Planned fork | `Wozm-tech/wozm-foursquare-places-mcp` (**does not exist yet**) |
| License | Apache-2.0 |
| Suitable? | For internal experiments, after the fixes below. Not as part of WOZM's data pipeline |

**Exact blocker:** the tool that did this work can use the GitHub API only on repositories it has been given with push access. Foursquare's repository cannot be given that way (`you need push access to foursquare/foursquare-places-mcp`), and GitHub creates a fork by a request against the original repository. No substitute repository was created, because a copy would not be a real fork.

**To create it (one minute, by an owner of the Wozm-tech organization):**

1. Open [github.com/foursquare/foursquare-places-mcp/fork](https://github.com/foursquare/foursquare-places-mcp/fork).
2. Set the owner to `Wozm-tech` and the name to `wozm-foursquare-places-mcp`.
3. Create the fork. GitHub then shows "forked from foursquare/foursquare-places-mcp".

Then keep WOZM changes off `main`:

```bash
git clone https://github.com/Wozm-tech/wozm-foursquare-places-mcp
cd wozm-foursquare-places-mcp
git remote add upstream https://github.com/foursquare/foursquare-places-mcp
git checkout -b wozm/main
```

## What it does

It is one 108-line Python file that lets an AI assistant such as Claude Desktop call the Places API. It has five tools:

| Tool | Calls |
|---|---|
| `search_near` | Search by place name, 5 results |
| `search_near_point` | Search by coordinates and radius, 5 results |
| `place_snap` | Geotagging candidates, 1 result |
| `place_details` | Details with 13 fields, most of them Premium, so each call is billed at the Premium rate |
| `get_location` | Guesses a location from the IP address of the computer running it |

## What it does not do

- It contains no places. It is not the Open Source dataset and cannot import it.
- No storage, batch export, pagination, category filter or Chinese handling.
- It does not remove the API's price or its ban on caching.

## Review findings

| Finding | Evidence | Effect |
|---|---|---|
| Does not start on a fresh dependency install | `mcp[cli]>=1.2.0` has no upper limit. With mcp 2.4.1 it stops with `ModuleNotFoundError: No module named 'mcp.server.fastmcp'`. With mcp 1.30.0 it starts and lists five tools | Pin `mcp<2` or migrate |
| Sends an old API version | Code sends `2025-02-05`. The current reference allows only `2025-06-17` | May be rejected. Not tested without a key |
| Hides every error | All failures return the text `null`. Confirmed by running it with no API access | A bad key looks like "no results" |
| Known vulnerabilities in locked packages | `pip-audit` on `uv.lock`: 29 advisories in 10 of 34 packages, including mcp 1.2.0, starlette, urllib3 and requests | Update the lock file. Many may not be reachable in a local tool |
| Place ID goes into the URL unchecked | `f"/places/{id}"` | Validate as 24 hex characters |
| Location lookup uses a third party | The `geocoder` package | Remove. Wrong for a server and a privacy concern |
| Old documentation | README says Python 3.10+, the project requires 3.13+. It also points to a different repository name | Fix in the fork |
| Quiet project | Three commits, the last in April 2025 | Expect to maintain it ourselves |

No API key is committed. The key is read from the environment.

## How WOZM could use it

Internally: ask an assistant to look up a place while reviewing a listing. It should not feed the public site or write to the database.

## Credentials

A Foursquare **service key** from the developer console, in the environment variable `FOURSQUARE_SERVICE_TOKEN`. Never commit it. Keep `claude_desktop_config.json` with a real key out of Git.

## Changes for WOZM, on `wozm/main`

1. Pin `mcp<2`, refresh the lock file, send version `2025-06-17`.
2. Return real errors, with the key left out.
3. Add `fsq_category_ids`, `limit` and `fields` options. Default to Pro fields and make Premium an explicit choice.
4. Check place IDs and remove `get_location`.
5. Mark every halal-related result as an unverified lead.
6. Keep `LICENSE`, and state the changes as Apache-2.0 requires.
