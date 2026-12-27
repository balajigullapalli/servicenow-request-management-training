# ServiceNow Request Management training

Four hands-on use cases, easy to expert, that teach catalog and request management in a personal developer instance.

**Open the course as a web page:** https://balajigullapalli.github.io/servicenow-request-management-training/

| Use case | Level | Catalog item |
| --- | --- | --- |
| 1 | Easy | Request Office Stationery |
| 2 | Medium | Request Software Access |
| 3 | Hard | Request Team Equipment |
| 4 | Expert | New Starter Onboarding |

## How to use it

1. Read the start of [step-by-step-guide.md](step-by-step-guide.md) and set up the instance.
2. Try a use case from [use-cases.md](use-cases.md), which holds the requirements, variables and acceptance tests.
3. Open the guide when stuck, or to compare afterwards.

Build the use cases in order, because each one reuses records from the one before.

## Files

- `use-cases.md`: requirements, users, groups, variables, acceptance tests and topic coverage
- `step-by-step-guide.md`: build steps, scripts, troubleshooting and documentation links
- `scripts/`: every script from the guide, by use case
- `index.html`: the web page, built from the two Markdown files by `tools/build_site.py`

The main script logic was checked against mock ServiceNow objects. The flows and click paths have not been run on a live instance.
