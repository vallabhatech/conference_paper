# Continue the ICCNOVA manuscript

Work in vallabhatech/conference_paper. Read conference/RULES_CONSOLIDATED.md through the manifest. Open only changed source extracts. Read paper/main.tex and its included files in paper/sections/, paper/references.bib and paper/experiments/ffpp-c23-pilot/PILOT_METHODS_AND_LIMITATIONS.md. Verify numbers against the named CSVs in the rules. Use svproc, spmpsci and 8–12 pages. Preserve the distinction between seed 42 and the three-seed mean. Last build: 11 pages. Rebuild with bash conference/build.sh, then python3 conference/consolidate.py. CI publishes refreshed artifacts. Review source changes before updating conference/reviewed.sha256.

Source inventory matches the last editorial review.

## Open author checks

- paper/main.tex — Confirm all four authors' full publication names, order, English department and affiliation, and corresponding author against METEOR.
- paper/main.tex — Insert author-approved funding and competing-interests declarations before the references.
- paper/sections/methodology.tex — Supply cache provenance, detector, alignment, normalization and failed-detection policy.
