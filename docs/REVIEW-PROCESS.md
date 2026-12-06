# Review and release process

1. **Intake:** identify record and exact version, source type, date, DOI/PMID, topic, populations, relevance, and licensing. Search duplicates and linked versions. Reject private health information immediately.
2. **Integrity screening:** consult the publisher version of record, DOI metadata/Crossmark where available, PubMed linked notices, and relevant formal notices. Record date, links and affected claim. If a formal notice exists, add it promptly even before appraisal. Never infer absence of misconduct from absence of a notice.
3. **Index:** use U for empirical sources, N/A for educational resources. Add contextual notes explicitly as author-reported or editorial screening notes. Link related studies, including contradictory results. A title, abstract or AI summary is insufficient for a formal grade.
4. **Appraisal:** two independent reviewers complete `templates/source-assessment.md`. Define the precise claim and outcome, study design, population, methods, results, uncertainty, limitations, conflicts, counter-evidence, relevance and version. Use an appropriate recognized method; use GRADE only for outcome-specific certainty across an evidence body. A–E is project shorthand, not a validated rating.
5. **Decision:** reconcile judgments without averaging scores; if unresolved retain U and document dissent. Clinical interpretation or a safety-sensitive assessment requires a qualified clinician. No diagnostic or treatment recommendations. A factual or ethical concern must be tied to evidence, not identity or political ideology.
6. **Release:** update canonical JSON; validate, regenerate CSV/Markdown and images; document in PR and changelog; require appropriate approvals; publish Wiki from the reviewed commit. No direct public Wiki editing.
7. **Maintenance:** revisit new publication versions, classification changes, formal notices and corrections. Preserve previous decisions in Git history. Review rates and scope as capacity allows. Use issue labels to triage, not assign truth.

## Suggested issue labels

`source-submission`, `metadata`, `appraisal-needed`, `under-review`, `clinical-review-needed`, `integrity-notice`, `correction`, `disputed-claim`, `classification-update`, `research-gap`, `accessibility`, `privacy-urgent`, `duplicate`, `out-of-scope`.

## Gate before claiming peer review

A repository review is not journal peer review. Use "independently appraised by project reviewers" only after documented sign-off. Do not claim a clinical advisory board, professional endorsement, or comprehensive review unless established and verifiable.
