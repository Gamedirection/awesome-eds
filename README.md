# Awesome EDS

> An independent, open research hub for Ehlers-Danlos syndromes (EDS) and hypermobility spectrum disorders (HSD).

**Discover evidence. Read critically. Contribute responsibly.**

**[Read the Awesome EDS Wiki →](https://github.com/Gamedirection/awesome-eds/wiki)**

This project connects people to scientific literature, clinical references, research data and accessible educational resources. It does not diagnose, prescribe, recommend specific providers or replace medical judgment. It is not affiliated with any medical organization and is not a systematic review.

## Start here

Browse the published [GitHub Wiki](https://github.com/Gamedirection/awesome-eds/wiki). The Markdown files in `wiki/` are its source of truth; the links below open those source files in the repository. Wiki-internal navigation is designed for the published Wiki.

| Audience | Starting page | Purpose |
|---|---|---|
| Researchers | [For Researchers](wiki/For-Researchers.md) | Literature, study methods, datasets and research questions |
| Patients and caregivers | [For Patients](wiki/For-Patients.md) · [Community and Support](wiki/Community-and-Support.md) | Accessible education, reading research and places to connect |
| Doctors and healthcare professionals | [For Doctors](wiki/For-Doctors.md) | Clinical references and subtype-specific research |

Explore the [Wiki home](wiki/Home.md), [research library](wiki/Research-Library.md), [evidence rating guide](wiki/Evidence-Ratings.md), [source concerns](wiki/Source-Concerns.md), [ethics policy](wiki/Ethics-and-Governance.md) and [catalog coverage](wiki/Catalog-Coverage.md).

## What the ratings mean

R0–R5 = relevance to the project, not quality. A–E = provisional editorial appraisal of a specified claim after independent review; U = unassessed; N/A = not an empirical appraisal. Publication status and integrity notices are separate. Indexing does not imply endorsement. The 30 initial entries are discovery records, not independently appraised evidence; none is assigned an A–E rating.

## Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md), the [Code of Conduct](CODE_OF_CONDUCT.md) and the [review policy](docs/REVIEW-PROCESS.md). Use Issues to propose sources, report corrections or raise documented concerns. Never post personal health information. All catalog changes should originate in pull requests to the main repository, not direct public Wiki edits.

## Repository map

```text
awesome-eds/
├── README.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── GOVERNANCE.md
├── LICENSE
├── CONTENT-LICENSE.md
├── CHANGELOG.md
├── data/
│   ├── sources.json             # Canonical source catalog
│   └── sources.csv              # Generated portable export
├── wiki/                       # Wiki pages, sidebar, footer, original diagrams
├── docs/                       # Editorial process, setup and maintenance
├── templates/                  # Review and research question templates
├── tools/                      # Validation, page generation, visual generation
└── .github/                    # Issue templates, PR template, CI
```

## Local validation and deployment

```sh
python tools/build.py
python tools/build.py --check
python tools/check_wiki.py
```

See [SETUP.md](docs/SETUP.md) to publish the native GitHub Wiki. The source repository and Wiki are separate Git repositories. The starter does not deploy automatically or collect health data.

## License

Proposed: MIT for code; CC BY 4.0 for original text, diagrams and project-created metadata. See [CONTENT-LICENSE.md](CONTENT-LICENSE.md) for scope and third-party exceptions. Owners should confirm licensing before publishing.
