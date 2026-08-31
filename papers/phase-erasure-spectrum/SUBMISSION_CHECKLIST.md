# Submission checklist: phase-erasure spectrum

This is a release gate, not a claim that the manuscript is ready today.

**Current bounded decision:** `SEEK SPECIALIST REVIEW FIRST`. Semigroup Forum
is the leading journal fit after that review; arXiv or viXra would be archival
distribution, not peer review.

## Blocking items

- [ ] Replace every authorship placeholder with the submitting human
  author’s real name, affiliation (or “Independent researcher”), contact
  address, and optional ORCID.
- [ ] Obtain at least one external specialist review from finite
  transformation semigroups, self-similar groups, or \(p\)-adic dynamics.
- [ ] Ask the reviewer explicitly whether a general theorem already subsumes
  the direct-product filtration, decrement law, or centralizer-gauge bound,
  and whether the exact translation-gauge separation is independently useful.
- [ ] Verify the statements attributed to Araújo–Konieczny, Maddox,
  Grigorchuk–Savchuk, and Ahmed–Savchuk against the cited originals; complete
  journal metadata where available.
- [ ] Resolve every mathematical issue raised in the public audit thread and
  record the disposition in the repository.
- [ ] Run both repository checks from a clean checkout and retain their exact
  output in the release record:
  `python verification/check_phase_fiber.py` and
  `python verification/check_spectrum_recursive.py` and
  `python verification/check_repository.py`.
- [ ] Have the submitting author independently check Theorems 4.1, 5.1, and
  5.2 line by line, including composition order, the translation witness, the
  centralizer decomposition, and the orbit denominator.

## Manuscript and artifact checks

- [ ] Confirm that the title, abstract, theorem numbering, formulas, and
  references agree with the canonical discovery files at the release commit.
- [ ] Keep the status language “candidate preprint pending external
  specialist and priority review” until those reviews are documented.
- [ ] Preserve the explicit statements that the abstract zero-fiber lemma is
  prior art, the full-gauge result is a lower bound rather than a
  classification, and the finite checker is not a proof.
- [ ] Preserve the explicit statement that this is not a Collatz proof or
  disproof and does not rule out property-specific return-map arguments.
- [ ] Convert the manuscript to one finalized PDF only after the Markdown is
  frozen; inspect every rendered page for clipped formulas, broken links,
  missing glyphs, and overflow.
- [ ] Check PDF metadata, embedded fonts, selectable text, page numbering,
  bibliography links, and accessibility tags where the toolchain supports
  them.
- [ ] Confirm that the AI-assistance disclosure satisfies the target venue’s
  current policy and that the human author accepts full responsibility.

## Release, archive, and submission checks

- [ ] Commit the source, checker output, and final PDF to a review branch;
  obtain a clean diff and passing CI before merge.
- [ ] Tag the exact release commit and, if desired, archive that release with
  Zenodo to obtain an immutable DOI.
- [ ] Prepare the governed Zotero archive packet from the exact release
  artifacts; do not bypass collection, duplicate, digest, or read-back gates.
- [ ] Select a venue only after priority review. An archival preprint is not
  peer review; a journal submission should include the source files and
  reproducibility instructions requested by that journal.
- [ ] Re-read the final title, abstract, author list, category, license, and
  replacement policy before pressing Submit. Do not advertise the result as
  accepted, verified, or novel beyond the documented evidence.
