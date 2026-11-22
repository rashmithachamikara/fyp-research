# Brest dataset audit

Run date 22 November 2026. This is an exploratory assessment of the available data before selecting student workloads.

Additional checks 1–5 completed in a private Kaggle CPU job. [Results and interpretation](KAGGLE-RESULTS.md) · [Run details](KAGGLE-RUN.md).

## What was completed

Downloaded the 201,433,686-byte Brest AIS archive and reused the 26,417,140-byte Composite Maritime Events archive already in Downloads. Both match the MD5 checksums in the Zenodo listings. The raw data are in `raw/`. Source URLs and checksums are in [sources.json](sources.json).

Parsed every dynamic vessel-position row and every event interval. Audited duplicate timestamps, coordinate validity, speed/course/heading availability, reporting intervals, static metadata coverage, event durations, both actors of pair events, exploratory vessel partitions and overlap between labels. Saved six source trajectory plots. The main audit took **101.4 seconds**, excluding download, installation and supplementary checks.

The complete event-to-position join covers 3,970,370 intervals. Independent direct queries reproduced the position counts and maximum support gaps for 100 sampled actor intervals. All count/cardinality checks passed. [Verification](results/verification.json)

## Principal findings

- The raw dynamic file contains **19,035,630 rows and 5,055 vessel IDs**. Its README reports 18,648,556 messages. Results here use the actual parsed file. A date is obtained directly from each Unix timestamp, without shifting records to fit the descriptive date range.
- There are **539,554 repeated vessel/timestamp groups**, representing 562,649 extra rows. Of these groups, **18,394 have conflicting locations**. The coverage audit keeps one position for agreeing locations and excludes an entire conflicting group.
- **933,218 speed values**, **1,012,234 course values** and **9,280,395 heading values** fall outside the documented usable ranges or are missing. Heading is particularly incomplete. Speed diagnostics mask unavailable speeds.
- The resulting position table has **18,454,587 distinct unambiguous vessel/time positions**. It retains all 5,055 vessel IDs. Coordinates pass global longitude/latitude bounds. This is a basic validity screen. Local jumps and implausible paths still need task-specific checking.
- Observations at speeds of at least 0.5 knots have a median preceding gap of **9 seconds**, with a 90th percentile of **30 seconds**. Below 0.5 knots, these are **10 and 178 seconds**. A single dense-cadence eligibility rule changes the mix of motion states.
- Only **3,774 of the 5,055 dynamic vessel IDs** have a matching static record. The static file contains 213 vessel IDs with multiple nonzero reported ship-type codes. Vessel-type classification needs a reconciliation rule and an audit of label quality.
- Changing-speed intervals have a median duration of **10 seconds**. Loitering intervals have a median of **4,181 seconds**, about 70 minutes. A single fixed clip length will cover these tasks differently.

## How much usable source support remains?

The following illustrative screen requires at least two recorded positions **inside each labelled interval for each participating vessel**, and no gap longer than 60 seconds. The gap calculation includes interval start to first fix, consecutive fixes, and last fix to interval end. It follows the source's start-inclusive/end-exclusive convention. It assesses timestamp support only. Closely timed erroneous positions can still pass.

| Event label | All intervals | Intervals passing the 60-second screen | First-actor vessels in retained intervals |
|---|---:|---:|---:|
| Underway | 349,864 | 167,604 | 489 |
| Stopped | 379,318 | 231,672 | 540 |
| Changing speed | 777,154 | 282,157 | 1,336 |
| Drifting | 57,281 | 30,558 | 456 |
| Loitering | 7,125 | 1,440 | 142 |
| Rendezvous | 3,548 | 294 | 32 |
| Pilot boarding | 730 | 174 | 26 |
| Trawling | 432 | 113 | 24 |
| Tugging | 127 | 112 | 26 |
| Search and rescue | 150 | 37 | 4 |

For pair events, the screen checks **both actors**. The vessel column counts the first actor only and is explicitly named that way in the results. Total unique actors and distinct unordered pairs are in separate tables.

These are sensitivity thresholds, not selected project requirements. The same table reports 10-second and 300-second thresholds. For example, loitering retains 5, 1,440 and 3,033 intervals respectively. A one-hour loitering interval with one 61-second gap fails the middle screen, even if shorter parts are very well observed. A separate endpoint-bracketing diagnostic checks whether a source fix exists at or before the start and at or after the end, each within 60 seconds. [Full support table](results/event_position_support.csv)

Longer supported episodes are available, but counts shrink with duration. With the 60-second support screen and at least 15 minutes of duration, there are **1,376 loitering intervals from 132 first-actor vessels**, **55 rendezvous intervals from 5 first-actor vessels**, and **82 trawling intervals from 12 vessels**. These are complete qualifying event intervals, before merging related operations. [Duration sensitivity](results/supported_durations.csv)

## What this permits us to investigate

| Candidate question | Assessment after the local checks |
|---|---|
| Basic movement, slowing/stopping and drift | Substantial source support. First audit overlapping definitions and simple rules. The labels alone do not establish an advanced learning problem. |
| Loitering and longer movement patterns | Promising source support across many vessels. Examine fragmented labels, repeated operations and shorter eligible windows inside long intervals. |
| Pair interactions | Source data exist, but generalisation is a major constraint. The exploratory unseen-vessel split leaves only 7 qualifying rendezvous test intervals and 1 development interval. |
| Trawling/fishing-related movement | Conditional. Only 24 vessels remain in qualifying trawling intervals, and 12 support 15-minute intervals. The recorded labels are inferred by rules. |
| Search-and-rescue activity | Weak support for unseen-vessel evaluation. Only four first-actor vessels remain under this screen. |
| Vessel type | Static metadata coverage and conflicting reported types need attention. Image-based type recognition also requires image labels or justified simulated assets. |
| Sampling interval/duration experiments | Feasible to investigate using sufficiently observed portions. Long natural gaps have no recorded reference path. Sampling experiments are a subsequent step. |
| Satellite detection, visual identity, illegal activity | This audit supplies positions and derived labels for later simulation. It supplies no real imagery, independently confirmed violations or visual re-identification truth. |

## Partition and label warnings supported by the audit

The illustrative split uses DuckDB's hash of vessel ID modulo 100, with 70/15/15 thresholds. It is deterministic for the recorded DuckDB version. It has not been selected as the project evaluation protocol.

For pair events, both actors must share the partition. Crossing pairs are excluded and counted. Under this choice, tugging has **no retained development or test intervals**. This is a concrete reason to reconsider an unseen-vessel claim, inspect other defensible partitions, or select a different target. Whole-scene temporal splitting might support a different claim about later observations of a familiar fleet. Do not search repeatedly for the split with the best final model score. [Pair partitions](results/pair_split_counts.csv)

Intervals are not independent voyages or operations. Several may describe one underlying activity, and the classes overlap. In 100 deterministically sampled anchored/moored interval midpoints, all also fall inside stopped intervals. The overlap table samples up to 100 intervals per type and checks labels for the same first actor at the midpoint. It does not measure complete interval overlap or pair-level concurrency. [Overlap sample](results/sample_label_overlap.csv)

## Files and rerunning

- `raw/` contains verified compressed source archives.
- `working/` contains extracted AIS/event files, a DuckDB database, a per-actor coverage cache and locally installed packages.
- `results/` contains CSV summaries, source READMEs, six PNG trajectory plots, runtime and verification records.
- [audit.py](audit.py) performs the full parse and coverage analysis.
- [checks.py](checks.py) adds duration/partition/overlap summaries and independent verification.
- [download.py](download.py) downloads missing archives and verifies checksums.

From this directory, run:

```powershell
python -m pip install --target working/packages duckdb matplotlib
python download.py
python audit.py
python checks.py
```

The measured run used Python 3.14, DuckDB 2.0.1 and NumPy 2.5.5. Results list the installed versions. Large raw data, working files and installed packages are excluded by the directory's .gitignore.

Example plots show original fixes connected for readability. The line segments do not provide intermediate observations. [Loitering](results/loitering.png) · [Rendezvous](results/rendezVous.png) · [Trawling](results/trawling.png)

## Remaining work before committing to a target

1. Define independent operations or voyages and count them after grouping overlapping/repeated intervals.
2. Inspect representative positives, ambiguous cases and similar alternatives. Check positional jumps and whether speed/course values agree with motion derived from positions.
3. Compare motion alone, mapped geographic context alone, and both together. A georeferenced camera allows the model to look up context at a detected vessel’s estimated position. Vessel type requires a separate source or visual estimate.
4. Compare recording schedules on a source-supported subset, including missed events and varying start phase.
5. Measure pixel-scale visibility for a declared optical camera before rendering or training image models.

This local audit establishes which source records are available. Training accuracy, method novelty and real satellite performance remain untested. Data use should follow the archive's included **CC BY-NC-SA 4.0** notice for the AIS component and the individual source terms for derived event data.

