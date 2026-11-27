# X48 review decisions: Revisions 2–6

**Updated:** 22 November 2026; historical reviews dated 10 November 2026
**Revised document:** [Simulation-first workload and review brief](x48-simulation-first-workload-and-review-brief.md)

## Revision 6 — Final proposal alignment (22 November 2026)

**Reviewer clarification, 27 November 2026.** The earlier novelty review imposed an original-algorithm expectation beyond the supervisor’s criterion. The [corrected review](x48-novelty-review-2026-11-22.md) identifies a transfer and baseline for the revision 6 roles. The [handover](HANDOVER.md) applies the same criterion to the later shortlist. Literature support for an application gap and measured improvement are recorded separately.

Source: `Ascend-Satelite-Ship-Detection-Project-Proposal.pdf`, sections 5–6 and appendix. B now prioritises image-derived bursts and tests observed-evidence association separately. Calibrated track corruption is the compute fallback. The current documents specify the member models and primary measures, the proposed spatial settings and the 34-week schedule. The pilot will establish actual data support and resource use.

## Revision 5 — Assessment of the external revision-4 review (15 November 2026)

Source: user-supplied `X48-revision-4-review.md` in Downloads. Its recommendations were assessed as critique, not automatically adopted instructions. This section supersedes conflicting earlier protocols; previous decisions remain historical.

| Review recommendation | Decision and revision |
|---|---|
| Fixed 1 km field conflicts with long revisit gaps | **Adopt concern; bound the fix.** B uses track-level burst sampling with an explicit known-association assumption and separate association-error sensitivity. The rendered subset has its own coverage contract. This does not solve reacquisition. |
| Vessel-disjoint splitting can leave few encounters | **Adopt concern; change primary C claim.** C uses chronological held-out periods, with full-episode exclusions, context guards and time-block uncertainty. A/B retain vessel-grouped tests. Audit actual counts; expected retention is not measured data loss. |
| Wakes may predetermine A's fusion gain | **Modify.** Motion-generated cues are not automatically leakage, but their assumptions must be tested. Add no-wake/varied/held-out settings, independent visual-cue ablations and track-history controls. No realism claim from qualitative clips alone. |
| Calibrate C's error rates on real clips | **Optional.** First measure rendered tracker failures. Separate natural and injected failures, compare a stronger tracker, and reconsider C if the failure mechanism is absent. |
| Make real verification mandatory in months 5–7 | **Decline as a requirement.** Optional annotated calibration remains useful, but does not override the approved simulation-only scope or verify activity semantics. |
| Detector necessarily requires fine-tuning | **Do not assume.** Measure baseline failures; fine-tune if justified. |
| Simplify statistical evaluation | **Adopt with safeguards.** One primary comparison per member; vessel or predeclared temporal-block paired intervals. Document remaining dependence. Equivalence testing is optional, but non-significance does not establish equivalence. |
| Nobody owns rendered-versus-noise comparison | **Adopt.** A owns this shared diagnostic; B/C contribute task metrics. |
| Fix old member references | **Adopt.** Correct remaining B-pair and A-quality wording. Several other cited leftovers had already been fixed on 15 November. |
| Remove 17 candidates | **Modify.** Retain the user-requested register as explicitly optional alternatives. Only three selected packages enter implementation. |
| Numeric ratings, publication predictions, universal example minimum | **Not adopted as evidence.** No guaranteed venue, adequacy score or arbitrary few-hundred threshold. Decide from independent counts, error mechanisms, precision and measured resources. |

No new dataset download, model training or real-data validation occurred in this revision. Revision 5 is a bounded design correction, not confirmation that the three contributions are feasible or novel. Review claims about all moving vessels leaving, identity errors occurring only at near-touching sprites, and universally 20–30-second public footage were not adopted as established facts.

## Revision 4 — Scope correction and contribution expansion (13–15 November 2026)

This section supersedes conflicting duration and allocation decisions in revisions 2–3 below. Historical review responses are preserved as a record, not current instructions.

| Decision | Assessment and implemented change |
|---|---|
| Real video length previously limited the core to 60–120 seconds. | **Superseded by user clarification.** Simulation-only approval permits longer episodes. Duration follows behaviour, source support and resources, not real footage availability. No claim of actual continuous satellite coverage follows. |
| Original A/local, B/pairwise, C/partial-pattern allocation | **Retained as historical; updated recommendation.** Current proposed allocation is A visual–motion fusion, B intermittent-observation learning, C interaction under identity uncertainty. The user has requested documentation, not confirmed a final allocation. |
| Longer patterns and translation | **Retain as alternatives.** Long-pattern hierarchical modelling is reopened. Translation, drift/consistency and other candidate gaps remain options, not mandatory additions. |
| Frequency and duration study | **Adopt as a proposed research component.** Distinguish episode duration, recording length, revisit interval, frame rate and model history. Include equal-budget schedules, random recording phase, missed-between-recording events and fixed-model versus adapted-model comparisons. Generic observation planning is established; a specific gap-aware method and comparison are required. |
| Computer vision | **Clarify.** Detection/tracking already uses CV. Direct visual and hybrid models are options; fusion is now a proposed individual experiment. Control synthetic appearance shortcuts and match observation histories. |
| Detection/tracking workload | **Shared baseline unless selected as research.** Reuse existing models; fine-tune only if needed. Specific improvements need a demonstrated failure and independent experiments. Long-gap re-identification must not use hidden simulator IDs. |
| Advanced classification | **Conditional targets, not novelty claims.** Type, apparent fishing and operational events need appropriate labels/context. Anomaly is not illegality. No adequate broad special-operations label set has been established. GFW is a candidate source, not downloaded/joined data. |
| Candidate register | **Record all 17 options.** Mark overlaps, uncertainty and alternatives. Do not turn the list into 17 deliverables or claim each is novel. |
| Earlier methodological protections | **Preserve.** Task-specific AIS support, boundary coverage, equal-history baselines, causal inference, full denominators, vessel-disjoint splits and dependency-aware uncertainty remain in force. |

The linked [additional gap review](x48-additional-gaps-and-three-member-research-plan-2026-11-13.md) contains the longer-sequence correction and earlier alternative allocations. The [simulation/translation review](x48-simulation-translation-literature-review-2026-11-13.md) supplies detailed prior work. The current brief/main proposal incorporate subsequent fusion and scheduling discussions. No new literature search, data audit, model run or novelty validation was performed in this documentation revision. Existing cited evidence and unresolved gates are retained.

The optional beginner PDF is unchanged and is not the current protocol. The team must choose three coherent contributions after a bounded pilot; no real-video verification requirement is reinstated.

## Historical revisions 2 and 3

## Scope of this revision

The user supplied `x48-review.md` and a second pasted review. Both are treated as critique to assess, not instructions to follow automatically. The supervisor's simulation-first direction is retained. The user's follow-up about the Pitsikalis/Artikis dataset also prompted a targeted check of the underlying Brest data release.

This revision updates the Markdown brief. The earlier beginner PDF is unchanged and predates these scope/evaluation refinements.

## Decisions and reasons

| Review suggestion / claim | Decision | Reason and resulting change |
|---|---|---|
| Specify an observation regime before fixing classes. | **Adopt.** | Added a finite-burst contract covering physical duration, source/rendered cadence, field of view, pixel sampling, calibration, camera motion, gaps and prediction timing. Numeric settings are provisional design defaults, not verified sensor emulation. |
| NOAA's archive is filtered to one-minute observations. | **Verify and adopt for the documented product.** | The [2025 NOAA record](https://catalog.data.gov/dataset/nationwide-automatic-identification-system-2025) explicitly states this filtering. Do not interpolate it into claimed second-level manoeuvre evidence; do not assume every other archive/year has identical processing. |
| Composite Maritime Events may lack the positions needed for rendering. | **Resolve the missing-source question; retain the practical audit.** | The [original Brest release](https://zenodo.org/records/1167595) lists an AIS archive, and the [dataset paper](https://doi.org/10.1016/j.dib.2019.104141) links the derived event ecosystem. Make Brest positions plus event intervals the preferred combination. Local parsing, cadence, IDs/times and retained class counts remain unverified. |
| Replace Student A with an observability study. | **Modify.** | Preserve individual behaviour recognition as requested by the user. Add a quality-input ablation and empirical recoverability curves. A heatmap alone is insufficient model research; finite experiments cannot establish universal physical observability limits. |
| Student B needs observed pair selection and identity-error experiments. | **Adopt.** | All models use the same candidate pairs selected from observed tracks. Report candidate recall, false pairs, merged/fragmented tracks and complete event recall, including events lost before classification. |
| C needs duration constraints and an equal-history comparison. | **Adopt.** | Core C concerns partial/repeated patterns within a 60-120 second burst, when supported, not an arbitrary long loitering label. Compare two scales with a single-scale model receiving the same maximum history. Revise C if the data do not support a distinct task. |
| Looping necessarily requires tens of minutes/hours; orbital video cannot support C. | **Reject the absolute claim; retain the concern.** | Pattern duration depends on path geometry, speed and the operational definition. A loop's idealised period is `2*pi*radius/speed`, not a fixed number of minutes. This does not prove actual vessel examples are available. Long-duration loitering remains outside the core; no time-compression shortcut is permitted. |
| Calibrate noise using a tracker on real satellite videos from month one. | **Optional enhancement.** | Useful if accessible and affordable, but real footage cannot become a new prerequisite for the approved starting scope. True error statistics require reference tracking annotations and alignment, although behaviour labels are unnecessary. Calibration footage must be separated from later final verification. |
| Rendering is justified only if it improves accuracy; otherwise drop it. | **Modify.** | Rendering may reveal correlated visual-extraction failures even without an accuracy gain. Add matched training comparisons and measured error diagnostics. Simplify/reframe if it adds neither useful error structure nor experimental value. A win on rendered tests does not prove real transfer. |
| A learned model can beat rules only by learning observation-error structure. | **Reject the exclusivity.** | Gains can also reflect learned motion priors, temporal context, class imbalance or extra information. Match inputs/history and include ablations before attributing a gain specifically to error modelling. |
| Main rules baseline should be tuned on filtered tracks. | **Adopt.** | Keep reference label definitions frozen while tuning prediction smoothing, persistence and thresholds on development data. Raw rules remain a diagnostic, not the sole main comparator. |
| Match the rendering comparison and preserve full pipeline denominators. | **Adopt.** | Match source paths, training volume, class mix and tuning effort; evaluate both training strategies on identical held-out extracted tracks. Include correlated-noise baselines. Report conditional classification and end-to-end recall, abstention coverage and censored cases. |
| Beat the baseline outside the confidence interval, or the package fails. | **Correct.** | Use paired intervals for the difference and a predeclared practical margin. Overlapping separate intervals are not the right test. A null/baseline win may be useful; an imprecise result is inconclusive. Absence of significance does not establish equivalence. |
| Use 2D compositing, compact models and a small experiment matrix. | **Adopt as the default, not a universal ban.** | One source/region, renderer, detector/tracker and small temporal-model family; two scales for C. A richer renderer needs a measured justification. Avoid graph models and broad architecture searches in the core. |
| Relevant events should be plentiful; no experts are needed anywhere. | **Do not assume.** | Counts and source density must be measured after cleaning/splitting. Operational motion labels can avoid recruiting experts, but cannot establish semantic activity truth. |
| The proposed novelty is probably enough for an FYP or a conference paper. | **Do not endorse as established.** | Workload, novelty, evaluation strength and publication suitability are different questions. Add closer literature and retain a focused comparison task rather than promise adequacy or publication. |

## Additional literature checked

These primary records support narrower precedent statements, not an exhaustive duplication verdict:

- [Al-Falouji et al. (2026)](https://www.mdpi.com/2077-1312/14/5/507): AIS representation learning, robustness/uncertainty-aware baselines and clustering. Vessel-type classification is an encoder-selection probe; do not describe it as the same fixed movement-class experiment.
- [Guo et al. (2026)](https://doi.org/10.1016/j.oceaneng.2026.125198): encounter identification from compressed AIS, with information-loss and reliability analysis. Relevant to B, but visual identity failures are a different mechanism to test.
- [Xu et al. (2024)](https://zghh.cinnet.cn/en/article/doi/10.3969/j.issn.1000-4653.2024.02.001): wandering extraction and four trajectory-shape classes. C needs a partial-observation/equal-history comparison beyond relabelling shapes.
- [Planet SkySat documentation](https://docs.planet.com/data/imagery/skysat/): 30-120 second video collections. This anchors duration only; the brief does not borrow the 50 cm orthorectified still-product sampling as a video-resolution guarantee.

The underlying [Brest AIS release](https://zenodo.org/records/1167595) is now explicitly prioritised alongside [Composite Maritime Events](https://zenodo.org/records/2557290). Published availability was checked; neither archive was downloaded or counted in this revision. Linking them is a testable data-engineering step, not an assumed completed join.

## Revision 3: Targeted follow-up review

The follow-up judged revision 2 ready for a bounded pilot and proposed three focused corrections. All three were adopted without expanding the project into another research direction:

| Point | Assessment and change |
|---|---|
| Universal dense-AIS eligibility can exclude stationary motion. | Verified the [USCG Class A reporting description](https://www.navcen.uscg.gov/ais-class-a-reports). Replaced the six-timestamps/ten-second-gap screen with task-specific support and explicit boundary coverage. Separate deceleration-to-stop from sustained near-stationary examples. Report retention by candidate behaviour/category; this is a plausible bias mechanism, not a measured Brest result. |
| C needs independent recorded examples, not many windows from a few manoeuvres. | Added a required pilot evidence pack: timestamped original-position plots, candidate labels, recorded support for repeated changes and post-split vessel/voyage/manoeuvre/component counts. Keep the existing decision to revise C only after inspecting the data. |
| Split and uncertainty units are ambiguous. | Specified a single primary unseen-vessel protocol: fixed-seed vessel assignment; exclude scenes involving vessels from different partitions; inherit partitions across windows/renders; resample connected components of retained scenes sharing vessels or source episodes. Report cross-partition exclusions and component sizes. Too few components is an estimation limit to resolve/report, not a reason to bootstrap correlated scenes independently. |

The 70/15/15 allocation is a proposed starting design, not an observed balance or promised class support. Crossing-scene exclusions can materially change the interaction population, so the pilot must report their effect before final scope is frozen. Neither the review nor this revision establishes C's dataset adequacy.

## Review assistance

The scientific-critical-thinking skill informed the appraisal of experimental units, fair comparisons, uncertainty and claim limits. Its methodological source is Kassis, T., Agarwal, V., He, Y., Patel, D., & Brueckner, A. M. (2026), [Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents](https://doi.org/10.48550/arXiv.2609.00065). This is acknowledgement of review assistance, not evidence for the maritime proposal's novelty or performance.
