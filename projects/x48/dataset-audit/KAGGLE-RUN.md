# Kaggle execution

The private CPU job was submitted as version 1 on 22 November 2026 and completed successfully in 405.1 seconds. The results were downloaded and verified. [Findings and limitations](KAGGLE-RESULTS.md).

[Open the Kaggle run](https://www.kaggle.com/code/rashmithachamikara/x48-brest-dataset-feasibility-audit)

The job first reproduces the local audit, then runs the additional dataset checks.

1. Merge overlapping event intervals and intervals separated by 0, 5 or 30 minutes, retaining event type, actors, context and label value. These are candidate operations. Actual operation independence still needs review.
2. Calculate position-derived speed, compare with reported speeds, flag large jumps, compare course on moving segments, and count track sessions under three gap thresholds.
3. Generate up to three reproducibly selected plots per candidate label for manual inspection. Example labels include loitering, slow movement, drift, trawling, underway and rendezvous. Different labels can overlap, so these plots do not supply verified negative examples.
4. Count continuous recorded runs at gap tolerances of 10, 60 and 300 seconds and minimum lengths of 30 seconds, 1 minute, 5 minutes, 15 minutes and 1 hour. Counts refer to qualifying runs. They do not establish sufficient evidence inside every shorter subwindow.
5. Count operation-level support under three predetermined vessel splits and a chronological split with one-day boundary guards. Repeated-vessel overlap and long dependencies need consideration before adopting a final protocol.

The script downloads the public source archives directly from Zenodo and verifies their checksums. Intermediate datasets remain in the Kaggle temporary directory. Results are written to `/kaggle/working/x48-audit-results/` and `/kaggle/working/x48-audit-results.zip`, including partial results if a later stage fails.

The submission used a CPU, with internet enabled. GPU was disabled. The output includes CSV tables, PNG plots, source manifests, scripts, a completion status and timing records. All new SQL stages and plotting paths passed a small fixture test, including nested intervals and reversed actor ordering. The complete remote archive contains 78 files and passed its integrity check.

## Local files

- [further_checks.py](further_checks.py) contains the additional checks.
- [build_kaggle.py](build_kaggle.py) embeds all required modules into a standalone submission.
- [Kaggle metadata](kaggle-job/kernel-metadata.json) records resource and privacy settings.
- [Submitted script](kaggle-job/run_audit.py) is the exact generated code.

The CLI is installed at `C:/Users/rashm/AppData/Roaming/Python/Python314/Scripts/kaggle.exe`, which was outside this shell's PATH. The existing login worked.

To check or retrieve this job from PowerShell in the repository root:

```powershell
& 'C:/Users/rashm/AppData/Roaming/Python/Python314/Scripts/kaggle.exe' kernels status rashmithachamikara/x48-brest-dataset-feasibility-audit
& 'C:/Users/rashm/AppData/Roaming/Python/Python314/Scripts/kaggle.exe' kernels output rashmithachamikara/x48-brest-dataset-feasibility-audit -p projects/x48/dataset-audit/kaggle-results
```

The initial local audit is in [README.md](README.md). The Kaggle run extends that audit. Model baselines, observation-schedule experiments and camera/rendering tests require subsequent task definitions.

