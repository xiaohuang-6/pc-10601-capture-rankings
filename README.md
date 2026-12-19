# PC-10601. Geometry relaxation and trap depth rankings

For steady, capture-dominated cycling between two charge states and m slow geometry basins, a common change of geometry speed can reverse the ordering of apparent capture coefficients at most 2m−2 times. This is sharp even with a common normal-branch Marcus law for the measured carrier and reversible reset dynamics. A two-basin example with different reset frequencies has ordered depth and local rates at every site, yet exhibits two reversals.

See [proof.md](proof.md) for the model, exact ordering criteria, constructive proof and physical limitations. This is partial theoretical progress. Material-specific prediction needs additional inputs.

Run **python3 verify.py** with Python 3.9 or later and assertions enabled. The standard-library script rigorously checks the two-basin signs and independently checks examples with 2 through 7 basins for the unrestricted local-rate model. The common-Marcus sharpness proof in Section 5 is analytic.

## Reproduction and provenance

Run `sh verify.sh` in this directory. The recorded output is in [check_output.txt](check_output.txt). The derivation is in [proof.md](proof.md) and the research summary in [log.md](log.md).

[Timestamped research trajectory](trace/events.jsonl) includes the recoverable research tool calls, their outputs and final verification. Each row is one pair. Timestamps are in UTC. Some earlier batch commands cover several problems. Earlier screening results need not be part of the proof. Event names beginning with C refer to Codex, A to Antigravity. The last row records a fresh run of the packaged check. Failed attempts are retained where logged. The source harness may have truncated output. External works may be represented by their locators. Private conversation, internal reasoning, unrelated operations, local identifiers and access details are excluded or redacted. Historical commands depend on session state and should not be executed.

Original text and data are offered under CC BY 4.0 and original code under Apache-2.0. External sources remain subject to their own terms.
