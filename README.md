# Tekken 8 Combo Length Research
### Preliminary empirical report · v0.1 · December 25, 2026

**Research initiative: CDDT Reborn**  
**Status: exploratory, open to correction; not peer-reviewed**  
**Target game version: 3.03.06. Footage: November 2026 community showcase; individual recording versions unconfirmed.**

## Executive summary

Would removing or weakening Heat actually reduce excessive combo duration to the degree players expect, or would other extension mechanics preserve many of the same long routes?

This investigation grew out of a community disagreement over Heat's role in combo length. The initial working hypothesis was that Heat contributes to the problem but that multiple other mechanics, especially stage interactions, can produce long combinations independently. That hypothesis is disclosed to make potential confirmation bias visible. The purpose is to test both positions rather than vindicate the author.

**Preliminary observation:** 31 candidate segments were catalogued from six community extreme-combo videos; 26 had usable observed duration spans. One Jin route lasted approximately 20.25 seconds with no apparent Heat activation or expenditure in its observed span. Eight sampled Heat Burst camera close-ups averaged 0.49 seconds. Five selected stage-transition inter-hit intervals measured 2.50–3.50 seconds.

**Interpretation:** The evidence warrants studying cumulative extension mechanics rather than assuming that Heat removal alone would resolve excessive combo length. It supports the *possibility* of long routes without fresh Heat use. It does not establish that Heat is a minor contributor, that environmental mechanics dominate the average, or that a Heat nerf would have little effect. The causal ranking and average impact remain undetermined.

| Research item | Current status |
|---|---|
| Source footage inventory | 6 clips, 30,415 recorded video frames, 506.917 s |
| Route annotation | 31 records; 26 observed spans, 5 exclusions |
| Heat Burst visual close-up timing | 8 samples, 5 attackers |
| Stage/Burst inter-hit comparison | 7 selected intervals, plus 1 uncertain dash-like candidate |
| Independent annotation | Not yet performed |
| Matched Heat/no-Heat experiments | Not yet performed |
| Current-patch route replication | Not yet performed |
| Representative practical/ranked sample | Not yet collected |

## 1. Research question and testable alternatives

- **H1 — Heat-dominant explanation:** Removing Heat-related options would substantially shorten common routes, after players choose replacement routes.
- **H2 — cumulative extension explanation:** Stage geometry, stage gimmicks, wall re-splats, Tornado, bound-like reactions and other systems would still permit materially long routes; targeting Heat alone would not adequately address the length issue.
- **H3 — interaction explanation:** Heat causes the largest increases principally when it combines with other extension mechanics. Either mechanic alone may be less problematic than their interaction.
- **H4 — perception explanation:** Cinematic delays or time without defender agency, rather than hit count alone, contribute substantially to perceived combo length.

These explanations can coexist. They require different measurements. "Major factor" needs a defined threshold and an estimation target: mean practical combo duration, upper-tail duration, defender lockout, or something else. No threshold was chosen before this exploratory analysis. Before the next phase, report results at multiple proposed thresholds (e.g., 10%, 20%, 30% reduction and absolute seconds), agree on meaningful gameplay thresholds, and avoid selecting a cutoff to favor a conclusion.

Scope: combo length and mechanical extension. Heat's effects on turn-taking, armor, chip, health recovery, neutral, and general balance are separate questions. We do not infer that Heat is healthy or unhealthy overall.

## 2. Evidence sources and patch context

The primary quantitative dataset is contributor-supplied footage from a community project emphasizing unusually long combos, not an unbiased sample of ranked play or bread-and-butter routes. Earlier Roger Jr. guide footage served as a pilot to establish visual timing techniques; it was not included in the quantitative showcase dataset because a complete comparable event register was not preserved.

The latest official update identified on December 25 was **3.03.06** ([S1](docs/SOURCES.md)), dated December 17. The November release 3.03.01 included Roger Jr. and behavioral fixes ([S2](docs/SOURCES.md)). Individual showcase recording patches are unknown. We cannot assert that the observed routes are reproducible unchanged on 3.03.06.

Official descriptions distinguish Heat Burst activation, Heat Engager, Heat Dash, Heat Smash and enhanced character properties during Heat ([S3](docs/SOURCES.md)). The developers also identified excessive combo extension from combined Burst/Dash usage during pre-release beta testing ([S4](docs/SOURCES.md)). This is relevant competing evidence and supports directly testing Heat's role; historical patch commentary does not measure present-day impact.

Full source register and provenance limits: [docs/SOURCES.md](docs/SOURCES.md). Original source filenames, frame counts, resolution, durations and SHA-256 fingerprints: [data/source_manifest.csv](data/source_manifest.csv).

## 3. What was done: observational methodology

### 3.1 Acquisition and segmentation

1. Six supplied MP4 clips (11916–11921) were inspected for video format and nominal frame rate. Streams were 1280×720, 60 fps; total frame count 30,415.
2. FFmpeg extracted a scaled scene frame every 120 recorded frames (approximately two seconds). Contact sheets revealed character changes, HUD resets, distinct attack sequences and suspected cuts.
3. A manual route-window list was created, including padded time around each candidate. Attack-side HUD selection was recorded.
4. Detailed sheets sampled every 15 recorded frames (approximately 0.25 seconds), displaying combo counters and Heat gauge. The analyst visually classified attacker, defender, endpoint damage/hits, environmental events and Heat evidence.
5. Beginning and ending samples were cross-checked. Three cross-file continuity cases were checked by visible HUD/pose continuity. One brief edited insert and four censored routes were excluded from duration summaries.
6. Eight Heat Burst camera windows were sampled every six recorded frames (approximately 0.10 seconds). First close-camera and first wider-camera samples were annotated.
7. Seven selected stage/Burst inter-hit intervals were annotated, together with one uncertain dash-like event. These are illustrative, not a systematic census of every event in the footage.
8. Recorded annotations were assembled into a CSV, differences calculated and descriptive comparisons generated. This release adds reproducible arithmetic checks and a source manifest. No automated game-state inference or engine instrumentation was performed.

Original extraction scripts (adapted only for relative paths and basic error handling) are in [scripts/](scripts/). Human choices remain auditable through the route IDs, timestamps and source manifest. No second reviewer has independently checked the annotation.

### 3.2 Metrics and definitions

| Metric | Operational definition in this release | What it does NOT measure |
|---|---|---|
| Observed combo span | Earliest selected multi-hit counter to final observed damage change | Complete first-hit-to-control interval; exact engine frames |
| Heat Burst camera close-up | First sampled close camera until first sampled wider camera | Full startup/recovery, hitstop, freeze, or extra time versus route without Burst |
| Mechanical inter-hit interval | Previous registered hit to next registered hit with intervening event | Isolated causal overhead of gimmick or Heat |
| Hit/damage count | Final visible HUD count and damage | Damage optimization across modes or ability to escape |
| Heat evidence | Visible activation, expenditure, apparent involvement, unspent, depleted, unknown | Randomized or experimentally verified Heat/no-Heat status |

For video rate f and two frame indexes n0, n1, nominal elapsed time is (n1 − n0)/f. For variable-rate or edited footage use presentation timestamps instead. The 0.25 s route/event grid and 0.10 s camera grid imply coarse boundary uncertainty: transitions may lie between samples; two boundaries can introduce one grid step of interval uncertainty under ideal regular sampling, conservatively up to two steps when annotator ambiguity is included. Seeking, edits, duplicate frames and HUD delay can add further error.

We did not yet count exact freeze frames or measure total loss of defender control. Clip timestamps measure wall-clock footage time and not necessarily engine simulation ticks or in-game countdown time.

### 3.3 Boundary and evidence coding

| Status | Records | Included? |
|---|---:|---|
| Observed end | 23 | Yes |
| Joined end | 3 | Yes |
| Left censored | 2 | No |
| Right censored | 2 | No |
| Edited fragment | 1 | No |

Heat classes are mutually exclusive descriptive labels. A route with activation may also include later expenditure. An active-looking gauge is not sufficient to identify Dash/Smash; an unspent gauge is not proof of a completely Heat-free character state or that all previous actions were Heat independent. Previously depleted Heat is separate from unspent Heat. For coding definitions see [docs/DATA_DICTIONARY.md](docs/DATA_DICTIONARY.md).

## 4. Results

### 4.1 Showcase route durations

| Visible Heat classification | Eligible n | Mean (s) | Median (s) | Range (s) |
|---|---:|---:|---:|---:|
| Mid-route activation | 7 | 15.71 | 15.75 | 9.00–24.00 |
| Apparent expenditure | 5 | 16.60 | 17.25 | 9.25–24.75 |
| Apparent involvement | 9 | 13.39 | 13.50 | 7.00–22.50 |
| Apparently unspent | 3 | 12.83 | 11.75 | 6.50–20.25 |
| Previously depleted | 1 | 10.00 | 10.00 | 10.00 |
| Unknown | 1 | 8.00 | 8.00 | 8.00 |

The activation/expenditure groups are longer on average than the unspent group within this selected footage; this is consistent with Heat contributing to long combos. It is equally possible that longer planned routes tend to use more resources, more stage mechanics, different characters, different starters or cinematic finishers. Group means are **not** estimates of time saved by removing Heat. The unspent group contains only three routes.

[All 31 route records](data/community_routes.csv) · [Recomputed statistics](data/recomputed_summary.md)

### 4.2 Heat Burst close-up duration

| Attacker | Observations | Visual interval |
|---|---:|---:|
| Alisa | 3 | 0.40–0.50 s |
| Hwoarang | 1 | 0.50 s |
| Lars | 1 | 0.50 s |
| Bryan | 1 | 0.50 s |
| Lili | 2 | 0.50 s |
| Total | 8 | Mean 0.4875 s (~0.49 s), median 0.50 s |

Seven samples were 0.50 s on the grid and one was 0.40 s. The observed visual close-ups appear consistent across these five characters. This is not a universal roster-wide animation measurement or proof that Heat adds only half a second to a combo. Heat may also enable a move, follow-up, launch, carry, wall transition, or altered character resource whose downstream duration is much larger than the direct animation.

[Event-level timestamps](data/heat_burst_closeups.csv)

### 4.3 Stage and Heat interaction intervals

| Event | Route | Prior→next hit | Observed interval |
|---|---|---|---:|
| Wall break | B01 Bryan | 18→19 | 3.00 s |
| Balcony drop | B01 Bryan | 25→26 | 3.50 s |
| Wall break | B07 Jin | 10→11 | 2.50 s |
| Balcony drop | B07 Jin | 19→20 | 3.00 s |
| Floor break | B18 Alisa | 3→4 | 3.25 s |
| Heat Burst | B02 Alisa | 10→11 | 2.00 s |
| Heat Burst | B18 Alisa | 6→7 | 1.75 s |
| Dash-like Heat expenditure candidate | B01 Bryan | 26→27 | 1.00 s (unconfirmed subtype) |

All five measured stage intervals exceed the two Heat Burst intervals in this selected comparison. These are unequal, small, non-random event samples. Stage and Heat intervals include both mechanics and movement/attacks. No wall-blast or Rage Art standalone interval distribution, confirmed Heat Dash duration distribution, or Tornado/bound duration distribution has been established. A valid causal comparison will need matched routes, not subtraction of these time intervals.

[Interaction timing ledger](data/interaction_intervals.csv)

### 4.4 Three audit cases

**B07 — Jin versus Kuma, 11918, 32.00–52.25 s.** 28 hits, 143 damage, observed span 20.25 seconds. Visually identified glass wall break, balcony drop, lower wall interactions and Tornado late in the route; Heat gauge apparently unspent. The two selected stage intervals total 5.50 seconds of the observed span (27.2%). This is the strongest candidate for long Heat-unspent routing in the sample. It requires confirmation of starter, earlier Heat-derived resources and technical reproduction with Heat unavailable before it is treated as Heat-independent.

**B01 — Bryan versus Kuma, 11916, 7.00–31.75 s.** 42 hits, 189 damage, 24.75 seconds. Tornado label, wall break, balcony drop, then late Heat expenditure and wall chain. The two stage intervals total 6.50 seconds (26.3% of observed span). Twenty-five hits were visible before the late expenditure. Heat was active at entry; those 25 hits are not established as Heat-free. Gauge consumption around 27 seconds was dash-like but move subtype remains uncertain.

**B18 — Alisa versus Kuma, 11920, 2.75–15.25 s.** 14 hits, 70 damage, 12.50 seconds. Floor break interval 3.25 seconds; Burst interval 1.75 seconds; additional wall interactions. This is a useful within-route timing comparison, not a causal matched experiment.

The observed stage intervals are part of, not additions to, total duration; the percentages are shares occupied by selected inter-hit intervals, not percentages of duration that would be eliminated by disabling the mechanics.

## 5. Observed extension branches and open compatibility questions

The following diagram simplifies observed routes. It omits ordinary filler attacks and is not a universal legal route tree. "Observed" means the sequence is identifiable in supplied footage; compatibility in every state, exact move notation and current-version reproduction remain unverified.

```mermaid
flowchart TD
    A["Starter / observed juggle"] --> B["Apparently unspent Heat: B07 Jin"]
    A --> C["Heat activates mid-route: B18 Alisa"]
    A --> D["Heat already active: B01 Bryan"]
    B --> E["Wall break → balcony drop"]
    E --> F["Lower wall → Tornado / ender"]
    F --> G["28 hits · 20.25 s"]
    C --> H["Floor break → Heat Burst"]
    H --> I["Follow-up → wall chain"]
    I --> J["14 hits · 12.50 s"]
    D --> K["Tornado → wall break → balcony drop"]
    K --> L["Heat expenditure → lower wall chain"]
    L --> M["42 hits · 24.75 s"]
    classDef observed fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef heat fill:#ffedd5,stroke:#c2410c,color:#7c2d12
    class B,E,F,G observed
    class C,D,H,I,J,K,L,M heat
```

Additional observed ordering: B04 Hwoarang glass break → Burst → balcony → cinematic Rage Art finisher candidate; B27 Bryan environmental eruption → Burst → follow-ups. These establish candidate sequence co-occurrence, not independent guarantees.

A universal tree requires a state vector: aerial/grounded/wall posture, remaining Tornado/other extension permissions, wall hit or re-splat state, available stage gimmicks and position/axis, Heat state and gauge, Rage state, character resources and opponent recovery options. A transition is legal only if the relevant prerequisite and current patch are confirmed. Do not assign a universal wall-hit cap or assume a stage break resets a bound/Tornado permission without testing.

| Question | Status |
|---|---|
| Can multiple stage transitions and Tornado occur in one observed span without apparent fresh Heat use? | Observed candidate: B07 |
| Can stage transitions precede or follow Heat activation/expenditure? | Observed candidates: B01, B04, B18, B21, B27 |
| Can a Rage Art cinematic coexist with other extensions? | Candidate showcase routes B04, B19, B22, B23; isolate separately |
| Exact wall-splat limits, re-splat caps, changes after stage transition | Unverified |
| Whether bound-like states and Tornado share permissions or reset on particular stage events | Unverified |
| Exact Heat Dash, Smash and character-specific extension compatibility | Unverified |
| Maximum possible vs likely practical sequences across roster | Unverified |

We should maintain the eventual universal tree as a versioned state graph, with each directed edge marked **reproduced on target patch**, **observed on uncertain patch**, **theoretical**, or **disproved under specified conditions**. Count mechanics as distinct state transitions, not just animation labels.

## 6. Threats to validity and competing explanations

1. **Selection bias:** the community project deliberately showcases long sequences; the footage cannot estimate the mean or frequency of ordinary match combos.
2. **Confounding:** different characters, hurtboxes, stages, starters, axes, wall distance, Heat entry states, route objectives and Rage Art use differ between groups. Utilization is endogenous: longer planned routes may deliberately spend more resources.
3. **Indirect effects:** Heat can make later events reachable. Removing Heat can change carry trajectory, timing, accessibility, damage and resource consumption; the camera's length is not the full effect.
4. **Substitution:** players would adapt by choosing different optimal or practical routes. Removing one action from footage does not simulate a balance patch.
5. **Measurement:** nominal sampled video time, HUD uncertainty, possible cut/repeated frames and absence of first-hit/defender-control measurements. No engine instrumentation, direct input log, freeze-frame isolation, or independent duplicate coding was completed.
6. **Patch/provenance:** uncertain individual versions and exact creator attribution. Source hashes permit identification but do not prove integrity of original project footage.
7. **Evidence access:** raw videos are not included for public redistribution; readers can audit arithmetic but need access to original or independently recorded footage to verify visual annotations.
8. **Small event samples:** selected stage intervals and only two Burst inter-hit observations. The eight close-ups do not establish universal Heat duration across all characters.
9. **Researcher expectation:** initial preference for the cumulative explanation could affect labeling/selection. The next phase should use blind or independently coded samples where feasible.
10. **Metric definition:** hit-count duration, perceived dead time, recovery and real defender lockout can differ. Heat may affect one more than another.

Examples that would change our assessment: matched current-version Heat variants that are consistently and substantially longer even on no-gimmick stages; evidence that ostensibly Heat-unspent routes require persistent Heat-derived resources; practical-match data showing Heat-linked extension is prevalent while stage breaks are rare; or repeated no-Heat reproductions showing stage combinations alone account for long upper-tail lockout.

## 7. Next phase: controlled protocol (proposed, not yet performed)

### 7.1 Pre-register endpoints and route goals
Measure from first actual hit to last guaranteed hit and separately to first legal defender action; record cinematic camera time, true freeze/hitstop if verifiable, hit count, damage, wall carry and success rate. Test defender options in training rather than assuming HUD counter proves loss of control. Record route objective: standard damage, wall carry, max damage, longest duration, or practical consistency.

### 7.2 Factorial matched tests

| Condition | Heat access/use | Environment |
|---|---|---|
| A | No Heat entered, no Heat resources | No wall/gimmick reachable |
| B | Heat available, defined Burst/Dash/Smash policy | Same as A |
| C | No Heat entered, no Heat resources | Plain wall reachable |
| D | Heat available | Same as C |
| E | No Heat entered, no Heat resources | Specific gimmick reachable |
| F | Heat available | Same as E |

Keep patch, characters, starter, position, axis, mode and route goal fixed within each matched comparison. Stage conditions may require matched geometry rather than literal identical coordinates: document the difference. Begin with three to five characters spanning route archetypes (e.g., Jin, Bryan, Alisa, Roger Jr., Hwoarang), expand to character-specific exceptions. Test wall blast, wall break, balcony, floor break and any other distinct gimmick separately before combinations. Include clean no-Heat state, already-depleted state and active state as different conditions, not interchangeable labels.

For each condition record at least three successful independent executions where feasible, along with all failed attempts; increase repetitions for unstable routes. Repetition checks input/reproduction variability, not independent player prevalence. Use multiple testers for practical feasibility. Do not silently discard failures or impossible routes.

Two comparisons are required:
- **Fixed-prefix:** keep common input prefix and compare earliest legal continuation or matched ender; isolates changes in options as closely as possible.
- **Adapted route:** optimize each condition to the same practical or maximum goal; estimates the replacement behavior a balance change might allow.

For each matched pair with measured duration T, compute Heat effect ΔH = T(Heat available) − T(no Heat), mechanism effect ΔE = T(environment) − T(no environment), and their interaction ΔHE = [T(Heat+environment) − T(no Heat+environment)] − [T(Heat without environment) − T(no Heat without environment)]. Report seconds, percent of baseline, failure rate and distribution; avoid interpreting interactions as additive when route availability changes.

### 7.3 Representative match study
Separately collect a defined consecutive or randomized sample of matches across characters, rank bands, stages, patch and game mode; log all qualifying combos, not selected clips. Include short combos, and handle partial footage and repeated players. Estimate practical average, median and high percentiles (e.g., 90th), plus how often Heat, each stage interaction and Rage Art occur. Report sample composition and uncertainty. Observational associations still require matched or experimental comparison for causal conclusions.

The contribution template captures frame-level endpoints, mechanic counts, matched pair IDs and review confidence: [data/controlled_trials_template.csv](data/controlled_trials_template.csv).

### 7.4 Proposed policy comparisons
Compare (1) shortening Heat camera/freeze, (2) limiting Burst extension, (3) limiting Dash extension, (4) removing Heat usage, (5) restricting stage/re-splat chaining, (6) reducing combined interaction. Distinguish simulated theoretical changes from actual repeatable in-game conditions. Heat-disabled matched routes are a proxy for removal, not a real modified patch. Evaluate damage, neutral/defense and practical feasibility separately; a shorter combo is not necessarily a better overall balance change.

## 8. Replication and public review

- [Replication steps and audit checklist](docs/REPLICATION.md)
- [Contributing and counterexample submission](CONTRIBUTING.md)
- [Original sampling scripts](scripts/)
- [Frozen route table](data/community_routes.csv)
- [Heat camera annotations](data/heat_burst_closeups.csv)
- [Event interval annotations](data/interaction_intervals.csv)
- [Source manifest](data/source_manifest.csv)
- [Computed output](data/recomputed_summary.md)

Run `python scripts/summarize.py` from the repository root to regenerate the descriptive table; it uses the Python standard library only. The visual sampling scripts require FFmpeg and Pillow and permissioned source videos under `upload/`. The spreadsheets are plain CSV and can be independently analyzed. No video or gameplay images are bundled.

### Correction log
- v0.1: Alisa B18 preliminary 13 hits / 64 damage replaced by 14 hits / 70 damage after checking final HUD; endpoint 15.25 s. Devil Jin B20 final damage corrected from 106 to 105. B07 final observed hit endpoint refined to 52.25 s. Cross-clip continuity cases consolidated and edited fragment excluded. These are corrections from additional visual sampling, not new controlled trials.

## Bottom line

**Evidence of possibility is not evidence of prevalence.** The existing observations make it reasonable to question whether removing Heat alone would solve excessive combo length, and they justify examining other extension systems. They do not yet establish which mechanic is the major cause of average combo duration. We will accept a Heat-dominant conclusion if controlled and representative data support it.

This repository is an invitation to test the proposition, improve the methodology and provide reproducible counterexamples.
