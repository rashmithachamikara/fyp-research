[← Research candidates](../research-candidates.md)

# Vessel Movement Behaviour Recognition Using AIS-Driven Synthetic Optical Satellite Image Sequences

**ID:** X48 · **Area:** Simulated optical satellite sequences, vessel behaviour recognition, compact temporal ML · **Status:** Ready for a bounded feasibility pilot; three-person research scope remains conditional on data and contribution depth.

**Updated:** 15 November 2026, revision 5. Incorporates the removal of the short-clip cap, additional contribution candidates and the latest proposed workload. Revision 5 incorporates the external revision-4 review: bounded package contracts, wake controls and package-specific splitting. This is a plan, not an implemented result or exhaustive novelty audit.

> **Current scope:** Simulation-first, with variable-duration episodes and optional later real verification. Real clip length does not cap simulation duration. The [workload brief, revision 5](../../../projects/x48/x48-simulation-first-workload-and-review-brief.md) is the current experimental specification. The latest three-member allocation remains proposed pending pilot evidence and team/supervisor selection.

Supporting documents and the historical project PDF are organised in the [X48 project directory](../../../projects/x48/README.md).

## 1. What the project would do

AIS (Automatic Identification System) provides recorded vessel positions and movement information. The project uses those paths to generate **synthetic optical satellite-style image sequences**, then trains models to recognise observable movement from the images or tracks extracted from them. The intended classifier inputs exclude the vessel's AIS messages; the simulator keeps reference positions and labels separately for evaluation.

The proposed research allocation is **A: visual–motion fusion**, **B: intermittent-observation learning**, and **C: interaction recognition under identity uncertainty**. Local manoeuvres, longer repeated patterns and multi-stage interactions are possible targets when adequately supported. Different class lists alone are not three research contributions.

The core chain is: **recorded AIS → source-supported operational labels → timestamped synthetic optical frames → detector/tracker → behaviour models → held-out synthetic evaluation**. Real-video verification may be added later. Correctly spaced frames can suffice; smooth cinematic video is unnecessary. A 2D renderer is the starting choice, and generative AI is not required. A rendered sequence is an assumed observation of the reference path, not a new real observation between AIS samples.

The target is observable movement, not actual intent, fishing gear use, cargo transfer or illegality. “Approach” is measurable relative motion; “transfer” needs independent evidence. The initial results concern simulated observations of recorded or explicitly procedural paths. Generalisation to real imagery or genuinely AIS-silent vessels remains unverified until a suitable independent evaluation is added.

## 2. Research question and contribution to establish

**Working objective:** Develop and evaluate vessel movement behaviour classifiers using AIS-driven synthetic optical satellite image sequences under varied observation conditions.

**Question:** When do visual–motion fusion, gap-aware temporal learning and association-aware interaction models improve recognition under variable-duration and intermittent simulated observations, relative to strong alternatives given matched information and budgets?

**Candidate contribution:** Three attributable method investigations, with shared image-generation/extraction controls. Observation schedules are experimental assumptions; longer simulations are not evidence of real satellite coverage.

**Novelty remains conditional.** AIS classification, sparse/compressed-track event recognition, synthetic maritime imagery and satellite snapshot activities already exist. Different behaviour lists, another renderer or generic robustness experiments alone are insufficient. Removing mandatory real verification also removes synthetic-to-real improvement as an initial contribution; a potential gap in a full real-transfer pipeline cannot be claimed as a completed simulation-only contribution. Each student needs a precise comparison with the closest studies and a specific attributable finding. A well-supported baseline win or null result may still be useful.

## 3. Prior studies: what is already done

| Study | Actual result/task | Relation to this proposal |
|---|---|---|
| [Li et al., SAT-MTB, *IEEE TGRS* (2023)](https://csu.cas.cn/gb/kybm/sjlyzx/gcxx_sjj/sjj_wxxl/202211/t20221121_6551405.html) | Public satellite-video benchmark: 249 videos, more than 50,000 frames, aircraft/ship/vehicle/train categories, framewise boxes/masks for detection, tracking and segmentation. | Real video **exists**, including ships. The stated annotations are not turning, loitering or approach labels; ship-only sequence count, length and event coverage need auditing. |
| [SVSDet, *IEEE JSTARS* (2024)](https://doi.org/10.1109/JSTARS.2024.3359252) | Fine-grained **ship type** recognition in satellite video, evaluated on SAT-MTB and ShipRSImageNet. | Proves a video-based vessel category task, not motion behaviour. A yacht/speedboat label is not an approach/turn label. |
| [MP2Net, *IEEE TGRS* (2024), official code](https://github.com/DonDominic/MP2Net) | Detects and tracks moving objects in satellite video, including ship experiments on SAT-MTB. | Reusable tracking precedent and possible baseline. Tracking identity across frames is a necessary input to movement classification, not the final behaviour output. |
| [Chen et al., OOTB, *ISPRS JPRS* (2024)](https://github.com/YZCU/OOTB) | 110 satellite-video tracking sequences / 29,890 frames including ships, manually annotated oriented boxes and tracking attributes. | Another real ship-video source. Tracking challenge labels are **not** verified maritime activities. |
| [Pitsikalis et al., composite maritime event recognition, DEBS (2019)](https://arxiv.org/abs/1903.03078) · [dataset](https://zenodo.org/records/2557290) | Produces many rule-recognised events on AIS signals (for example, loitering and proximity-related events). | Can supply weak event definitions/labels for trajectories; cannot serve as independent truth that a synthetic-image model recognizes real-world activities. |
| [He et al., UnityShip, *Remote Sensing* (2021)](https://www.mdpi.com/2072-4292/13/24/4999) | Large synthetic overhead ship-image dataset for ship recognition. | Establishes synthetic overhead vessel imagery. Does not test temporal movement events learned from AIS-driven sequences. |
| [Ribeiro et al., MarSyn, *Sensors* (2022)](https://www.mdpi.com/1424-8220/22/21/8090) | Blender-generated maritime surveillance video for instance segmentation, evaluated alongside aerial footage. | Establishes that synthetic **maritime video** can be useful, but the viewpoint is UAV and the target is segmentation, not orbital movement classification. |
| [Liu & Wakabayashi, RedNavi, *Sustainability* (2022)](https://www.mdpi.com/2071-1050/14/19/12572) | Builds 3D sea scenes using incoming AIS for navigation/visualisation. | Demonstrates AIS→scene rendering, but not training or real-satellite-video behaviour recognition. |
| [SatSAM2 / MVOT, preprint (2025–26)](https://arxiv.org/abs/2511.18264) | Creates 1,500+ synthetic satellite-video sequences and studies object tracking. | Synthetic satellite-like video is established outside this exact maritime behaviour question. Public availability and suitability of the announced dataset should be checked before dependence. |
| [Ballinger, ship-to-ship activity from PlanetScope imagery (2024)](https://arxiv.org/abs/2404.07607) | Uses optical satellite **snapshots** and AIS cross-reference to detect ship-to-ship configurations. | Strong adjacent event-recognition precedent. It studies spatial arrangements in images, not a temporal motion classifier from continuous ship video; event labels also have AIS-derived limits. |
| [Grasso et al., Sentinel-2/AIS ship classification (2019)](https://www.eurasip.org/Proceedings/Eusipco/eusipco2019/Proceedings/papers/1570532157.pdf) | AIS-associated Sentinel-2 crops support image classification including a speed-related target. | A single-image motion-state precedent. This narrows any claim that “satellite imagery has never classified behaviour,” but does not solve time-sequence turn/approach/loitering. |
| [Snapir et al., fisheries classification from Sentinel-1 SAR detections, *Remote Sensing* (2019)](https://www.mdpi.com/2072-4292/11/3/353) | Trains a random forest on AIS-derived position, estimated vessel length, distance to shore and time to identify **fishing-vessel type**, then applies it to SAR detections. Reports 58% precision for the fishing class on AIS evaluation and compares satellite count trends with AIS-derived maps. | A real AIS→satellite-detector transfer precedent, but **not image-sequence behaviour recognition** and not evidence that an individual detected vessel is actively fishing. |
| [Fridman et al., *Satellite Detection of Moving Vessels in Marine Environments*, AAAI (2019)](https://ojs.aaai.org/index.php/AAAI/article/view/4998) | Predicts vessel movement from AIS to choose future satellite observation windows. | Satellite/AIS movement prediction exists. Its predictive input is AIS, and the question is where/when to observe, not image-only recognition of an observed vessel's movement class. |
| [SatRMOT project and dataset](https://satrmot.github.io/) | Reannotates satellite-video tracking datasets with natural-language references involving motion direction/status, position and context; reports 523 videos and a ship-category expression subset. | A closer **motion-description** precedent than tracking alone. Its expressions are for referring to tracked objects, not the proposed operational maritime event classes. Audit ship expressions and source-video overlap before claiming a distinct benchmark. |
| [Chen et al., AIS movement classification, *Ocean Engineering* (2020)](https://doi.org/10.1016/j.oceaneng.2020.108182) | CNN classification of static, normal navigation and manoeuvring from AIS trajectories. | Relevant individual-movement precedent; individual movement classification itself is established. |
| [Zhang et al., loitering detection and classification, *Ocean Engineering* (2022)](https://doi.org/10.1016/j.oceaneng.2022.111852) | Loitering detection and four trajectory-shape classes from AIS. | Direct neighbour for the longer-pattern alternative; the proposed difference must concern supported partial observations and equal-history comparisons. |
| [CNN-Lite, *JMSE* (2025)](https://www.mdpi.com/2077-1312/13/12/2327) | Mooring, anchoring and sailing classification using AIS trajectory images. | A drawing of a trajectory differs from a rendered satellite scene, but the behaviour-learning task is an established precedent. |
| [Al-Falouji et al., robust trajectory representations, *JMSE* (2026)](https://www.mdpi.com/2077-1312/14/5/507) | Robust/uncertainty-aware representation baselines and behavioural clustering; vessel type is an encoder-selection probe. | Narrows broad robustness claims without establishing duplication of the variable-duration image-derived task. |
| [Guo et al., encounters from compressed trajectories, *Ocean Engineering* (2026)](https://doi.org/10.1016/j.oceaneng.2026.125198) | Encounter identification with information-degradation and reliability analysis. | B must distinguish visual tracking/identity and candidate-pair failures from compression alone. |
| [Xu et al., wandering trajectory extraction/classification (2024)](https://zghh.cinnet.cn/en/article/doi/10.3969/j.issn.1000-4653.2024.02.001) | Douglas-Peucker extraction and four wandering shapes classified using ResNet50. | C needs a partial-visibility/model comparison beyond relabelling trajectory shapes. |
| [Mayra et al., recreational vessel detection, *Remote Sensing of Environment* (2025)](https://doi.org/10.1016/j.rse.2025.114791) | Sentinel-2 small/recreational vessel detection; 8,768 annotations; reported test F1 0.863. | Small-boat detection in free optical imagery is established. Boxes can include wakes; the result is not a universal vessel-size guarantee. |

Recent AIS-labelled [Sentinel-2 ship-type classification](https://www.sciencedirect.com/science/article/pii/S0029801826025382) reinforces that using AIS to label optical images is established. The initial claim should concern measured recovery of behaviour under declared simulated observations. Real-image transfer requires separate evidence if pursued later. The sources are a starting set, not proof that no exact predecessor exists.

## 4. Candidate datasets: core simulation inputs and optional real verification

| Dataset | What it contains / best role | Missing piece or caveat |
|---|---|---|
| **Preferred: [original Brest AIS release, Ray et al.](https://zenodo.org/records/1167595)** | Recorded paths and simultaneous groups from the same six-month setting as the composite-event study. The release lists a separate 201.4 MB AIS archive; inspect `nari_dynamic.csv`. | Published availability is confirmed; local download/parsing, source cadence, cleaning, component licences and retained class counts remain pilot tasks. Original positions are preferable to compressed synopses for checking local-motion motion. |
| **Paired candidate: [Composite Maritime Events](https://zenodo.org/records/2557290)** | About 4 million rule-recognised events over six months near Brest; event definitions/intervals may locate useful segments in the original position data. | Validate vessel IDs, times/time zones, preprocessing and interval boundaries before joining. Labels are operational rules, not complete independent truth. Long-event labels do not automatically describe a short rendered fragment, and not all proposed classes are supplied. |
| [US Marine Cadastre AIS](https://marinecadastre.gov/ais/) | Optional larger-track background source. | The [2025 product documentation](https://catalog.data.gov/dataset/nationwide-automatic-identification-system-2025) states one-minute filtering. Denser rendering cannot establish second-level manoeuvres between those points. Audit other years separately. |
| [Danish Maritime Authority historical AIS](https://www.dma.dk/safety-at-sea/navigational-information/ais-data) | Fallback if usable Brest subsets are inadequate. | Actual download, terms, per-vessel cadence and simultaneous-event support remain to be tested; archive existence does not guarantee dense examples. |
| Procedurally generated trajectories | Controlled stress cases or rare geometries. | Label their provenance and report separately from recorded AIS. Procedural-only results require narrowing the AIS-driven claim. |
| [SAT-MTB official page](https://csu.cas.cn/gb/kybm/sjlyzx/gcxx_sjj/sjj_wxxl/202211/t20221121_6551405.html) · [download listed by its authors](https://zenodo.org/records/15253996) | Primary candidate **real optical satellite video**. Overall 249 videos and >50,000 frames; framewise object annotations include ships. | Download record could not be opened by this check, although the official page lists it. Inspect actual archive, licensing, ship-sequence durations, multiple-ship encounters, time metadata and annotation quality. No stated movement-event labels. |
| [OOTB repository](https://github.com/YZCU/OOTB) | Alternative real satellite-video ship tracking source (110 total sequences, 29,890 total frames). | Not all sequences are ships. Oriented boxes/tracking attributes are not behaviour labels. Download links and usable ship count must be checked. |
| [SatSOT official page](https://www.csu.cas.cn/gb/kybm/sjlyzx/gcxx_sjj/sjj_wxxl/202106/t20210607_6080256.html) | Additional real single-object satellite-video tracking examples, including some ships. | Small ship subset; no verified event labels. |
| [VISO dataset/code](https://github.com/QingyongHu/VISO) | Satellite-video tracking benchmark with moving objects; possible extra visual domain test. | Verify actual ship representation and access before using; it is not an activity-labelled corpus. |
| [AIR-MOT, TGraM repository](https://github.com/HeQibin/TGraM) | Satellite multi-object tracking videos; repository lists 70 released videos and an [updated 100-video link](https://github.com/HeQibin/TGraM/issues/9). | Its classes and ship-specific event coverage must be inspected; tracking labels do not automatically become movement-event labels. |
| [SatRMOT](https://satrmot.github.io/) | Reannotations of SatVideoDT, SAT-MTB-MOT, AIR-MOT and VISO with language descriptions of tracked objects; ship expressions may help locate candidate motion examples. | Not independent source footage if combined with its component datasets; expression count is not a count of unique ship events or validated loitering/encounters. |
| [MMDEC, Zenodo](https://zenodo.org/records/17491518) | Co-located AIS and Sentinel-1 **SAR acquisitions** in the English Channel region over three months; useful for a separate snapshot/matching analysis. | Not optical video and not a dense ship-by-ship motion-event benchmark. Do not describe repeated satellite acquisitions as continuous frames. |
| [FUSAR-Ship, Fudan University](https://emwlab.fudan.edu.cn/resources/list.htm) | Over 5,000 Gaofen-3 SAR ship chips associated with AIS; useful for a separate SAR snapshot/ship-recognition branch. | Static SAR chips, not optical video or temporally labelled behaviour. The AIS association does not make it a movement-sequence benchmark. |
| [Sentinel-2 multispectral vessel boxes matched to AIS](https://zenodo.org/records/15571607) | AIS-linked optical snapshot crops for appearance/resolution/domain checks. | Single images; no continuous motion labels. |
| [Ship-S2-AIS, Zenodo](https://zenodo.org/records/7229756) | Roughly 13,000 Sentinel-2 tiles from 29 products, AIS auto-labelled and manually checked, useful as adjacent detector/type data. | **Files are restricted** despite the public record; unsuitable as an assumed core dataset. Snapshots, not video. |
| [Global Fishing Watch Sentinel-2 vessel detections](https://zenodo.org/records/20762421) | Real detection catalogue and metadata for broad optical context. | Detections at satellite acquisition times, not continuous identity-labelled ship videos or gold movement events. |

The [Brest dataset paper](https://doi.org/10.1016/j.dib.2019.104141) links the original position data and the derived event ecosystem. The remaining concern is suitability and alignment, not whether an underlying AIS archive exists. For interaction examples, preserve simultaneous recorded groups; artificial combinations of unrelated tracks are simulated encounters, not recorded interactions.

**Real-footage datasets above are optional.** No checked source yet secures real ship video, matching AIS and independently verified labels for all proposed behaviours together. SAT-MTB/OOTB might support a narrower image-track-based reference, but only for visibly represented events and adequate durations. This limitation does not block the approved simulation-first start.

**AIS labels have a specific strength and limit.** The [Composite Maritime Events paper](https://cer.iit.demokritos.gr/publications/papers/2019/pitsikalis-CERMM.pdf) was peer reviewed and checked selected first-month recognized events with expert feedback. For example, its expert-feedback table reported 52 true positives and 2 false positives for `rendezVous`. The authors could not calculate recall without complete ground truth; loitering was not among the expert-checked classes. Its event rules can train a synthetic-image model or provide a **rule-agreement test**, but they cannot independently verify what real satellite footage shows. Apply equivalent rules to AIS paired with a real image only when an actual time/location match exists; do not join unrelated Brest events to SAT-MTB clips.

## 5. Simulation-first study design

1. **Inspect a bounded Brest subset first.** Check positions, timestamps and event alignment; count candidate behaviours and independent vessels/voyages before large-scale generation. Do not assume event coverage from the size of the archive.
2. **Define supported movement labels.** Specify speed/displacement changes, relative motion and repeated-pattern evidence. Freeze reference definitions before final experiments. Scores against rule-derived labels measure recovery of operational definitions, not confirmed intent or activity.
3. **Partition before sampling and rendering.** Use the package-specific vessel/time protocols in Section 7. Keep all windows and altered renders attached to their source group; preserve genuine simultaneous groups for interactions.
4. **Generate a simple observation pipeline.** Start with 2D top-down ship sprites on sea backgrounds, consistent appearance through each clip, declared camera geometry, blur/downsampling and bounded image variation. Use a small pretrained detector and lightweight tracker rather than training detection from scratch. Export reference boxes/masks, true IDs and timestamps separately from model inputs.
5. **Compare observation levels.** Use perfect reference tracks for sanity checks, corrupted-coordinate observations for controlled experiments, and detector/tracker outputs from rendered images for the simulated image-pipeline test. If image extraction is absent, report a simulated track study rather than demonstrated image-sequence classification.
6. **Investigate the three proposed method packages.** A uses baseline image features and observed tracks; B uses cached tracks and timestamps; C uses baseline candidate associations. Keep encoders and temporal models compact, and freeze shared inputs for independent comparisons before integration.
7. **Test held-out simulation settings and reliability.** Measure error, coverage and tracking failures under changed observation conditions. Real verification/adaptation may be added later using separate development and final test footage.

### 5.1 Declared observation contract

These are proposed experimental settings, not validated sensor parameters. There is no duration cap inherited from real video products. Choose source-supported episode lengths and model windows separately; measure resource costs before scaling.

| Item | Core setting and limitation |
|---|---|
| Physical duration | Choose bounded duration bands after auditing the target behaviours and source AIS. Longer episodes are in scope; preserve physical time and distinguish episode length from recorded clip length. |
| Source cadence/support | Inspect received AIS gaps. Use task-specific support with recorded points bracketing scene boundaries and limits on boundary offsets/internal gaps. Counts alone are insufficient. Interpolated motion is explicitly assumed. |
| Frame interval | Initially one rendered frame per second; compare 2- and 5-second intervals on matched scenes. Denser frames add no new recorded AIS evidence. |
| Pixel sampling/field | Start at 2 m/pixel over a fixed 1,024 m square field, giving 512 x 512 pixels. Test 1/2/4 m per pixel only with the same physical field and declared raster sizes/resizing. Blur and contrast also affect effective resolution. |
| Camera/calibration | Fixed registered view and declared pixel-to-metre mapping first; registration perturbations are stress tests. A vessel-centred camera must supply/estimate its motion explicitly. Hidden reference camera motion is not an ordinary model input. |
| Visibility | Specify task-dependent maximum visible gap/minimum evidence. A vessel leaving the field is censored; do not silently move the camera or remove the loss from coverage reporting. |
| Decision timing | Primary predictions use currently available trailing windows. Online delay measurements require causal filtering and no future-assisted interpolation/track repair; retrospective whole-clip results are separate. |

Long continuous observation is a declared simulation assumption, not a demonstrated satellite capability. Process episodes in bounded chunks, preserving timestamps and necessary state. Declare camera motion, field exits and coverage. Do not compress time or interpolate unsupported manoeuvres to create activity evidence.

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

### 5.2 Source eligibility, stationary motion and ambiguity

The [US Coast Guard Class A documentation](https://www.navcen.uscg.gov/ais-class-a-reports) describes reports every 2-10 seconds underway and every three minutes at anchor. These are not guaranteed received intervals in Brest or a rule for all AIS device classes. A universal six-points/ten-second-gap filter could disproportionately remove stationary examples; measure this rather than assume it happens.

- **Local motion:** For turning/deceleration, require original recorded displacements before and after the change and adequate boundary/gap support. Treat sustained near-stationary motion separately from deceleration-to-stop. Sparse agreeing endpoints do not confirm continuous stationarity; omit/narrow that target or label a constant-position stress simulation as assumption-based.
- **Interactions:** Both vessels need overlapping supported intervals, with recorded evidence for the relevant relative-motion phase. Close interpolated endpoints alone are insufficient.
- **Repeated patterns:** Each claimed reversal/repetition must be supported by successive recorded displacements in the episode. A large point count cannot compensate for a gap over the decisive manoeuvre. Plot timestamps, positions, candidate labels and ambiguous examples during the pilot.

Freeze task-specific limits after development inspection. Report candidate/retained/excluded counts and reasons by candidate behaviour and available vessel category/device class, including unknown metadata, plus unique vessels, voyages and final independent groups. Pre-filter labels may be provisional where evidence is weak. Offline reference generation may use bracketing points; future AIS must not enter online classifier features.

Keep **abstention** separate from movement labels. Identify incomplete/ambiguous reference windows and report error versus answered fraction (coverage), including per-class coverage. Rejecting a hard case is not automatically a correct extra class. Full-path labels must not silently turn short-window recognition into hidden-activity prediction.

**Compute boundary:** One AIS source/region, one 2D renderer, one shared detector/tracker, cached outputs and compact temporal models. No graph model, diffusion generator, high-fidelity SAR simulator or broad architecture search in the core. A richer renderer requires a measured justification; injected noise/identity errors must not be described as naturally produced by image extraction. SAR remains a separate modality with different imaging physics.

## 6. Sentinel-2 snapshots versus satellite video

The supplied **“Reading ship behaviour from free satellite photos”** PDF proposes a **different, narrower study**. Its input is one Sentinel-1 SAR or Sentinel-2 optical image crop, not a sequence; its proposed outputs are parked/slow/underway, single/alongside/nearby, and confidence or “I don't know.” It would match ships in free coastal satellite images to AIS at acquisition time, derive weak motion/proximity labels, train a small image model and test on unseen regions. Its illustrative pilot asks whether enough images align with AIS within roughly 15 minutes, whether clear encounter examples exist and whether two large nearby ships remain visually separable. Those are **proposal assumptions to test**, not established dataset facts or validated thresholds.

That alternative snapshot plan suggested three different member studies: (1) motion-state recognition against wake/physics-based speed estimates; (2) alongside/nearby recognition and its resolution-dependent size limit; and (3) AIS label-error, region transfer and confidence. These are not the current workload in Section 8. The current sequence project adds temporal motion and tracking in simulation, with real transfer optional later. If a behaviour is unobservable at the declared duration, synthetic video does not remove that limitation.

Sentinel-2 snapshots can support vessel detection, rough type, wake/speed cues and spatial arrangements in certain conditions. They generally cannot reconstruct an individual ship's short turn, approach or loitering history from revisit-spaced acquisitions. A single image may weakly suggest motion; it does not show a trajectory through time. At 10 m pixels a 100 m ship occupies only about ten pixels along its length; very small boats may occupy one or two pixels. Sentinel-2 optical images are cloud-limited; Sentinel-1 SAR works in cloud/night but is a different visual domain. The [Sentinel-2 band-offset speed study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6651096/) and [single-image AIS-linked classification](https://www.eurasip.org/Proceedings/Eusipco/eusipco2019/Proceedings/papers/1570532157.pdf) are important precedents for the narrower motion-state claim. [Ballinger's PlanetScope encounter study](https://arxiv.org/abs/2404.07607) is a close precedent for the alongside claim, although it used commercial imagery.

The snapshot proposal's phrase “parked (anchored or moored)” is too strong if based only on speed or a single image: slow motion, drifting, docking and anchoring can look similar. Its suggested close-and-slow AIS encounter rule is also a **derived event definition**, not a confirmed meeting or transfer. The Brest composite-event labels were expert-checked only for selected recognized examples, not fully independently verified for all activities. Train/test region separation, AIS/image timing-error audit, cloud filtering and vessel-size breakdown would be essential. A freely downloadable, adequately large **alongside** image test set has not yet been secured.

The current proposal needs source-supported AIS paths and an explicit simulated sampling regime. Real sequences become necessary only for a later real-verification claim. A few correctly spaced frames may support a turn/approach, while a longer event needs a longer observation. Neither synthetic continuous video nor a large video model repairs missing information in Sentinel-2 revisit-spaced snapshots. The [Copernicus mission documentation](https://sentiwiki.copernicus.eu/web/s2-mission) describes the nominal multi-day revisit regime.

## 7. Evaluation and claim boundaries

### 7.1 Fair comparisons and complete denominators

| Comparison | Specification |
|---|---|
| Oracle rules | Rules on perfect reference tracks check label implementation; they are not a meaningful competitor to outperform when those rules define truth. |
| Main rules baseline | Tune prediction smoothing, persistence and thresholds on development data while reference label definitions stay frozen. Keep raw-track rules as a diagnostic. |
| Learned baselines | Feature classifier and compact temporal model given comparable observations, maximum history and quality/context information. Give the same observable quality variables to relevant competing models. |
| Rendering value | Match source paths, class mix, training volume, feature access and tuning budget for parametric-noise versus rendered-error training. Test both on the same held-out rendered detector/tracker outputs. Include temporally correlated noise so simple jitter is not the only comparator. |
| History and observation budget | Match histories for A's fusion and C's association comparisons. For B, separate fixed-model schedule degradation from improvements due to schedule-aware training; include equal-budget schedule comparisons. |

Measure error correlation, size-dependent misses, fragmentation, merged detections and identity switches against simulation references. Rendering may provide useful structured failure diagnostics without increasing accuracy. If it adds neither useful error structure nor a useful comparison, simplify and explicitly reframe the result as a simulated track-observation study. A win on one renderer does not establish real-image transfer.

Select C's pairs from observed tracks with a development-set gate, including unrelated nearby pairs and scenes without target events. All methods use the same candidates. Report candidate recall, conditional classification and **end-to-end recall including entirely missed vessels, pairs and events**. Freeze reference matching/event eligibility; report censored and incomplete cases rather than dropping them silently.

### 7.2 Package-specific partitions and uncertainty

**Primary claims and partitions differ by package.** Keep one source manifest, but do not force an unseen-vessel claim onto all experiments.

- **A and B:** retain the fixed-seed 70/15/15 vessel split for single-vessel source episodes, with all windows/renders inheriting their vessel partition. Any multi-vessel image used in this experiment must satisfy its declared partition rule; report excluded mixed-partition scenes. Use vessel-grouped paired bootstrap intervals, with all episode variants kept together.
- **C:** use a chronological primary split, provisionally the first four source months for training, the fifth for development and the sixth for testing, subject to verified coverage and class counts. This tests later-period performance and permits familiar vessels; it does not establish unseen-vessel generalisation. Freeze dates before model evaluation. Do not adjust dates after examining test performance.
- Before splitting, define complete source-event/encounter episodes. Exclude episodes crossing a temporal boundary and report them; do not put fragments of the same event in different partitions. Apply a boundary guard at least as long as the largest feature/label context and association lookback. No context, interpolation or state may cross that guard. Fit preprocessing, calibration and selection thresholds using training/development only.
- For C's uncertainty, group complete events into consecutive, non-overlapping temporal blocks; choose and freeze block duration using development event lengths and dependence diagnostics. Exclude and count events straddling block boundaries. Keep all windows, actors, corruptions and renders of an event in its block. Resample the same test blocks for paired comparisons. Report block counts, repeated-vessel overlap and sensitivity to a longer block size: time grouping does not guarantee independence. If too few blocks remain or dependence spans the available test period, report descriptive results and uncertainty limitations rather than frame-level intervals.
- Audit the original all-actors-same-vessel-partition option for C as an optional unseen-vessel secondary test, only if independent encounter support permits. Under independent 70/15/15 assignment, two-vessel scenes have expected total retention 53.5% and test assignment 2.25%; three-vessel scenes have 34.975% and 0.3375%. These are probability calculations, not measured Brest counts. Do not promise that a co-occurrence-component split avoids giant components.

Report per-class source episodes, unique vessels, exclusions, temporal blocks or vessel groups and their sizes. No arbitrary minimum of a few hundred scenes substitutes for independent support and adequate precision. An integrated final test must declare its generalisation target and keep its source observations out of every component's training; package-specific scores are not interchangeable integrated-system evidence.

Hold out appearance assets and selected observation conditions separately. All variants inherit the source split, not a random frame split. The pilot must freeze the manifest, partitions and uncertainty units before final experiments.

### 7.3 Metrics, decisions and valid claims

- Report macro-F1, per-class precision/recall and confusion matrices. Declare point-estimate weighting so dense overlap does not masquerade as independent evidence. For events, report false alerts per scene-hour, onset delay and recall together; include tracking failures and per-class abstention coverage.
- Choose one primary comparison/metric per student and a development-justified smallest useful difference. Use paired 95% intervals for the difference from the package-specific grouped resampling protocol when support permits. Separate confidence-interval overlap is not a superiority test; few groups/blocks may make estimation inconclusive.
- Use one-factor comparisons and initially at most three planned combined stress conditions for cadence, duration, pixel scale, missed observations, identity errors and registration. Other comparisons are exploratory.
- A baseline win or supported null result is valid research. A wide interval is inconclusive, and non-significance alone does not establish equivalence or prove rules suffice. Practical equivalence requires prespecified bounds and adequate precision.
- Synthetic results establish recovery of the specified operational labels under tested assumptions. They do not establish real-satellite performance, actual activity/intent, accuracy for every AIS-silent vessel or illegal-vessel detection. AIS-free classifier input demonstrates an information boundary, not population generalisation. Physically small boats and pixel-small targets need separate definition/evaluation.

Optional real calibration requires reference tracking annotations to estimate true errors; predictions alone are insufficient. Behaviour labels are unnecessary for this limited calibration task. Keep calibration/development clips separate from any later final verification, and account for reused source videos across benchmarks.

### Revision 5: bounded package contracts

**A — visual evidence, not a guaranteed wake benefit.** Treat wake presence, persistence, contrast and visibility as experimental factors. Compare no-wake, varied-wake and held-out wake settings; isolate orientation/appearance cues and include a strong track-history baseline. Generate visual effects from declared motion/scene variables, never directly from the class label. Show whether fusion gains survive changed renderer assumptions rather than merely reading a persistent drawn path. This is not a claim of physically validated wake simulation. Real clips may inform ranges if accessible, but a qualitative inspection alone is not calibration. A owns the shared rendered-versus-parametric-noise comparison and error diagnostics, using fixed downstream baselines; B and C supply their relevant task metrics.

**B — track-level primary study with explicit identity assumptions.** Sample timestamped recording bursts from source-supported AIS episodes, then apply declared coordinate noise, misses and fragmentation. The primary recognition comparison assumes observations have been associated with the same vessel; this is a conditional/oracle association assumption, not demonstrated reacquisition. Hide MMSI and clean positions from model inputs. Run a separate bounded sensitivity experiment with estimated or injected association errors, clearly distinguished. B does not solve scene coverage or identify which vessel to reacquire after 30–60 minutes.

The 1,024 m image field applies to local rendered tests, not to B's long-gap track-level experiment. B's main claim is simulated intermittent-track recognition. A small rendered-image subset checks whether conclusions persist with image-derived errors; it must declare fixed-region exits or tiled/registered coverage, and cannot silently centre a camera on the reference vessel. If the subset is infeasible, retain the track-level result and narrow the claim. Track-level experiments remain meaningful AI research, but should not be described as end-to-end satellite-video performance.

**C — bounded interaction study with a failure gate.** Begin with within-recording encounters and short interruptions; 30–60-minute re-identification is an optional stress condition, not a mandatory new tracking system. Use a fixed detector/tracker and observed candidate pairs. Measure identity switches, fragmentation, misses, vessel pixel size, density and occlusion before developing the proposed association model. Include difficult but declared scenes rather than assuming clean renders naturally generate errors. If naturally occurring errors are scarce, injected errors support only a controlled robustness claim; assess whether that supports sufficient contribution depth before committing. Compare with a stronger tracker baseline so improved tracking alone is not mistaken for a novel interaction method.

**Shared implementation and resource limits.** Test a pretrained detector before deciding whether to fine-tune; fine-tuning is conditional, not a guaranteed requirement or automatic research contribution. Each member has one primary comparison and bounded secondary diagnostics. The 17-item register is a record of alternatives, not required work. Formal equivalence testing is optional; without it, report uncertainty and avoid claiming equivalence from a non-significant result. Optional annotated real-video checks can improve appearance/error calibration, but remain outside the simulation-first completion requirements and cannot verify unsupported activity labels.

## 8. Three connected research contributions

The current **proposed allocation**, pending the feasibility pilot and team/supervisor selection, divides research by failure mechanism rather than merely by behaviour class. It replaces the earlier A/local, B/pairwise, C/short repeated-pattern allocation as the working recommendation.

| Member | Research question and bounded method | Independent comparisons and deliverables |
|---|---|---|
| **A: Visual–motion fusion** | Does combining image features with observed trajectories improve individual movement/activity recognition when tracks are sparse or ambiguous? Train a compact image encoder or adapt a pretrained encoder, then fuse cached visual features with a small temporal model; vary and hold out wake settings. | Tracks only, images only and fusion on identical observations; matched training/tuning effort; ablate fusion, appearance and motion cues. Measure macro-F1, calibration, compute and performance by observation quality. Hold out appearances/assets and test shortcut sensitivity. |
| **B: Intermittent-observation learning** | Can a gap-aware temporal model retain useful evidence across recordings better than ordinary sequence models? Use timestamps, gap indicators and a bounded stateful model on track-level observations with explicitly assumed association; study recording duration and revisit interval separately. | Fixed model under degraded schedules, then a separately reported schedule-trained model; tuned rules, ordinary temporal and missingness-aware baselines. Report complete-event recall, missed events, delay, classification, coverage and compute at equal observation budgets. A degradation plot alone does not replace the model investigation. |
| **C: Interaction recognition under identity uncertainty** | Can bounded alternative associations reduce false interaction predictions when vessels cross or reappear after gaps? Train a compact pairwise model that uses association uncertainty. | Same observed candidates and tracker outputs for hard association, confidence-informed and uncertainty-aware models; oracle IDs diagnostic only. Measure event/stage precision and recall, false alerts, pair recall, identity errors and recovery after gaps. Include a probabilistic-event baseline. |

Each student owns one hypothesis, a method specification, trained/adapted model, tuned baselines, ablations, error analysis and a separately attributable result. Shared engineering includes source preparation, basic renderer, label definitions, detector/tracker, partitions, caches and prototype. Three papers or independent systems are not required.

**Dependency control:** A starts with baseline image crops/features and tracks; B starts with cached baseline tracks; C starts with baseline associations. Freeze those shared inputs for individual comparisons. Integrate proposed improvements only after individual evaluation, then remove each contribution in turn. B's main experiments should not depend on A's final fusion method, and C should not depend on B's proposed model.

**Targets:** choose a small source-supported set, such as turning/stopping, repeated motion and closing/co-moving/passing. Multi-stage approaching → remaining nearby → separating is conditional on full source support. Define stage intervals, overlaps and timing tolerances. More classes do not themselves establish novelty.

**Alternative allocations:** retain translation/motion-preservation as a possible replacement for A; retain longer-pattern hierarchical modelling as another alternative, with local versus episode-level hypotheses explicitly separated. Gaps in real footage no longer exclude sustained patterns. Select three packages, not every candidate below. The [extended gap review](../../../projects/x48/x48-additional-gaps-and-three-member-research-plan-2026-11-13.md) gives the earlier alternatives and methodological details; the allocation here incorporates the subsequent discussion of fusion and observation scheduling.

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

Simulation/translation and temporal consistency already have substantial precedent. Generic missingness handling, probabilistic maritime events, early classification and satellite observation planning also exist. See the [translation review](../../../projects/x48/x48-simulation-translation-literature-review-2026-11-13.md) and [additional literature review](../../../projects/x48/x48-additional-gaps-and-three-member-research-plan-2026-11-13.md). A specific mechanism and discriminating comparison are still required for each selected package.

### Additional classification targets and label limits

| Target | Potential source/use | Limit |
|---|---|---|
| Vessel type | AIS static metadata and labelled ship imagery | Metadata completeness must be audited; a fishing-vessel type does not establish current fishing. An arbitrary rendered hull is not a verified reconstruction of the AIS vessel. |
| Apparent fishing, anchoring, rendezvous or towing | Explicit operational definitions or existing activity annotations where available | Require task-matched source observations, durations and contextual inputs. Rule/model-derived labels remain weak evidence. |
| Anomaly | Learn a declared reference population and flag departures | Unusual is not illegal; evaluate separation from sensor/tracker errors and avoid only trivial injected anomalies. |
| Suspicious indicators | Specific measurable patterns, such as sustained proximity | Report the pattern, not inferred criminal intent. |
| Special operations | No broad verified label set identified | Needs a precise activity definition and suitable examples; not a core promise. |

[Global Fishing Watch apparent fishing documentation](https://globalfishingwatch.org/detailed-apparent-fishing-activity/) describes model-estimated activity; it is an optional candidate source, not an already joined dense trajectory dataset. [Vessel identity documentation](https://globalfishingwatch.org/datasets-and-code-vessel-identity/) describes registry/AIS-based type information. Existing availability does not establish matching timestamps, licence suitability or sufficient labels for this study. Composite Maritime Events remains the preferred event-definition companion to Brest; full-event labels must not be assigned indiscriminately to fragments.

## 9. Feasibility and go/no-go gates

### Revision-5 pilot decisions

1. **A:** Compare tracks-only versus fusion with no-wake, varied-wake and held-out wake cases. If gains depend only on one drawn trail setting, narrow the finding or reconsider the package. Assign a concrete rendered-versus-noise experiment to A.
2. **B:** Verify source-supported episode lengths for each schedule, implement the declared known-association track test, and report events missed between recordings. Confirm that the rendered subset has explicit coverage assumptions; lack of a feasible subset limits the claim rather than invalidating the track study.
3. **C:** Count complete encounters by period, apply chronological boundaries/guards, and inspect temporal-block support. Measure naturally occurring tracker errors and a stronger tracker baseline. If the mechanism or independent support is absent, revise C before full implementation.
4. **Shared:** Measure runtime/storage on available hardware; choose one primary comparison per student. Source counts and interval precision determine scope; no fixed example-count threshold or publication promise is used. Optional real calibration is attempted only if access, labels and resources permit.



**Decision: ready for a bounded feasibility pilot under the supervisor-approved simulation-first scope.** The three-person contribution remains conditional on data support, including A’s usable visual cues and C’s independent encounters, and on precise differentiation from prior work. Real footage is not required for the initial pilot. Its absence limits claims rather than automatically cancelling the agreed starting direction.

The project is planned around three students, approximately 6-8 implementation months and intermittent access to one modest GPU. Prototype rendering, extraction, training and storage must be measured rather than promised. A working interface demonstrates the research but is not a substitute for an individual contribution. The user waived the module's earlier avoid-crime preference for this project; no semantic illegality target is introduced.

### First 2-3 weeks: concrete pilot evidence

1. **Data:** Download a bounded original Brest subset, inspect positions/cadence and candidate event intervals, test ID/time alignment, and record terms. Show post-filter and post-split counts, task-specific eligibility, boundary coverage and the effect of cross-partition exclusions.
2. **Observations:** Show recorded-point evidence for retained labels, ambiguous fragments and long-pattern and interaction examples over their required histories. Do not replace missing evidence with interpolation or time compression.
3. **Compute:** Demonstrate a small 2D generation/extraction run, cache compact tracks and measure runtime/storage/model memory. MP2Net is a precedent, not a compulsory software dependency; installation cost is a pilot consideration.
4. **Research:** Each student identifies the nearest studies, one hypothesis, a primary fair comparison and a practical-effect criterion. Shared work must not be counted as three separate methodological contributions.

### Bounded continuation plan

| Stage | Shared milestone | Individual evidence |
|---|---|---|
| Months 1-2 | Versioned small dataset, generator, observation interface and baselines. | Supported task specification, split counts and initial comparison per student. |
| Months 3-4 | Stable extraction/evaluation and bounded observation-stress matrix. | Main fusion, intermittent-observation and interaction-uncertainty investigations. |
| Months 5-6 | Frozen synthetic tests and integrated demonstration. | Paired results, coverage, failure analysis and writing. |
| Months 7-8, if available | Replication/consolidation; optional real-data calibration or verification pilot. | Resolve weaknesses before adding scope. |

**Minimum deliverables:** Documented simulator/data manifest; three attributable task/model investigations; reproducible baselines; held-out synthetic tests with dependence-aware evaluation; integrated demonstration and explicit limitations. Simulation-only findings are a legitimate starting deliverable, not a validated general-purpose system for every real satellite-detected ship.

## 10. Current protocol and review history

- [Detailed simulation-first workload and review brief, revision 5](../../../projects/x48/x48-simulation-first-workload-and-review-brief.md): full task boundaries, observation assumptions, source support, partition/resampling algorithm and pilot requirements.
- [Review response and revision log](../../../projects/x48/x48-review-response-and-revision-log.md): accepted, modified and declined suggestions, targeted source checks and methodological assistance acknowledgement.
- [Research module and team criteria](../../../research-module-and-team-criteria.md): individual contribution, data and resource requirements.
- [Earlier four-page beginner PDF](../../../projects/x48/archive/satellite_vessel_behaviour_project_brief.pdf): literature/introduction reference; predates the simulation-first workload revisions and is not the current protocol.

This report and the detailed revision-3 brief now share the simulation-first direction. Future scope changes should update both; earlier real-verification-first conclusions in historical material do not override the supervisor's later decision.
