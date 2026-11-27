# Kaggle dataset audit results

Retrieved on 22 November 2026. File verification and report review completed on 23 November 2026. All 78 downloaded files match the verified ZIP archive byte for byte.

The [private Kaggle job](https://www.kaggle.com/code/rashmithachamikara/x48-brest-dataset-feasibility-audit) completed all scripted stages in **405.1 seconds**, about 6 minutes 45 seconds. The additional checks took 178.1 seconds. The downloaded ZIP passed its integrity check and contains 78 files, including the scripts, data manifest, summaries and plots. The run reproduced the original audit, passed its 100 interval spot-checks, and passed the new operation-count and nonnegative-motion checks. [Completion record](kaggle-results/x48-audit-results/run_status.json) · [Additional verification](kaggle-results/x48-audit-results/further_checks.json)

**Assessment.** The data support further exploration of individual movement and observation-frequency effects. Long, densely recorded sequences exist but involve fewer vessels. Pair-event and specialised-activity studies require careful treatment of small independent groups. Labels and timestamp support both need additional motion-quality and semantic checks before selecting training targets.

## 1. The number of labels overstates the number of separate activities

RTEC already generates a continuous interval for each stretch where its activity rule holds. Preserve the published start and end times as the reference labels. Five-minute grouping is an optional sensitivity analysis for repeated examples. A gap bridged for counting stays outside the positive label. Nearby intervals can also be assigned to the same evaluation partition while keeping their labels intact. [Original paper, section 2 and Table 2](https://arxiv.org/pdf/1903.03078#page=3)

Merging intervals of the same type, actors, context and value across gaps up to five minutes reduces 3,970,370 rows to **705,511 candidate groups**. With a 30-minute allowance, this becomes **369,269**. The grouping is an exploratory convention. Different behaviour labels still overlap, and adjacent groups can belong to the same voyage. These counts cannot establish statistical independence.

| Label | Original intervals | Groups allowing gaps up to five minutes |
|---|---:|---:|
| Changing speed | 777,154 | 132,143 |
| Stopped | 379,318 | 31,770 |
| Underway | 349,864 | 64,444 |
| Loitering | 7,125 | 5,953 |
| Rendezvous | 3,548 | 2,456 |
| Trawling | 432 | 410 |
| Tugging | 127 | 96 |

These are **before** filtering for adequate position support or suspicious jumps. They are a different population from the previous report's 60-second coverage counts. Chain-merging can create long groups from many short intervals, so the five-minute tolerance needs inspection before becoming a definition of an operation. [Grouping summary](kaggle-results/x48-audit-results/operation_counts_gap_300s.csv)

## 2. Most inspected motion is consistent, but some positions are clearly erroneous

For legs separated by at most five minutes, **7,973** imply speeds exceeding 100 knots. The largest example travels about **473 km in one second**, while both reported speeds are 14.7 knots. Such errors can create artificial turns, acceleration and encounters. The scripts flag these legs without removing them. A quality screen must be applied before measuring final training eligibility.

On a selected set of 5,136,435 moving legs with at least 20 metres displacement, at most 60 seconds separation, reported speed of at least two knots and implied speed at most 50 knots, the median difference between reported course and position-derived bearing is **0.96 degrees**. The 90th percentile is **5.77 degrees**. This supports further use of motion-derived direction within those conditions. At low speed, small position errors can dominate direction estimates. [Motion quality](kaggle-results/x48-audit-results/motion_quality.csv) · [Largest jumps](kaggle-results/x48-audit-results/largest_position_jumps.csv) · [Course comparison](kaggle-results/x48-audit-results/course_agreement.csv)

## 3. Short dense recordings have much broader support than long ones

A run ends when consecutive source reports exceed the specified gap. Each entry counts complete runs reaching the requested duration and the unique vessels represented.

| Minimum duration | Maximum gap 10 seconds — runs / vessels | Maximum gap 60 seconds — runs / vessels |
|---|---:|---:|
| 30 seconds | 755,707 / 1,550 | 160,400 / 2,829 |
| 1 minute | 91,814 / 765 | 103,600 / 1,857 |
| 5 minutes | 8,731 / 307 | 41,530 / 1,336 |
| 15 minutes | 1,796 / 116 | 20,180 / 1,039 |
| 1 hour | 64 / 20 | 7,147 / 667 |

A stricter gap threshold breaks a long trajectory into more short runs, explaining why the 30-second count can be higher at 10 seconds. These are runs across all motion states. They are not counts for a specific behaviour, guaranteed non-overlapping training windows, or sequences passing the new jump checks. A maximum source gap of 60 seconds does not establish the path between fixes or support a true 30-fps video reference. [10-second runs](kaggle-results/x48-audit-results/continuous_runs_gap_10s.csv) · [60-second runs](kaggle-results/x48-audit-results/continuous_runs_gap_60s.csv)

The result supports bounded sampling experiments after selecting and cleaning source windows. It also shows why arbitrarily long dense AIS-driven simulation could depend on relatively few vessels.

## 4. Evaluation on unseen vessels remains difficult for pair activities

The full archive has **3,548 rendezvous intervals across 302 distinct unordered vessel pairs**. Repeated meetings of the same two vessels increase the interval count. The smaller pair counts below refer only to test partitions in which both actors were held out. [Full-archive counts](results/pair_counts.csv)

Across three predefined vessel partitions, loitering retains **416–828 test groups across 74–75 vessels**. Rendezvous retains **4–27 test groups across 3–4 distinct pairs**. Tugging has no development groups in any of the three splits and no test groups in one split. Trawling retains **20–34 test groups across 11–12 vessels**.

All figures use the five-minute grouping and precede source-quality filtering. They assess partition sensitivity, not model performance or a chosen final split. For pair events, every actor must belong to the same partition, with crossing pairs excluded.

Chronological evaluation leaves more pair examples, such as **99 rendezvous test groups** and **16 tugging test groups**, but familiar vessels may recur across training and testing. That supports a claim about later periods in this fleet. The chronological script uses a one-day guard at boundaries. A final protocol must relate the guard to the actual lookback and dependency length. [Seed 17](kaggle-results/x48-audit-results/operation_vessel_split_seed_17.csv) · [Seed 29](kaggle-results/x48-audit-results/operation_vessel_split_seed_29.csv) · [Seed 43](kaggle-results/x48-audit-results/operation_vessel_split_seed_43.csv) · [Time split](kaggle-results/x48-audit-results/operation_time_split.csv)

## 5. The labels require inspection of their actual movement

The source rules already explain why some examples look stationary. Loitering can include a sustained stop under the specified geographic and anchoring conditions. The paper used a 30-minute duration threshold. The authors also obtained expert feedback on five activities in the first Brest month. Experts accepted 52 of 54 detected rendezvous and all 29 reviewed trawling detections. Loitering was outside this expert-reviewed subset. Complete reference annotations for estimating missed real activities were unavailable. The remaining X48 review should test whether our intended inputs reveal the features the rule uses. [Original definitions and expert evaluation, sections 3.2 and 4.2](https://arxiv.org/pdf/1903.03078)

The job generated 27 reproducibly selected additional plots. Initial visual inspection covered one example each of loitering, trawling and rendezvous.

- Loitering event 3478327 has mostly zero reported speed and small spatial fluctuations. It does not provide evidence of sustained circular motion. [Plot](kaggle-results/x48-audit-results/sample_loitering_3478327.png)
- Rendezvous event 528849 contains two near-stationary vessels. Its label does not establish an approach-and-separation sequence or a confirmed transfer. [Plot](kaggle-results/x48-audit-results/sample_rendezVous_528849.png)
- Trawling event 2038266 shows a broad turn with sustained movement. The path is plausible as a movement example. Fishing remains a rule-inferred activity. [Plot](kaggle-results/x48-audit-results/sample_trawling_2038266.png)

These examples illustrate possible label meanings. Their prevalence remains unmeasured. The other generated examples remain available for review, and fully matched hard negatives have not been established.

## What is ready, and what remains

The categories counted here were supplied by Composite Maritime Events. Its authors used RTEC event-recognition rules on AIS observations. This audit joined those existing labels to positions, measured support and grouped intervals. A retained label means that the interval passed the stated data check. The project has yet to train a behaviour classifier or independently verify the real activity. Visual observations about stationary movement describe only the inspected examples.

| Question | Current conclusion |
|---|---|
| Can we study basic vessel movement? | There is substantial recorded motion. Choose operational definitions and apply motion-quality screening. |
| Can we study long patterns? | Some long histories exist. Dense hour-long histories involve few vessels, so quantify support for the specific pattern. |
| Can we study loitering? | There are examples across many vessels. Decide whether the target includes near-stationary presence, repeated turns, or both. |
| Can we study vessel interactions? | Pair-labelled examples exist. Unseen-pair/vessel evaluation is much weaker than the raw count suggests. |
| Can we study fishing or SAR activity? | Fishing is conditional on label and source support. SAR has very few vessels for broad generalisation. |
| Can we study recording frequency and duration? | The dataset supports a bounded experiment using suitable cleaned windows. |
| Have model performance or satellite-image usability been demonstrated? | Those experiments remain pending. |

The next data decision is the **intersection** of quality, labels and usable history. Apply an explicit jump-handling rule, review label meanings, then count independent groups after both source support and the proposed evaluation split. The current tables measure several constraints individually. Multiplying or combining their totals cannot recover that intersection.

## Remaining tests and planning estimates

**Geographic inputs for the next pilot.** On a georeferenced image, convert each detected vessel position to geographic coordinates using the image registration. Use independent map layers to estimate distance to the coast or a port and membership in mapped areas. Check layer availability, coverage and relevant dates before using a feature, especially anchorage boundaries. Vessel type needs separate evidence. Clean source AIS positions and published RTEC area flags can support label creation and diagnostic comparisons. Computing test features from estimated image positions preserves the effects of tracking and registration errors.

First apply trajectory quality, observation support and vessel splits together. As an exploratory candidate, use the published loitering intervals and compare against similarly slow or stopped vessels, including examples with comparable geographic context. Preserve the original interval boundaries and supply the same observation history to all methods. Compare a geographic baseline, a motion baseline, their combination and the published rule wherever its required inputs are available. Begin with perturbed positions to test feasibility cheaply, then check the effect with image-derived tracks. Report agreement with the published labels and whether apparent gains survive plausible registration error near boundaries. This pilot tests the contribution of geography. Performance under reduced recording schedules and on actual satellite imagery still requires separate evidence.

Updated 23 November 2026. The six tests below are pending. Their numbering describes the next phase, following the completed descriptive Kaggle audit.

| Order | Test | Required result | Estimated preparation, computation and review |
|---|---|---|---|
| 1 | Clean suspicious trajectories and recount | A declared jump-handling rule and per-target counts after jointly applying quality, source coverage, grouping and evaluation partitions | 1–2 hours |
| 2 | Review label meanings and original rules | A broader reviewed sample establishing which movement patterns occur under each label and which require type or geographic information | 1–2 hours |
| 3 | Select comparison examples | Defined positives and similar alternatives, with overlapping and ambiguous labels handled explicitly | 1–3 hours |
| 4 | Run simple baselines for 2–3 selected targets | Rules and a small classifier evaluated on held-out groups, comparing motion alone with added type/location where justified | 3–6 hours |
| 5 | Test recording frequency and duration | Recognition performance and completely missed events under different schedules and start phases on adequately recorded reference windows | 3–6 hours |
| 6 | Check satellite visibility and render samples | Pixel-scale vessel dimensions, displacement and separation for a declared camera, followed by a small detection/tracking check | A few hours for calculations, potentially several days if a renderer needs building |

These are unbenchmarked planning estimates. The completed Kaggle audit took 405.1 seconds, but that runtime does not predict model-training or rendering time. Tests 1–3 together allow roughly 3–7 hours. Tests 4–5 together allow roughly 6–12 hours, depending on the selected targets and implementation. Most computation can run unattended after preparation. Label interpretation and plot review still require assessment. No target or student workload has been selected by these estimates.

All downloaded results are in [kaggle-results/x48-audit-results](kaggle-results/x48-audit-results). The [ZIP bundle](kaggle-results/x48-audit-results.zip) includes the complete outputs.

