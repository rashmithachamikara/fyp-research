"""Additional CPU summaries and independent spot-checks after audit.py."""
import audit
from audit import db, export, OUT
import json, datetime
export("vessel_split_counts", """SELECT kind,
 CASE WHEN hash(vessel)%100<70 THEN 'train' WHEN hash(vessel)%100<85 THEN 'development'
 ELSE 'test' END proposed_group,count(*) actor_intervals,count(distinct vessel) vessels
 FROM actors GROUP BY ALL ORDER BY kind,proposed_group""")
export("supported_split_counts", """SELECT kind,
 CASE WHEN hash(vessel)%100<70 THEN 'train' WHEN hash(vessel)%100<85 THEN 'development' ELSE 'test' END proposed_group,
 count(*) intervals,count(distinct vessel) first_actor_vessels FROM events JOIN support USING(event_id)
 WHERE supported60 GROUP BY ALL ORDER BY 1,2""")
export("supported_durations", """SELECT kind,duration_s,count(*) intervals,count(distinct vessel) first_actor_vessels
 FROM events JOIN support USING(event_id),(VALUES(60),(300),(900),(3600)) AS lengths(duration_s)
 WHERE supported60 AND end_s-start_s>=duration_s GROUP BY ALL ORDER BY kind,duration_s""")
# Near-neighbour baselines or class training should not assume these labels are exclusive.
export("sample_label_overlap", """WITH samples AS (
 SELECT *, (start_s+end_s)//2 mid FROM events QUALIFY
 row_number() OVER(PARTITION BY kind ORDER BY hash(event_id))<=100)
 SELECT a.kind sampled_kind,b.kind overlapping_kind,count(distinct a.event_id) sample_events
 FROM samples a JOIN events b ON a.vessel=b.vessel AND a.mid>=b.start_s AND a.mid<b.end_s
 WHERE a.kind<>b.kind GROUP BY ALL ORDER BY 1,3 DESC""")
# Pair splits require both actors to be in the same partition. Count the losses explicitly.
export("pair_split_counts", """WITH p AS (
 SELECT e.*,s.supported60,
 CASE WHEN hash(vessel)%100<70 THEN 'train' WHEN hash(vessel)%100<85 THEN 'development' ELSE 'test' END g1,
 CASE WHEN hash(try_cast(argument AS BIGINT))%100<70 THEN 'train'
 WHEN hash(try_cast(argument AS BIGINT))%100<85 THEN 'development' ELSE 'test' END g2
 FROM events e JOIN support s USING(event_id)
 WHERE kind IN ('rendezVous','pilotBoarding','tugging'))
 SELECT kind,CASE WHEN g1=g2 THEN g1 ELSE 'excluded_cross_partition' END proposed_group,
 count(*) intervals,sum(supported60::INT) supported60_intervals
 FROM p GROUP BY ALL ORDER BY 1,2""")
# Recompute 100 sampled actor counts and gap bounds using direct SQL.
samples=db.execute("""SELECT a.*,s.positions_inside,s.max_gap_with_boundaries_s FROM actors a
 JOIN actor_support s ON a.event_id=s.event_id AND a.actor=s.actor
 ORDER BY hash(a.event_id,a.actor) LIMIT 100""").fetchall()
for event,kind,vessel,start,end,actor,n,expected_gap in samples:
    ts=[r[0] for r in db.execute("SELECT t FROM positions WHERE vessel=? AND t>=? AND t<? ORDER BY t",
                                [vessel,start,end]).fetchall()]
    assert len(ts)==n, (event,actor)
    if ts:
        actual=max([ts[0]-start,end-ts[-1]]+[b-a for a,b in zip(ts,ts[1:])])
        assert actual==expected_gap,(event,actor,actual,expected_gap)
    else:
        assert expected_gap is None
assert db.execute("SELECT count(*) FROM events").fetchone()[0]==3970370
assert db.execute("SELECT count(*) FROM support").fetchone()[0]==3970370
assert db.execute("SELECT count(*) FROM actors").fetchone()[0]==db.execute("SELECT count(*) FROM actor_support").fetchone()[0]
(OUT/"verification.json").write_text(json.dumps({"spot_checked_actor_intervals":len(samples),
    "event_count_and_coverage_cardinality":"passed","source_interval_convention":"start inclusive, end exclusive",
    "split":"DuckDB hash(vessel) modulo 100, 70/15/15, exploratory only"},indent=2))
print("All independent checks passed",flush=True)

