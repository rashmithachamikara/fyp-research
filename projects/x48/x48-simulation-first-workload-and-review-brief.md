# X48: Simulation-first vessel movement behaviour recognition

**Purpose:** Self-contained handoff for another agent to review and improve the project scope, research contribution, workload distribution and evaluation.

**Updated:** 15 November 2026, revision 5 after scope clarification and contribution review
**Stage:** Proposed research design; no implementation results are claimed.  
**Supervisor direction, as reported by the team:** Start with simulation only; move to real-satellite verification later if possible.

> **Scope precedence:** This document records the latest direction. Earlier X48 notes and the four-page PDF treated real-footage evaluation as an initial go/no-go requirement. That requirement is superseded for the approved simulation-first starting scope. Real-data access is now an optional extension, while accessible simulation inputs and a defensible synthetic evaluation remain essential.

**Revision 5 summary:** Address the external revision-4 review with explicit wake controls for A, a track-level/known-association primary study for B, and a chronological primary evaluation plus identity-error feasibility gate for C. Preserve longer simulation, optional real verification and complete event denominators. A owns the rendered-versus-noise comparison. The three-member allocation remains proposed; no dataset or novelty gate is claimed passed. See the revision log for adopted, modified and declined suggestions.

## 1. Project in plain language

AIS (Automatic Identification System) broadcasts vessel positions and movement information. The project would use recorded AIS paths to create computer-rendered optical satellite-style image sequences. Models would learn to recognise observable vessel movement from those images or from tracks extracted from them.

At prediction time, the intended input is an image sequence, with timestamps and any explicitly assumed camera calibration. The vessel's AIS messages are not supplied to the classifier. The simulator retains reference positions and labels separately for evaluation.

Three students would investigate visual–motion fusion, learning from intermittent observations, and interactions under uncertain tracking. Shared simulation can cover local manoeuvres, longer repeated patterns and multi-stage encounters when source evidence supports them. The duration of available real footage does not cap the simulated episodes.

The intended application is eventually screening vessels visible in satellite imagery, including vessels without a reliable AIS match. Simulation alone cannot establish accuracy on real AIS-silent vessels, actual intent or illegal activity.

## 2. Approved direction versus design choices

| Status | Item |
|---|---|
| Confirmed by the user | The supervisor supports starting with simulation and attempting real verification later if possible. |
| Confirmed project context | Three students; one coherent research project; substantial individual contributions; existing datasets; limited/occasional GPU access; approximately 6-8 months of implementation within one year. |
| Proposed here | Shared simulation and infrastructure, with three proposed method investigations: fusion, intermittent observation and interaction uncertainty. |
| Still to establish | Usable Brest subsets and event alignment, precise class definitions, simulation fidelity, supported observation durations, model choices, experimental budget and novelty of each investigation. |
| Optional extension | Verification on real satellite footage, with separate labels and a suitable held-out test. |

The team's earlier preference to avoid crime-related topics was explicitly waived for this project. The proposed prediction targets nevertheless remain observable movement rather than illegality.

## 3. Objective and research question

**Working objective:** Develop and evaluate vessel movement behaviour classifiers using AIS-driven synthetic optical satellite image sequences under varied observation conditions.

**Working research question:** Under declared variable-duration and intermittent simulated observations, when do visual–motion fusion, gap-aware temporal learning and association-aware interaction models improve recognition over strong alternatives given matched information and budgets?

These are working formulations for review, not established novelty claims. A useful outcome could identify conditions where simple rules are sufficient, where learning helps, or where the behaviour cannot be recovered reliably.

## 4. Shared pipeline and information boundaries

```text
Existing AIS records
    -> clean and group complete voyages / simultaneous vessel groups
    -> assign train / development / test partitions
    -> derive reference movement labels from explicit definitions
    -> render timestamped optical satellite-style sequences
    -> detect and track vessels / extract observed positions
    -> three behaviour models
    -> evaluate against separately stored simulation references
```

**Shared work:** AIS preparation, coordinate conversion, renderer, assets/backgrounds, reference labels, detector/tracker, dataset manifests, splits, metrics, experiment logging and demonstration interface.

**Reference information:** Full-resolution AIS paths, simulator coordinates, true identities and reference labels are available to the generator and evaluator. They must not silently enter the classifier inputs. Explicit oracle experiments may use them, but must be reported separately.

**Observed information:** Predicted positions, estimated track IDs, timestamps and observable image features. Pairwise models receive two or more simultaneously observed tracks. Metre-based speeds/distances require declared calibration; image-plane results alone should not be presented as physical speeds/distances.

Start with **2D compositing**: top-down ship sprites on sea backgrounds, with consistent appearance across frames, blur/downsampling, simple wakes and documented omissions. A pretrained small detector and a lightweight tracker are shared components; do not train a detector from scratch. Blender/Unity are optional only if a measured failure requires them. Generative AI is unnecessary. A simulated error must be described as injected unless the image pipeline itself actually produces it.

### 4.1 Observation contract: specify the camera before claiming a behaviour

The core uses **variable-duration optical satellite-style simulation**. Available real video lengths do not restrict it. Episode duration follows behaviour definitions, recorded source support and measured resources; continuous coverage remains an explicit hypothetical observation assumption, not a verified satellite capability.

| Item | Proposed starting specification and required check |
|---|---|
| Physical duration | No fixed 60–120-second cap. Select bounded duration bands for local, repeated and interaction events after auditing source support. Preserve physical time and evaluate partial/intermittent observations separately. |
| Source cadence | Inspect original Brest dynamic-message timestamps before selecting events. Record gap distributions and maximum gaps for every retained segment. Interpolated positions are assumed motion, not additional recorded evidence. |
| Source support | Apply task-specific evidence requirements, not a universal six-points/ten-second-gap filter. Require recorded positions to bracket the scene boundaries, with task-specific limits on distance in time to each boundary and internal gaps. Counts alone are insufficient. Record exactly which motion between samples is interpolated. See Section 7 for retention and stationary-target rules. |
| Rendered / observed cadence | Initially one frame per second; test 2- and 5-second frame intervals on matched scenes. A denser render does not increase the AIS source's information content. |
| Spatial sampling and field of view | Start at 2 m/pixel over a fixed 1,024 m square field, giving 512 x 512 pixels. A 1/2/4 m-per-pixel sweep must preserve the same physical field and report changed raster sizes; account for any later detector resizing. Pixel spacing alone is not effective optical resolution: blur and contrast are separate factors. |
| Camera and calibration | A fixed, registered view with known pixel-to-metre mapping first; an explicitly perturbed registration as a stress test. No automatically vessel-centred camera without adding or estimating its motion. Reference camera motion is oracle information unless deliberately supplied as an assumption. |
| Coverage and gaps | Specify maximum visible gap and minimum evidence per task using development data. A vessel leaving the field is a censored observation; retain its impact on end-to-end coverage. Do not move the camera silently to keep it visible. |
| Prediction timing | Primary task: classify the currently observed trailing window. Optional online event detection uses trailing data only, causal filtering and no future-assisted track repair. Whole-clip retrospective classification is reported separately. |

Longer simulations are in scope. Stream rendering and detection, cache features and process bounded chunks with declared state retention. Keep all chunks from a source episode together in splitting and uncertainty estimation. A fixed field may not contain a long voyage: specify field exits, larger/tiled coverage or camera registration. This does not establish real continuous orbital coverage.

### Intermittent-observation experiment

Separate **source episode duration**, **recording duration**, **revisit interval** (recording start to recording start), **frame rate**, and **model history**. Preserve physical timestamps. Longer source episodes can support repeated activities even when the classifier receives only intermittent recordings.

| Schedule | Recorded time per hour | Purpose |
|---|---|---|
| 1-minute recording every 30 minutes | 2 minutes | More observation budget |
| 1-minute recording every 60 minutes | 1 minute | Less frequent, longer recordings |
| 30-second recording every 30 minutes | 1 minute | More frequent, shorter recordings at the same budget as the row above |

These are hypothetical experimental schedules, not verified capabilities of a satellite. Choose duration/interval ranges after auditing AIS coverage and compute. Randomise recording phase relative to event onset, apply matched schedules to the same held-out source episodes, and retain all variants in the same partition. Schedule learning must not peek at future source AIS or ground-truth event times.

Report two questions separately: (1) how a fixed model degrades as observations change, and (2) whether training/adapting a model for those conditions helps. Separate conditional classification from end-to-end event detection. Events wholly between recordings count as missed in full-event recall; detection failures, field exits, identity mistakes and abstentions remain visible in the denominators. Report event precision/recall, delay, risk–coverage, class balance and frame/runtime budget rather than accuracy alone. Equal-budget schedules test allocation, while unequal-budget schedules test the value of more evidence.

After long gaps, vessel identity is unknown unless successfully associated. Image-pipeline and C tests use estimated associations. B deliberately isolates recognition using an explicitly assumed correct association in its primary track-level test, with association-error sensitivity reported separately. A boat may also leave the imaged area. State whether the experiment observes a fixed region, tiled coverage or a moving registered view. Adaptive scheduling is an optional later contribution, not a mandatory fourth package.

### Detection, tracking and the computer-vision contribution

The baseline pipeline uses computer vision for detection/tracking and temporal learning for movement classification. Direct video models and visual–track fusion also process time sequences; computer vision and time-series analysis are not mutually exclusive.

Reuse a pretrained detector and existing tracker first. Fine-tune the detector on renderer-generated boxes only if the pilot shows a mismatch. Basic tracking can use an untrained association algorithm; learned association is optional. Measure misses and identity errors rather than assuming the pretrained pipeline works. Routine integration or fine-tuning is shared implementation, not automatically one student's research contribution.

A specific detector/tracker improvement can replace another package if it has its own failure hypothesis, strong baselines and ablations. Reconnecting vessels across 30–60-minute gaps is a separate, potentially ambiguous problem from adjacent-frame tracking. Do not provide true simulator IDs to solve it silently.

For fusion, use compact encoders and cached features. Compare images only, tracks only and both with identical histories. Synthetic wakes, hulls and backgrounds must not encode labels accidentally; preserve plausible physical cues but vary irrelevant appearance and reserve unseen assets for testing. Synthetic-only visual gains establish benefits under those rendering assumptions, not real-image transfer.

### Revision 5: bounded package contracts

**A — visual evidence, not a guaranteed wake benefit.** Treat wake presence, persistence, contrast and visibility as experimental factors. Compare no-wake, varied-wake and held-out wake settings; isolate orientation/appearance cues and include a strong track-history baseline. Generate visual effects from declared motion/scene variables, never directly from the class label. Show whether fusion gains survive changed renderer assumptions rather than merely reading a persistent drawn path. This is not a claim of physically validated wake simulation. Real clips may inform ranges if accessible, but a qualitative inspection alone is not calibration. A owns the shared rendered-versus-parametric-noise comparison and error diagnostics, using fixed downstream baselines; B and C supply their relevant task metrics.

**B — track-level primary study with explicit identity assumptions.** Sample timestamped recording bursts from source-supported AIS episodes, then apply declared coordinate noise, misses and fragmentation. The primary recognition comparison assumes observations have been associated with the same vessel; this is a conditional/oracle association assumption, not demonstrated reacquisition. Hide MMSI and clean positions from model inputs. Run a separate bounded sensitivity experiment with estimated or injected association errors, clearly distinguished. B does not solve scene coverage or identify which vessel to reacquire after 30–60 minutes.

The 1,024 m image field applies to local rendered tests, not to B's long-gap track-level experiment. B's main claim is simulated intermittent-track recognition. A small rendered-image subset checks whether conclusions persist with image-derived errors; it must declare fixed-region exits or tiled/registered coverage, and cannot silently centre a camera on the reference vessel. If the subset is infeasible, retain the track-level result and narrow the claim. Track-level experiments remain meaningful AI research, but should not be described as end-to-end satellite-video performance.

**C — bounded interaction study with a failure gate.** Begin with within-recording encounters and short interruptions; 30–60-minute re-identification is an optional stress condition, not a mandatory new tracking system. Use a fixed detector/tracker and observed candidate pairs. Measure identity switches, fragmentation, misses, vessel pixel size, density and occlusion before developing the proposed association model. Include difficult but declared scenes rather than assuming clean renders naturally generate errors. If naturally occurring errors are scarce, injected errors support only a controlled robustness claim; assess whether that supports sufficient contribution depth before committing. Compare with a stronger tracker baseline so improved tracking alone is not mistaken for a novel interaction method.

**Shared implementation and resource limits.** Test a pretrained detector before deciding whether to fine-tune; fine-tuning is conditional, not a guaranteed requirement or automatic research contribution. Each member has one primary comparison and bounded secondary diagnostics. The 17-item register is a record of alternatives, not required work. Formal equivalence testing is optional; without it, report uncertainty and avoid claiming equivalence from a non-significant result. Optional annotated real-video checks can improve appearance/error calibration, but remain outside the simulation-first completion requirements and cannot verify unsupported activity labels.

## 5. Proposed individual workload

The current **proposed allocation**, pending the feasibility pilot and team/supervisor selection, divides research by failure mechanism rather than merely by behaviour class. It replaces the earlier A/local, B/pairwise, C/short repeated-pattern allocation as the working recommendation.

| Member | Research question and bounded method | Independent comparisons and deliverables |
|---|---|---|
| **A: Visual–motion fusion** | Does combining image features with observed trajectories improve individual movement/activity recognition when tracks are sparse or ambiguous? Train a compact image encoder or adapt a pretrained encoder, then fuse cached visual features with a small temporal model; vary and hold out wake settings. | Tracks only, images only and fusion on identical observations; matched training/tuning effort; ablate fusion, appearance and motion cues. Measure macro-F1, calibration, compute and performance by observation quality. Hold out appearances/assets and test shortcut sensitivity. |
| **B: Intermittent-observation learning** | Can a gap-aware temporal model retain useful evidence across recordings better than ordinary sequence models? Use timestamps, gap indicators and a bounded stateful model on track-level observations with explicitly assumed association; study recording duration and revisit interval separately. | Fixed model under degraded schedules, then a separately reported schedule-trained model; tuned rules, ordinary temporal and missingness-aware baselines. Report complete-event recall, missed events, delay, classification, coverage and compute at equal observation budgets. A degradation plot alone does not replace the model investigation. |
| **C: Interaction recognition under identity uncertainty** | Can bounded alternative associations reduce false interaction predictions when vessels cross or reappear after gaps? Train a compact pairwise model that uses association uncertainty. | Same observed candidates and tracker outputs for hard association, confidence-informed and uncertainty-aware models; oracle IDs diagnostic only. Measure event/stage precision and recall, false alerts, pair recall, identity errors and recovery after gaps. Include a probabilistic-event baseline. |

Each student owns one hypothesis, a method specification, trained/adapted model, tuned baselines, ablations, error analysis and a separately attributable result. Shared engineering includes source preparation, basic renderer, label definitions, detector/tracker, partitions, caches and prototype. Three papers or independent systems are not required.

**Dependency control:** A starts with baseline image crops/features and tracks; B starts with cached baseline tracks; C starts with baseline associations. Freeze those shared inputs for individual comparisons. Integrate proposed improvements only after individual evaluation, then remove each contribution in turn. B's main experiments should not depend on A's final fusion method, and C should not depend on B's proposed model.

**Targets:** choose a small source-supported set, such as turning/stopping, repeated motion and closing/co-moving/passing. Multi-stage approaching → remaining nearby → separating is conditional on full source support. Define stage intervals, overlaps and timing tolerances. More classes do not themselves establish novelty.

**Alternative allocations:** retain translation/motion-preservation as a possible replacement for A; retain longer-pattern hierarchical modelling as another alternative, with local versus episode-level hypotheses explicitly separated. Gaps in real footage no longer exclude sustained patterns. Select three packages, not every candidate below. The [extended gap review](x48-additional-gaps-and-three-member-research-plan-2026-11-13.md) gives the earlier alternatives and methodological details; the allocation here incorporates the subsequent discussion of fusion and observation scheduling.

### Candidate contribution register — alternatives, not a task checklist

All entries remain evidence-bounded candidates. Overlapping entries should be combined; none is certified novel merely by appearing here.

| # | Candidate contribution | Specific question |
|---|---|---|
| 1 | Motion-preserving translation | Improve appearance without distorting positions or paths? |
| 2 | Long-sequence generation consistency | Limit accumulated drift, flicker and identity changes across chunks? |
| 3 | Visual–motion fusion | Do image cues add useful information beyond tracks? |
| 4 | Recognition under poor observations | Handle missing/blurred evidence and abstain appropriately? |
| 5 | Longer-pattern recognition | Distinguish isolated manoeuvres from sustained/repeated patterns at equal history? |
| 6 | Multi-stage interactions | Recognise ordered approach/proximity/separation stages? |
| 7 | Interaction with uncertain identities | Propagate association ambiguity to reduce false events? |
| 8 | Reconnecting across recordings | Recover vessel associations after long gaps without assuming identity? |
| 9 | Observation frequency/duration analysis | Quantify missed events, recognition and delay across schedules? |
| 10 | Intermittent-observation learning | Improve inference from irregular, separated recordings? |
| 11 | Adaptive observation scheduling | Allocate a fixed recording budget using only evidence available so far? |
| 12 | Shortcut-resistant simulation training | Learn movement instead of memorising renderer assets or backgrounds? |
| 13 | Uncertain AIS–image pair supervision | Learn from imperfect alignment without displacing vessels? |
| 14 | Behaviour-preserving stabilisation | Remove camera motion while retaining genuine manoeuvres? |
| 15 | Small-vessel detection/tracking | Improve a measured failure involving tiny targets or occlusions? |
| 16 | Uncertain activity labels | Learn robustly from rule boundaries and incomplete source evidence? |
| 17 | Anomaly recognition | Separate unusual motion from observation/tracking errors? |

Simulation/translation and temporal consistency already have substantial precedent. Generic missingness handling, probabilistic maritime events, early classification and satellite observation planning also exist. See the [translation review](x48-simulation-translation-literature-review-2026-11-13.md) and [additional literature review](x48-additional-gaps-and-three-member-research-plan-2026-11-13.md). A specific mechanism and discriminating comparison are still required for each selected package.

## 6. Labels: operational definitions rather than confirmed activities

Agree on definitions before final model experiments. Do not let easy simulation examples determine overly convenient labels.

| Family | Definition elements to settle | Important ambiguity |
|---|---|---|
| Individual movement | Speed/displacement thresholds; heading-change measure; minimum duration; treatment of transitions. | Near-stationary does not prove anchoring or mooring; small direction changes can be measurement noise. |
| Interactions | Relative distance trend; heading similarity; duration; pair selection; definition of a complete passing event. | Being close is not proof of a meeting, cargo transfer or coordinated intent. |
| Longer/repeated patterns | Repetition/reversal count, loop closure if relevant, spatial extent and required visible duration. | Curved routes and a single turn can resemble the beginning of a repeated pattern; a full-event definition may be unobservable in an intermittent or incomplete recording. |

Threshold values are deliberately not fixed here. Select and justify them from the task definition and inspected AIS examples, then freeze them before final testing. Test sensitivity to reasonable alternative definitions.

Labels derived from rules are **weak/operational labels**. Scores against them measure recovery of those definitions under the simulated observation process. They do not independently establish semantic understanding. If rules applied to perfect reference tracks define the labels, their agreement is an oracle sanity check, not a meaningful competitor to outperform.

Separate the movement labels from **abstention** (declining a prediction). Reference annotations should flag incomplete or ambiguous visibility; a learned confidence/quality policy determines whether to answer. Report error versus answered fraction (coverage), including coverage by class. Do not count every abstention as a correct extra movement class. Full-path context must not silently change a short-window target into a forecasting or hidden-activity task.

### Additional classification targets and label limits

| Target | Potential source/use | Limit |
|---|---|---|
| Vessel type | AIS static metadata and labelled ship imagery | Metadata completeness must be audited; a fishing-vessel type does not establish current fishing. An arbitrary rendered hull is not a verified reconstruction of the AIS vessel. |
| Apparent fishing, anchoring, rendezvous or towing | Explicit operational definitions or existing activity annotations where available | Require task-matched source observations, durations and contextual inputs. Rule/model-derived labels remain weak evidence. |
| Anomaly | Learn a declared reference population and flag departures | Unusual is not illegal; evaluate separation from sensor/tracker errors and avoid only trivial injected anomalies. |
| Suspicious indicators | Specific measurable patterns, such as sustained proximity | Report the pattern, not inferred criminal intent. |
| Special operations | No broad verified label set identified | Needs a precise activity definition and suitable examples; not a core promise. |

[Global Fishing Watch apparent fishing documentation](https://globalfishingwatch.org/detailed-apparent-fishing-activity/) describes model-estimated activity; it is an optional candidate source, not an already joined dense trajectory dataset. [Vessel identity documentation](https://globalfishingwatch.org/datasets-and-code-vessel-identity/) describes registry/AIS-based type information. Existing availability does not establish matching timestamps, licence suitability or sufficient labels for this study. Composite Maritime Events remains the preferred event-definition companion to Brest; full-event labels must not be assigned indiscriminately to fragments.

## 7. Training data and generation plan

| Source | Intended role | Check before relying on it |
|---|---|---|
| **Preferred: original Brest AIS positions**, [Ray et al. dataset](https://zenodo.org/records/1167595) | Recorded paths and simultaneous groups from the same six-month setting as the composite-event study. The record lists a separate AIS archive. | Published availability is established; successful local download/parsing, dynamic-message cadence, cleaning and retained class counts still require a pilot. Inspect `nari_dynamic.csv` rather than relying only on compressed synopses. |
| **Paired candidate: [Composite Maritime Events](https://zenodo.org/records/2557290)** and its [paper](https://arxiv.org/abs/1903.03078) | Existing operational event intervals and definitions to locate relevant Brest track segments. Prefer joining these to the original Brest positions before seeking unrelated sources. | Validate vessel IDs, timestamps/time zones, preprocessing and interval boundaries. Long loitering/rendezvous labels and metadata-dependent definitions require matching history and contextual inputs, not just any rendered fragment. Labels are rule-derived, with selected expert checks, not complete independent truth. |
| [US Marine Cadastre AIS](https://marinecadastre.gov/ais/) | Optional broad-track/long-window background source, not the default local-motion manoeuvre source. | The [2025 product documentation](https://catalog.data.gov/dataset/nationwide-automatic-identification-system-2025) says records are filtered to **one-minute frequency**. It cannot establish second-level manoeuvres by interpolation. Audit any other year's processing separately. |
| [Danish Maritime Authority historical AIS](https://www.dma.dk/safety-at-sea/navigational-information/ais-data) | Fallback if usable Brest subsets are inadequate. | Download, terms, actual per-vessel update rates and simultaneous-event support remain untested here. Do not assume uniformly dense records from the existence of an archive. |
| Procedurally constructed trajectories | Controlled stress cases and rare geometries. | Mark them separately from recorded AIS. Report results for each provenance; a procedural-only study would require changing the AIS-driven claim. |

For genuine interactions, preserve vessels that were recorded in the same area at the same time. Artificially pairing unrelated AIS tracks creates a simulated encounter, which must be identified as such. Interpolation fills a computational path, not verified movement through missing intervals; exclude large gaps or test interpolation uncertainty explicitly.

The [Brest dataset paper](https://doi.org/10.1016/j.dib.2019.104141) links the original data and the derived event ecosystem. Thus, the concern is no longer whether an underlying AIS archive exists; it is whether the downloaded subsets satisfy this experiment's timing and class requirements. Use a small region/time subset and record component licences before redistributing derived data.

### Task-specific source support and selection bias

AIS reporting cadence is related to movement. The [US Coast Guard Class A documentation](https://www.navcen.uscg.gov/ais-class-a-reports) describes 2-10 second underway reports and three-minute reports at anchor. These transmission intervals are not guaranteed received intervals in Brest, nor a rule for every AIS device class. They identify a plausible selection mechanism: one dense-data filter could remove stationary examples disproportionately. Whether this happens in Brest must be measured.

- **Transit/turning/deceleration-to-stop:** Require recorded displacements before and after the claimed change, scene-boundary support and a maximum gap appropriate to the transition's duration. Develop the exact limits on inspected development examples, then freeze them; do not use the old dense screen as a universal population definition.
- **Sustained near-stationary:** Assess separately from deceleration-to-stop. Sparse agreeing endpoints do not confirm continuous stationarity within the interval. If recorded evidence cannot support the short-window target, omit/narrow that target or identify constant-position simulations separately as an assumption-based stress set. Do not fill the gap and call it observed confirmation.
- **Interactions:** Both vessels need overlapping, adequately supported observation intervals. Passing/closing labels require recorded evidence for the relevant relative-motion phase, not merely nearby interpolated endpoints.
- **Repeated patterns:** Each claimed reversal/repetition and its temporal ordering must be supported by the original positions within the declared episode. A high total point count cannot compensate for a gap covering the decisive manoeuvre.

For every filter stage and final partition, report candidates, retained/excluded scenes, unique vessels/voyages and exclusion reasons by candidate behaviour and available vessel category/device class, including unknown metadata. Treat pre-filter labels as provisional when cadence is insufficient. Record boundary offsets and internal gaps, not only counts. Offline generation may use bracketing reference points; future AIS points must never enter online classifier features or filtering. No claim of unseen-vessel generalisation extends beyond the retained source-supported population automatically.

Export reference positions, event intervals, frame timestamps, bounding boxes/masks, true IDs, camera parameters and provenance alongside the imagery. Maintain physical time: creating more interpolated frames does not create new independent observations.

**Generation should be shared.** A student may lead a component operationally, but the research workload is the behaviour investigation in Section 5.

## 8. Evaluation without real satellite footage

Use two explicitly distinguished levels:

1. **Controlled track observations:** Corrupt reference positions with declared noise, omissions and fragmentation. This isolates behaviour recognition from visual extraction. It is a simulated track study.
2. **Rendered-image observations:** Run a detector/tracker on rendered frames and classify the resulting observations. This establishes performance through the simulated image pipeline. If this stage is absent, do not describe coordinate-only experiments as demonstrated image-sequence classification.

### Comparisons shared across students

| Baseline / condition | Purpose |
|---|---|
| Rules on perfect reference tracks | Label implementation and upper-information sanity check. |
| Rules on raw tracks, then development-tuned filtered-track rules | Keep reference label definitions frozen, but tune the prediction baseline's smoothing, persistence and decision thresholds on development data. The tuned version is the main rules competitor. |
| Feature-based classifier on observed tracks | Tests whether compact conventional ML is sufficient. |
| Compact temporal model on observed tracks | Tests the benefit of sequence modelling. |
| Matched parametric-noise versus rendered-error training | Same source paths, class mix, training volume, feature access and tuning budget; evaluate both on **the same held-out rendered detector/tracker outputs**. A richer, temporally correlated coordinate-noise baseline tests whether simple jitter is an unfairly weak comparator. |
| Reference tracks versus detector/tracker outputs | Separates classification limitations from visual extraction failures. |

Keep classifier input features comparable when claiming a modelling improvement. If one method receives extra image features or context, report that information difference as a separate comparison.

### What rendering must establish

Measure position-error correlation, size-dependent misses, fragmentation, merged detections and identity switches against simulation reference tracks. Compare their effect on the three behaviour tasks with parametric noise. A simple renderer may not reproduce wakes, occlusion or merge behaviour credibly; include those effects only if implemented and demonstrated.

Rendering can contribute either a useful training distribution **or** a reproducible diagnosis of structured visual-extraction failure. Improved classifier accuracy is not its only valid outcome. Conversely, testing on the same renderer family does not prove superiority for real images. If images add neither useful error structure nor a useful comparison, simplify the project and explicitly reframe its main result as a simulated track-observation study.

### Pair selection, timing and complete denominators

- Select C's candidate pairs using observed tracks, timestamps and a development-set proximity gate; never give the model only reference-selected positive encounters. Include unrelated nearby pairs and scenes with no target event. Report candidate recall separately.
- Match predicted tracks/events to reference objects using one frozen evaluation protocol. Report scores conditional on usable tracks **and** end-to-end recall including entirely missed vessels, missed pairs and lost events. Do not drop tracking failures from denominators.
- Distinguish complete in-field events from censored entrances/exits and incomplete events. Predefine any eligibility exclusions and report their counts and coverage rather than silently removing difficult cases.
- Primary online/prefix results use causal smoothing and trailing windows. No centred filtering, future interpolation across a not-yet-observed gap, or whole-clip track repair may enter an online model. Retrospective repair is a separate experiment.
- All temporal comparisons receive identical available history at each decision time. For B, hold observation budget and schedule fixed when comparing models. For C, use identical candidate tracks and estimated associations; oracle identities are diagnostic only.

### Held-out tests and leakage prevention

**Primary claims and partitions differ by package.** Keep one source manifest, but do not force an unseen-vessel claim onto all experiments.

- **A and B:** retain the fixed-seed 70/15/15 vessel split for single-vessel source episodes, with all windows/renders inheriting their vessel partition. Any multi-vessel image used in this experiment must satisfy its declared partition rule; report excluded mixed-partition scenes. Use vessel-grouped paired bootstrap intervals, with all episode variants kept together.
- **C:** use a chronological primary split, provisionally the first four source months for training, the fifth for development and the sixth for testing, subject to verified coverage and class counts. This tests later-period performance and permits familiar vessels; it does not establish unseen-vessel generalisation. Freeze dates before model evaluation. Do not adjust dates after examining test performance.
- Before splitting, define complete source-event/encounter episodes. Exclude episodes crossing a temporal boundary and report them; do not put fragments of the same event in different partitions. Apply a boundary guard at least as long as the largest feature/label context and association lookback. No context, interpolation or state may cross that guard. Fit preprocessing, calibration and selection thresholds using training/development only.
- For C's uncertainty, group complete events into consecutive, non-overlapping temporal blocks; choose and freeze block duration using development event lengths and dependence diagnostics. Exclude and count events straddling block boundaries. Keep all windows, actors, corruptions and renders of an event in its block. Resample the same test blocks for paired comparisons. Report block counts, repeated-vessel overlap and sensitivity to a longer block size: time grouping does not guarantee independence. If too few blocks remain or dependence spans the available test period, report descriptive results and uncertainty limitations rather than frame-level intervals.
- Audit the original all-actors-same-vessel-partition option for C as an optional unseen-vessel secondary test, only if independent encounter support permits. Under independent 70/15/15 assignment, two-vessel scenes have expected total retention 53.5% and test assignment 2.25%; three-vessel scenes have 34.975% and 0.3375%. These are probability calculations, not measured Brest counts. Do not promise that a co-occurrence-component split avoids giant components.

Report per-class source episodes, unique vessels, exclusions, temporal blocks or vessel groups and their sizes. No arbitrary minimum of a few hundred scenes substitutes for independent support and adequate precision. An integrated final test must declare its generalisation target and keep its source observations out of every component's training; package-specific scores are not interchangeable integrated-system evidence.

Hold out appearance assets and selected observation conditions separately. All variants inherit the source split, not a random frame split. The pilot must freeze the manifest, partitions and uncertainty units before final experiments.

### Metrics and robustness

Report per-class precision/recall, macro-F1, confusion matrices and paired uncertainty intervals using the held-out vessel groups or temporal blocks specified above. Disclose how scenes/windows are weighted in the point estimate; dense overlap must not be represented as extra independent evidence. For event tasks, add false alerts per scene-hour and onset delay under a frozen event-matching rule; report recall alongside delay so a model cannot appear faster by missing difficult events. Track extraction failures and abstention coverage are separate outcomes. B reports conditional known-association recognition separately from its association-error sensitivity test. Report memory and runtime on actual hardware rather than promising a GPU budget in advance.

Use a bounded experiment matrix covering sampling interval, observation duration, position noise, missed detections, identity errors, vessel pixel size and camera motion. Use one-factor comparisons and a small number of combined stress cases rather than an exhaustive parameter grid. Include difficult near-threshold cases and competing geometries, not only clean textbook trajectories.

An optional cross-renderer or independently constructed synthetic test would strengthen evidence beyond a single generator. It still would not substitute for real-satellite verification.

### Predeclared decisions and useful null results

Before final testing, each student names one primary comparison, metric and development-justified smallest useful difference. Use a paired 95% interval for the **difference** by resampling the package-specific held-out groups/blocks, if their number/support permit credible estimation; do not judge superiority by whether two separate confidence intervals overlap. Prespecify the small primary comparison set; other settings are exploratory.

- **A:** images-only, tracks-only and fusion at identical history, with appearance/motion ablations and held-out rendering conditions. Establish whether visual features add information rather than label shortcuts.
- **B:** gap-aware versus ordinary temporal and missingness-aware models at matched schedules and budgets; report complete-event recall, missed-between-recording events, delay and conditional classification separately.
- **C:** uncertainty-aware interaction inference versus hard association and probabilistic-event baselines on the same candidate tracks; compare false alerts at matched recall and retain missed pairs/events in the denominator.
- **A-owned shared diagnostic:** matched-noise versus rendered-error training and structured error diagnostics on identical rendered tests.

A result below the practical margin, an uncertain result, or a baseline win does not make the project fail. Distinguish these outcomes. A wide interval is inconclusive; to claim practical equivalence the interval must fit within prespecified equivalence bounds. No automatic claim that rules suffice follows merely from a non-significant difference. The project needs reproducible, adequately supported findings, not a guaranteed model victory.

## 9. Prior work and novelty boundaries

The original leads are retained below; three additional reviewer-supplied neighbours were checked against their primary records for this revision. This is a targeted check, not an exhaustive novelty audit. Distinguish movement classification, representation learning, ship-type recognition and operational event definitions.

| Study / link | Input or generated data | Established task and implication |
|---|---|---|
| [Chen et al. (2020)](https://doi.org/10.1016/j.oceaneng.2020.108182) | AIS trajectories | Static, normal navigation and manoeuvring classification. Individual movement classification already exists. |
| [Zhang et al. (2022)](https://doi.org/10.1016/j.oceaneng.2022.111852) | AIS trajectories | Loitering detection and trajectory-shape classification. Direct neighbour for the longer-pattern alternative. |
| [CNN-Lite (2025)](https://www.mdpi.com/2077-1312/13/12/2327) | AIS trajectory images | Mooring, anchoring and sailing. A trajectory drawing is not a rendered satellite scene. |
| [Pitsikalis et al. (2019)](https://arxiv.org/abs/1903.03078) | AIS plus spatial context/metadata | Rule-based maritime event recognition, including rendezvous and loitering. Important label and rule baseline precedent. |
| [Cope et al. (2022)](https://doi.org/10.1371/journal.pone.0269490) | Coastal radar tracks | Focal/linear movement patterns using rules. Non-AIS visual/sensor track behaviour is not a new general concept. |
| [Grasso (2019)](https://www.eurasip.org/Proceedings/Eusipco/eusipco2019/Proceedings/papers/1570532157.pdf) | Sentinel-2 imagery; AIS labels | Snapshot speed and course classification. Satellite movement-related outputs already exist in narrower forms. |
| [Ballinger (2024 preprint)](https://arxiv.org/abs/2404.07607) | PlanetScope imagery and AIS cross-reference | Ship-to-ship configurations in snapshots. Related to interaction detection, with different temporal evidence. |
| [UnityShip (2021)](https://www.mdpi.com/2072-4292/13/24/4999) | Synthetic aerial ship still images | Synthetic overhead vessel imagery is established. Rendering ships alone is insufficient novelty. |
| [MarSyn (2022)](https://www.mdpi.com/1424-8220/22/21/8090) | Blender-generated UAV-style maritime video | Synthetic maritime sequences and automatic annotations already exist. |
| [RedNavi (2022)](https://www.mdpi.com/2071-1050/14/19/12572) | AIS-driven 3D maritime scenes | AIS-to-scene visualisation already exists. |
| [MP2Net (2024)](https://github.com/DonDominic/MP2Net) | Optical satellite video | Detection/tracking precedent and possible reusable component; tracking is distinct from behaviour classification. |
| [Mayra et al. (2025)](https://doi.org/10.1016/j.rse.2025.114791) | Sentinel-2 optical images | Small/recreational vessel detection is established. This project should not claim novelty simply from finding small boats. |
| [Al-Falouji et al. (2026)](https://www.mdpi.com/2077-1312/14/5/507) | AIS trajectory representations | Robust/uncertainty-aware representation baselines and behavioural clustering; vessel type is an encoder-selection probe. Narrows broad robustness claims, but is not the same variable-duration image-derived movement test. |
| [Guo et al. (2026)](https://doi.org/10.1016/j.oceaneng.2026.125198) | Compressed AIS trajectories | Encounter identification with information-degradation and reliability analysis. Student C must distinguish visual identity/candidate-pair failures from compression alone. |
| [Xu et al. (2024)](https://zghh.cinnet.cn/en/article/doi/10.3969/j.issn.1000-4653.2024.02.001) | AIS wandering trajectories | Douglas-Peucker extraction and four trajectory-shape classes with ResNet50. The longer-pattern alternative must test partial visibility and equal-history temporal comparisons, rather than claim a new wandering category task. |

**Candidate contribution:** Independently test visual–motion fusion (A), learning under intermittent recording schedules (B), and interaction inference under association uncertainty (C), with matched information, controlled synthetic tests and explicit alternatives. Mere pipeline assembly or different output labels is insufficient.

## 10. Claims permitted by the starting scope

| Evidence obtained | Defensible statement | Stronger statement not established |
|---|---|---|
| Held-out synthetic-track results | Recognises specified movement definitions under the tested coordinate observation models. | Recognises behaviour from real satellite imagery. |
| Held-out rendered-image results | Recognises those definitions through the tested simulated image and tracking pipeline. | The renderer faithfully represents all real satellite conditions. |
| No AIS in classifier input | Predictions can run without receiving AIS in the simulated setting. | Proven generalisation to real AIS-silent vessels. |
| Recorded AIS drives the renderer | Training paths include recorded motion, subject to cleaning/interpolation assumptions. | Synthetic images are real observations or independently verified activity. |

Until physically small-vessel cases are explicitly represented and evaluated, use **vessels** rather than claiming a validated small-boat system. Pixel-small targets and physically small boats are different properties. Observed close movement or looping does not establish fishing, transfer, intention or illegality.

## 11. Feasibility and staged work

### Revision-5 pilot decisions

1. **A:** Compare tracks-only versus fusion with no-wake, varied-wake and held-out wake cases. If gains depend only on one drawn trail setting, narrow the finding or reconsider the package. Assign a concrete rendered-versus-noise experiment to A.
2. **B:** Verify source-supported episode lengths for each schedule, implement the declared known-association track test, and report events missed between recordings. Confirm that the rendered subset has explicit coverage assumptions; lack of a feasible subset limits the claim rather than invalidating the track study.
3. **C:** Count complete encounters by period, apply chronological boundaries/guards, and inspect temporal-block support. Measure naturally occurring tracker errors and a stronger tracker baseline. If the mechanism or independent support is absent, revise C before full implementation.
4. **Shared:** Measure runtime/storage on available hardware; choose one primary comparison per student. Source counts and interval precision determine scope; no fixed example-count threshold or publication promise is used. Optional real calibration is attempted only if access, labels and resources permit.



Design for occasional access to one modest GPU: bounded crops, cached detections/features, CPU rules/tree baselines and compact sequence models. A new foundation model, diffusion video generator, high-fidelity SAR simulator or large end-to-end video transformer is outside the starting scope.

| Suggested stage | Shared milestone | Individual progress |
|---|---|---|
| First 2-3 weeks | Download a bounded Brest subset and candidate event intervals; test IDs/times and cadence; settle the observation contract; prototype 2D rendering and baseline extraction. | Each student reports supported examples and independent split counts, one primary comparison and ambiguous/unsupported cases. |
| Months 1-2 | Reproducible small dataset and common observation pipeline. | Task specifications, conventional baselines and first model comparison. |
| Months 3-4 | Stable dataset version and experiment infrastructure. | Main model/representation investigations and bounded robustness studies. |
| Months 5-6 | Frozen final synthetic tests and integrated prototype. | Held-out evaluation, uncertainty estimates, failure analysis and writing. |
| Months 7-8, if available | Replication and consolidation; optional real-data pilot. | Resolve weaknesses before adding scope. |

This is a planning estimate, not a measured effort guarantee. Use one source/region, one renderer, one detector/tracker and one compact model family; the final selected packages determine the bounded architecture comparisons. Vary one factor at a time plus at most three planned combined stress cases initially. Cache tracks and render large runs only after measuring pilot time/storage. MP2Net is a precedent, not a required dependency; benchmark installation and inference before committing to its software stack.

The early gates are: **data** (post-cleaning class and independent-group counts, not assumptions that events are plentiful); **observations** (the retained task can be supported at the stated duration/resolution); **compute** (measured generation, extraction, training and storage fit available resources); and **research** (a specific neighbour comparison and primary experiment per student). Audit visual utility for A, complete event histories for B and independent encounters/association ambiguity for C. Revise any unsupported package before full implementation; longer simulation does not create additional recorded evidence. Lack of real footage alone does not block the approved simulation-first scope.

**Minimum shared deliverables:** documented dataset/generator; three task specifications; reproducible baselines and models; frozen synthetic test suite; separate individual findings; integrated demonstration and an honest limitations statement.

If real verification later becomes possible, audit [SAT-MTB](https://csu.cas.cn/gb/kybm/sjlyzx/gcxx_sjj/sjj_wxxl/202211/t20221121_6551405.html) and [OOTB](https://github.com/YZCU/OOTB) for actual ship-event coverage, durations, metadata and labels. Their tracking annotations do not automatically provide the proposed behaviour labels. Keep any real development and final evaluation clips separate.

**Optional calibration before behaviour verification:** A tracker run on accessible real clips could estimate observation-error distributions without behaviour labels. Measuring localisation error, misses or ID switches still needs suitable reference tracking annotations, alignment and metadata; predictions alone do not reveal their true error. This is optional because access, reference quality and engineering cost are unproven. Any clips used to set simulator parameters become development/calibration data, not an untouched later verification set.

## 12. Questions for the reviewing agent

Please assess the revised **simulation-first** scope rather than rejecting it solely because real verification is initially unavailable. Equally, do not assume supervisor support establishes novelty or validates the simulator.

1. **Three-person research depth:** Are the proposed A/fusion, B/intermittent-observation and C/interaction packages independently substantial and connected? Identify overlap, dependencies and where a package is merely engineering or standard classification.
2. **Novelty under simulation-only evaluation:** What are the closest published neighbours for each package? Provide verifiable links and explain exactly what the proposed experiments add. Separate confirmed precedent from speculative gaps.
3. **Scientific validity:** Does the plan only learn its own labelling rules? Which comparisons would demonstrate useful robustness under observation errors without overstating semantic activity recognition?
4. **Input and label consistency:** Does the proposed observation contract match the retained classes, and can the inspected source cadence support it? Are calibration, causal timing, multi-label outputs and visibility assumptions sufficient?
5. **Value of rendering:** Could the central questions be answered equally well using noisy AIS coordinates? If so, recommend either a measurable visual contribution or an honest narrower framing.
6. **Data feasibility:** Can accessible AIS support all three families, especially simultaneous encounters and extended patterns, without unavailable expert annotation or primary collection?
7. **Compute and learning curve:** Which experiments should be removed or simplified for three students with introductory ML experience and intermittent GPU access?
8. **Revisions:** Recommend a minimal coherent scope, an improved contribution table, strongest necessary baselines and explicit success/failure criteria. Explain changes rather than adding complexity by default.

Do not invent access, class counts, published results, satellite fidelity or performance targets. Distinguish evidence-backed findings, design recommendations and unresolved questions. If the three contributions are insufficient, say so and identify the smallest defensible redesign.

## 13. Related workspace material

- [Research module and team criteria](../../research-module-and-team-criteria.md): governing team/resource context; the user waived the avoid-crime preference for this project.
- [Earlier X48 literature and feasibility report](../../research-discovery/reports/gaps/x48-satellite-vessel-behaviour-from-synthetic-sequences.md): useful background and references, with an older real-evaluation-first decision gate.
- [Four-page beginner project PDF](archive/satellite_vessel_behaviour_project_brief.pdf): introductory explanation and study tables; created before the revised simulation-first workload decision.
- [Review response and revision decisions](x48-review-response-and-revision-log.md): reasoning for accepting, modifying or declining the two reviews' suggestions.

**Current assessment:** Simulation-first remains the approved starting direction. This revision makes the three investigations more attributable and their evaluation more testable, but does not certify novelty or dataset adequacy. The immediate priority is a bounded Brest data/observation pilot and a precise nearest-neighbour comparison, followed by the simplest experiments capable of answering each student's question.
