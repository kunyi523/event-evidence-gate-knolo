# Event evidence gate — original synthetic Knowledge Pack

Knolo challenge Lane 3 entry. All observations and clock values are synthetic. No personal data, live feeds, credentials, or private code are included. License: Apache-2.0. AI disclosure: an OpenAI AI assistant authored and tested this example for the human entrant @kunyi523, who authorized its public release and entry. No award or acceptance is claimed.

## What it does

The pack explains how an automated agent can attach an exact observation identity to a freshness decision. It distinguishes event wall time from local receive monotonic time, caps any future-clock tolerance at a receipt-based window, and refuses duplicate renewal and unknown references. It demonstrates why evidence retrieval and code evaluation need separate verification. No orders, transactions, external API calls, or live market data are involved.

## Reproduce locally

Requires Python 3 and Node 22.18 or later. Install the pinned public dependencies with `npm ci --ignore-scripts` (no account or paid service). Then run:

```sh
python3 -m unittest -v test_event_gate
node_modules/.bin/knolo verify skills.v5
node_modules/.bin/knolo receipt verify search.receipt.json --pack skills.v5
node_modules/.bin/knolo receipt cite search.receipt.json --pack skills.v5
```

To rebuild the shareable skills image, create a new temporary publisher directory and copy the supplied SKILL.md to `skills/event-evidence-gate/SKILL.md` and point `knolo-box init` at that skills directory and a separate empty `managed-skills/` directory. Run `knolo-box build` and `knolo-box export --license Apache-2.0` as described in upstream `docs/guides/pack-share-mount.md`. Only the original skills scope was exported. No private-export override was used. `export-report.json` confirms zero findings. Its original export path is historical; the exact exported image is at the repository root. The query from the copied shareable image used a standalone stdio MCP receiver with the declared SHA256 and stateRoot, principal `box:reader`, and the synthetic question `event freshness remaining lifetime decision`. The exported receipt has caller information redacted.

## Verified results

- All 6 synthetic code tests passed, including duplicate renewal, exact expiry, missing identity, unknown/early decision timestamps, and future clock skew.
- Receipt `qr_fbc3fdfea708445d8b55de4f` verified with `integrity: record-and-replay`, `decision: allow`.
- Flipping a byte in a copied image caused `receipt verify` to fail with exit code 1.
- SHA-256: `5a0abfd4840227663566be813d69a8932e4111c0a5ea6e0923e53ccf690f4cd9`
- stateRoot: `sha256-3d19d61b1bc98cf9dc3c631bf11332740c91041842bc1ffdf41728c40cd0e64b`

This is a bounded, in-memory educational fixture, not production monitoring or a claim of profitable trading. A receipt checks integrity and replay, not the truth of the underlying physical observations.
