# AFF_MRT v1.0 · Technical Report R2

dinastand · Independent Researcher, IHATOV Research Lab, Japan · 14 December 2026

## What to open

Read AFF_MRT_Technical_Report_R2.pdf for the fixed layout, figures and linked references. The Markdown edition carries the same argument with text equivalents of the figures. The version label v1.0 refers to the project baseline. R2 identifies the report revision.

## Verify the package offline

1. Extract the entire ZIP into an empty directory. Keep the filenames and original bytes unchanged.
2. From the directory containing check.py, use Python 3.10 or later with assertions enabled. No additional packages or network access are required.

```sh
python check.py
```

3. Compare the console output with results.txt. The final line ends with “All extract checks passed.” A digest mismatch may indicate a different edition or an altered copy. Verify that the files came from the same package before interpreting any count. Do not repair a mismatch by rewriting the digest list.

SHA256SUMS covers the seven other top-level files. MANUSCRIPT.sha256 identifies the exact PDF. The nine data files under data/ are covered by data.sha256. These lists check internal consistency. A trusted copy of the package digest is needed to check the archive against an external reference.

The checker reads saved outputs and verifies selected relationships. It does not execute the original research workflow. In particular, a match does not establish the origin of the data, end-to-end delivery, correctness of a proof, or independent replication.

## Extract definitions

- D10.json retains each expected class and the classification of the earlier Python implementation, in that order.
- D11.csv is the complete word set. Read the seven M columns as four-character strings ordered O0, O1, O2, O3. The extraction filled an absent entry in the original sparse change map with 0000. The checker reconstructs every count in Table 2 and tests prefix coverage. It does not run the model. A word that stops on its first operation remains in the denominator.
- D16.json omits the input wire text but retains its digest, old Python and Node results and the decoded Node times. D17.json contains the family, SHA-256 of the original UTF-8 serialized input and full recorded targets and outputs. The duplicate count relies on these digests. It was also checked directly on the private raw inputs. boundary.json lists ID, time, deadline, limit, index and expected reason. Token strings retain their original spelling. The independent rational check applies only to these 20 rows.
- flow.json contains the clean event frames and their source ranges. The content uses hexadecimal UTF-8 bytes. Intervals are zero-based, half-open and include the line feed in each review passage. For each negative run, the retained fields include the rejected event, the position and aggregate counts. Checks appear in the order transport, route, trial reservation, controller. Numbers for the database refer to durable effects. The negative extract omits full call prefixes. The archived D18 harness checked those prefixes against the expected first 15 calls.
- recovery.json contains seven original call lists and the audit observations on their five copied branches. Each pair is chronological. A mock sink digest covers the compact JSON serialization of each call followed by a line feed. new_id.json records initialization of an empty state only. X04.json is the separate two-read follow-up.
- The original evidence was read from a frozen private archive. D10 and D11 were taken from its earlier embedded archive. D16 through X04 were read from stored results. The exchange and its timing remain documentary claims. Private transcripts, runtime credentials, sharing links, live identifiers and the implementation archive are excluded.
- The extract checker does not authenticate the author, rerun external operations, verify scientific output or establish independent replication.


## Interpreting the cases

- Input labels and distinct input digests are different denominators. For D11 the suffixes of each minimal prefix account for many repeated contrasts.
- Position 16 in the schedule corresponds to index 15 in the event stream. The declared key is M-02-R>01. In the substituted case, bytes [57, 80) from M-02-R replace [16, 57). The checker extracts both slices.
- X04 follows the first recovery. Its current_decision field is an analysis result. The stored decision remains in original_stop. The untested commit-to-anchor prediction in Section 11 has no observation row.
- The private D20 hashes in Appendix A.3 identify historical artifacts. They are not checksums for this report or for the reader package.

## Suggested citation

dinastand (2026). AFF_MRT v1.0 — Foundational integration of a human-governed multi-agent research workflow. Technical Report R2. IHATOV Research Lab, Japan.

## Reuse

© 2026 dinastand. The report (PDF and Markdown), its figures, this guide and the nine data extracts are available under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) to the extent that rights apply. Credit dinastand, link the license and identify changes. This notice does not license third-party material or the private implementation.

The MIT License below applies to check.py. It is also included in the script.

MIT License

Copyright (c) 2026 dinastand

Permission is hereby granted, free of charge, to any person obtaining a
copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to permit
persons to whom the Software is furnished to do so, subject to the
following conditions:

The above copyright notice and this permission notice shall be included
in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN
NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE
USE OR OTHER DEALINGS IN THE SOFTWARE.
