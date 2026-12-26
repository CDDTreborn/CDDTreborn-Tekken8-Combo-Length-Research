# Data dictionary and coding rules

## Community routes
One row per candidate edited sequence, not per hit or per match. Rows B01–B31 were assigned after coarse visual segmentation. Some clips contain multiple routes; some routes cross a file boundary. This is a frozen manually annotated inventory, not automatic move recognition.

- `route_id`: stable research identifier.
- `source_clip`: source file number(s), not a public video ID.
- `first_visible_multi_hit_sample_s`: timestamp of the earliest selected sample with a multi-hit counter. It can omit a launcher or early hit.
- `last_damage_change_sample_s`: first selected sample with final observed counter. Not animation recovery or defender control.
- `duration_span_s_approx`: difference of these endpoints. B04 starts in 11916 and ends in 11917; add 81.75 seconds to the latter endpoint. B17 and B23 finish by the listed local endpoint in their first file; continuation of their ending poses into the next file was checked, not added as new combo duration.
- `final_observed_hits`, `final_observed_damage`: screen values, potentially incomplete for censored footage. Damage may be training-mode specific.
- `stage_visual_description`: visual descriptor; not necessarily the exact stage name or definitive stage-gimmick type.
- `heat_evidence`: mutually exclusive **observational** classification; priority to visible mid-route activation, then observed apparent expenditure, then other categories. These are not experimentally assigned conditions.
  - activation: visible Heat Burst-like activation during route (later expenditures may also occur).
  - spent: gauge appears consumed; subtype not necessarily identifiable. May enter in Heat.
  - apparent: active-looking gauge or change, action not independently classified.
  - unspent: gauge appears available and unused in the observed span; prior Heat-derived resources and preceding events not independently excluded.
  - depleted: gauge appears depleted at entry; no fresh use observed; not equivalent to no-Heat match.
  - unknown/unclear: insufficient HUD/visual evidence.
- `boundary_status`: observed end / joined end = duration eligible; left/right censored = exclude from summary; edited fragment = exclude. An observed end does not establish the exact first hit or defender recovery.
- `observations`: manual annotations, including uncertain move interpretations and documented corrections.

## Heat close-ups
A1–A8. Visual camera transition first seen at a 0.1-second nominal grid, to first wider gameplay sample. Difference is not measured game freeze, startup, recovery or marginal combo time. B31 can contribute a local event while remaining excluded from full-route statistics.

## Interaction intervals
I01–I08. From sampled counter hit N to the next recorded hit, with a visible mechanical interaction between them. Intervals include transitions, motion and attacks; do not isolate the event's causal overhead. I08 is a dash-like candidate, not a confirmed Heat Dash. Seven other rows are the selected stage/Burst comparison. No double-counting of overlapping intervals within an individual route is claimed beyond the selected disjoint intervals.

## Source manifest
Each row names a source file, byte length, SHA-256, stream frame count, duration and rate as read by ffprobe. A hash identifies bytes; it does not prove authorship or provenance.

## Future controlled trials
The header-only template captures matched-pair IDs, patch, starter, exact notation, resources, stage and axis, counts for distinct mechanical events, three frame endpoints, defensive escape checks and confidence. Blank values mean unknown/unmeasured, not zero. Maintain separate data for showcase, practical laboratory, and actual match samples. Record any failed trial without silently discarding it.
