# Zotero archive staging status

This directory is a source-side staging area for AI-MATH-0001. It is not a
Zotero export, a mutation plan, an approval, or evidence that any listed item
has been imported.

## Current gate: HOLD

All Zotero collection, item, note, attachment, tag, and membership mutations
remain on **HOLD**. No project collection key or approved destination is
asserted in this repository. The portfolio archive root is never a write
destination, and this project must not infer or create a child collection from
its name alone.

`BIBLIOGRAPHY.bib` is a reviewed metadata candidate list. It intentionally
contains no Zotero item keys, collection keys, citation-key assignments, or
approval identifiers. Existing Zotero items must be found by a fresh read-only
inventory and reused rather than duplicated.

## Required project packet

Before any write, the single governed archive lane must build and validate a
`PROJECT_PACKET` against its current `project-packet.schema.json`. The packet
must bind:

1. the stable project identity and canonical GitHub repository;
2. an immutable source commit and the digests of every proposed artifact;
3. the exact destination state, name, parent, and collection tree from a fresh
   read-only Zotero inventory;
4. exact item, child-note, attachment, tag, membership, citation-key, and
   object-version counts;
5. duplicate, provenance, maturity, and storage-rights decisions;
6. one legitimate canary source with a justified link-only, snapshot, or
   lawful stored-file policy; and
7. every unresolved approval or halt condition.

The packet must not guess a collection key, claim that a collection exists,
or treat this BibTeX file as proof of Zotero state.

## Gate sequence

The governed sequence is:

```text
read-only PROJECT_PACKET
  -> GATE_REPORT plus canonical mutation-plan digest
  -> auditor approval bound to that exact digest, destination, versions,
     mutation cap, and expiration
  -> execution by the single Zotero sub-auditor
  -> independent exact-key read-back
  -> dated VERIFICATION_MANIFEST
```

Any change to the plan, destination, inventory, server identity, source
commit, artifact bytes, or Zotero object version invalidates approval and
returns the work to the planning gate. Execution must fail closed, use exact
keys and versions, preserve unrelated collection memberships, avoid batches
larger than ten, and stop on duplicate names, rights uncertainty, count drift,
partial writes, digest mismatch, or failed read-back.

Until the archive lane returns a passing gate report and an unexpired approval
for the exact plan digest, the only authorized use of this directory is
read-only review and packet preparation.
