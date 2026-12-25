---
name: event-evidence-gate
description: Verify an event freshness decision with explicit clocks and identity, before using it in automation.
---

# Event evidence gate

Use independent receive timestamps for a stream of observations. A timestamp saying when a sensor event occurred and a local timestamp saying when it was obtained are not interchangeable. Use millisecond units throughout this example. The numbers are a synthetic teaching policy, not a production threshold.

## Compute freshness conservatively

Let `age_at_receive = received_wall - event_wall`. Reject values at or above the declared freshness window, and reject any future value that exceeds the declared clock-skew tolerance. The remaining lifetime is `max_age - max(0, age_at_receive)`. Compute expiry by adding that remaining lifetime to the recorded receive monotonic clock, not a subsequent processing timestamp. A decision is eligible only if its monotonic time lies in `[received_mono, expiry)`.

Example: for a 2,000 ms window, a record received 100 ms after its event expires 1,900 ms after receipt. A sensor timestamp 50 ms ahead of a receiver must not give the observation an extra 50 ms of lifetime. The monotonic interval cannot survive a process or clock-domain restart without a fresh epoch.

## Bind exact identity

The reasoning agent must name the specific source, subject and unique observation ID. A duplicate of a previously accepted identity cannot renew it. Reject observations with missing identity components or future timestamps outside tolerance before updating accepted records. Declare a source-specific identity contract before deployment; the demonstration assumes IDs uniquely identify source events within a run. If the source does not provide IDs, include stable event time in a deterministic composite identifier and document its collision semantics.

## Keep policy and evidence separate

Run the decision gate in deterministic code; use this knowledge pack to explain the decision. A successful portable receipt verifies the integrity and replay of the retrieved rule, not the truth of a real-world sensor, the accuracy of its timestamps, or any external outcome. If evidence cannot be bound, abstain instead of fabricating a timestamp or claiming a decision is verified. The small model accompanying this pack uses only synthetic events; it has no network, no credentials, no actuator, and no production integration. It is not a complete high-volume retention or recovery design.
