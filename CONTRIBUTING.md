# Contributing to Awesome EDS

Thank you for helping build an independent research index. All contributions must comply with the [Code of Conduct](CODE_OF_CONDUCT.md), [ethical charter](wiki/Ethics-and-Governance.md) and [review process](docs/REVIEW-PROCESS.md).

## What to submit

- A stable DOI, PMID, registry identifier or authoritative public source URL. Provide the publication version, scope/population, study design, topic, relevance rationale and context.
- A correction or integrity notice linked to the exact record and public evidence.
- A research question with search history and ethical considerations, not a request for diagnosis or treatment.
- Accessibility, navigation, tooling or schema improvements.

Do not submit personal health information, unpublished private materials, protected datasets, copied full articles, unverified allegations, advertisements, or diagnostic/treatment requests.

## Opening an issue

Go to [New issue](https://github.com/Gamedirection/awesome-eds/issues/new/choose) and choose a form: site problem, classification suggestion, outdated information, source submission, source concern or correction, research question, community suggestion, maintainer request, or other feedback. You need a free GitHub account. You do not need to know how to code.

## Workflow

1. Open an issue using the appropriate template. Search the existing catalog first.
2. Check the original publication, metadata, DOI/PMID, dates, versions, corrections and notices. Record what was actually checked. Respect licensing.
3. Edit `data/sources.json`. Start empirical entries with `quality: U`, `review_status: indexed_only`, `integrity_status: not_checked` unless verified, and `reviewers: []`. Do not reuse IDs. For nonempirical entries use N/A. See `data/README.md`.
4. Run `python tools/build.py` and `python tools/check_wiki.py`. Regenerate images with `python tools/render_visuals.py` when the catalog count changes (requires Pillow).
5. Open a pull request; disclose AI assistance and relevant interests; include original sources and any limitations. Do not manually modify generated tables.
6. Maintainers verify metadata and accept an unassessed record or route to independent review. Two independent reviewers (with appropriate methods and clinical expertise as needed) must approve an appraisal before an A–E rating.
7. Maintainers merge and publish the Wiki from the same reviewed commit. Preserve corrections and version history.

A contribution may be declined for scope, privacy, copyright, unsupported claims or unresolvable integrity concerns, not for ideological disagreement. Appeals must identify the record, decision and additional evidence.
