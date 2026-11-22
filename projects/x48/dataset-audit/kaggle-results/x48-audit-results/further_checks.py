"""Further descriptive checks, using the tables created by audit.py."""
from audit import db, export, OUT
import os, json, time
import numpy as np
started=time.time()

def stage(name):
    print(name,flush=True)

stage("1. Group related labels into candidate operations")
db.execute("""CREATE OR REPLACE TABLE event_keys AS
 SELECT *, CASE WHEN kind IN ('rendezVous','pilotBoarding','tugging')
 THEN least(vessel,try_cast(argument AS BIGINT)) ELSE vessel END actor1,
 CASE WHEN kind IN ('rendezVous','pilotBoarding','tugging')
 THEN greatest(vessel,try_cast(argument AS BIGINT)) ELSE 0 END actor2,
 CASE WHEN kind IN ('rendezVous','pilotBoarding','tugging') THEN '' ELSE coalesce(argument,'') END context
 FROM events""")
db.execute("""CREATE OR REPLACE TABLE event_previous AS SELECT *,
 max(end_s) OVER(PARTITION BY kind,actor1,actor2,context,value ORDER BY start_s,end_s,event_id
 ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) previous_end FROM event_keys""")
for seconds in [0,300,1800]:
    db.execute(f"""CREATE OR REPLACE TABLE operations_{seconds} AS
    WITH tagged AS (
      SELECT *,sum(CASE WHEN previous_end IS NULL OR start_s>previous_end+{seconds} THEN 1 ELSE 0 END)
      OVER(PARTITION BY kind,actor1,actor2,context,value ORDER BY start_s,end_s,event_id) op
      FROM event_previous)
    SELECT kind,actor1,actor2,context,value,op,min(start_s) start_s,max(end_s) end_s,count(*) source_intervals
    FROM tagged GROUP BY ALL""")
    export(f"operation_counts_gap_{seconds}s",f"""SELECT kind,count(*) candidate_operations,
      count(distinct actor1) first_actors,count(distinct (actor1,actor2)) actor_groups,
      quantile_cont(end_s-start_s,0.5) median_span_s,max(source_intervals) most_intervals_in_operation
      FROM operations_{seconds} GROUP BY kind ORDER BY kind""")

stage("2. Check implied motion against reported motion")
db.execute("""CREATE OR REPLACE TABLE legs AS
 WITH prev AS (SELECT *,lag(lon) OVER w prev_lon,lag(lat) OVER w prev_lat,
 lag(speed) OVER w prev_speed FROM gaps WINDOW w AS(PARTITION BY vessel ORDER BY t)),
 geometry AS (SELECT *,2*6371008.8*asin(sqrt(least(1.0,
 pow(sin(radians(lat-prev_lat)/2),2)+cos(radians(lat))*cos(radians(prev_lat))*
 pow(sin(radians(lon-prev_lon)/2),2)))) distance_m,
 (degrees(atan2(sin(radians(lon-prev_lon))*cos(radians(lat)),
 cos(radians(prev_lat))*sin(radians(lat))-sin(radians(prev_lat))*cos(radians(lat))*
 cos(radians(lon-prev_lon))))+360)%360 bearing FROM prev WHERE gap_s>0)
 SELECT *,distance_m/gap_s/0.514444 implied_knots FROM geometry""")
export("motion_quality", """SELECT CASE WHEN gap_s<=10 THEN '01_up_to_10s'
 WHEN gap_s<=60 THEN '02_11_to_60s' WHEN gap_s<=300 THEN '03_61_to_300s'
 ELSE '04_over_300s' END gap_band,count(*) legs,
 quantile_cont(implied_knots,0.5) median_implied_knots,quantile_cont(implied_knots,0.99) p99_implied_knots,
 count(*) FILTER(WHERE implied_knots>50) above_50_knots,count(*) FILTER(WHERE implied_knots>100) above_100_knots,
 count(*) FILTER(WHERE distance_m=0) repeated_location,
 quantile_cont(abs(implied_knots-(speed+prev_speed)/2),0.5) median_speed_disagreement_knots,
 quantile_cont(abs(implied_knots-(speed+prev_speed)/2),0.95) p95_speed_disagreement_knots
 FROM legs GROUP BY ALL ORDER BY 1""")
export("largest_position_jumps", """SELECT vessel,t,gap_s,prev_lon,prev_lat,lon,lat,distance_m,
 implied_knots,speed,prev_speed FROM legs WHERE gap_s<=300 ORDER BY implied_knots DESC LIMIT 100""")
db.execute("""CREATE OR REPLACE TABLE courses AS SELECT sourcemmsi vessel,t,
 avg(courseoverground) course FROM raw_positions WHERE courseoverground>=0 AND courseoverground<360
 GROUP BY sourcemmsi,t HAVING max(courseoverground)=min(courseoverground)""")
export("course_agreement", """SELECT count(*) compared_legs,
 quantile_cont(least(abs(bearing-course),360-abs(bearing-course)),0.5) median_error_degrees,
 quantile_cont(least(abs(bearing-course),360-abs(bearing-course)),0.9) p90_error_degrees
 FROM legs JOIN courses USING(vessel,t) WHERE gap_s<=60 AND distance_m>=20
 AND speed>=2 AND implied_knots<=50""")
for seconds in [3600,21600,86400]:
    export(f"track_sessions_gap_{seconds}s",f"""WITH s AS (
      SELECT *,sum(CASE WHEN gap_s IS NULL OR gap_s>{seconds} THEN 1 ELSE 0 END)
      OVER(PARTITION BY vessel ORDER BY t) session FROM gaps),
      g AS (SELECT vessel,session,count(*) fixes,max(t)-min(t) span_s FROM s GROUP BY ALL)
      SELECT count(*) track_sessions,count(distinct vessel) vessels,
      quantile_cont(span_s,0.5) median_span_s,count(*) FILTER(WHERE fixes>=2) sessions_with_two_fixes FROM g""")

stage("4. Continuous source support at multiple durations")
for seconds in [10,60,300]:
    db.execute(f"""CREATE OR REPLACE TABLE runs AS WITH numbered AS (
      SELECT *,sum(CASE WHEN gap_s IS NULL OR gap_s>{seconds} THEN 1 ELSE 0 END)
      OVER(PARTITION BY vessel ORDER BY t) run FROM gaps)
      SELECT vessel,run,min(t) start_s,max(t) end_s,count(*) fixes FROM numbered GROUP BY ALL""")
    export(f"continuous_runs_gap_{seconds}s","""SELECT duration_s,count(*) qualifying_runs,
      count(distinct vessel) vessels FROM runs,
      (VALUES(30),(60),(300),(900),(3600)) lengths(duration_s)
      WHERE end_s-start_s>=duration_s AND fixes>=2 GROUP BY duration_s ORDER BY duration_s""")

stage("5. Vessel splits and later-time splits at operation level")
for seed in [17,29,43]:
    export(f"operation_vessel_split_seed_{seed}",f"""WITH assigned AS (
      SELECT *,md5_number_lower(actor1::VARCHAR||'-{seed}')%100 h1,
      md5_number_lower(actor2::VARCHAR||'-{seed}')%100 h2 FROM operations_300),
      partitions AS(SELECT *,
      CASE WHEN h1<70 THEN 'train' WHEN h1<85 THEN 'development' ELSE 'test' END p1,
      CASE WHEN h2<70 THEN 'train' WHEN h2<85 THEN 'development' ELSE 'test' END p2 FROM assigned)
      SELECT kind,CASE WHEN actor2>0 AND p1<>p2 THEN 'excluded_cross_partition' ELSE p1 END partition,
      count(*) operations,count(distinct actor1) first_actors,count(distinct (actor1,actor2)) actor_groups
      FROM partitions GROUP BY ALL ORDER BY kind,partition""")
export("operation_time_split", """SELECT kind,
 CASE WHEN end_s<epoch(TIMESTAMP '2016-02-01')-86400 THEN 'train'
 WHEN start_s>=epoch(TIMESTAMP '2016-02-01')+86400 AND end_s<epoch(TIMESTAMP '2016-03-01')-86400 THEN 'development'
 WHEN start_s>=epoch(TIMESTAMP '2016-03-01')+86400 THEN 'test'
 ELSE 'excluded_boundary_guard' END partition,count(*) operations,
 count(distinct actor1) first_actors FROM operations_300 GROUP BY ALL ORDER BY 1,2""")

stage("3. Plot randomly selected examples and similar alternatives")
os.environ["MPLCONFIGDIR"]=str(OUT.parent/"working/matplotlib")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
# Per-kind random source examples, never model-selected positives.
selected=["loitering","lowSpeed","drifting","trawling","trawlingMovement","underWay","rendezVous","tugging","stopped"]
manifest=[]
for kind in selected:
    rows=db.execute("""SELECT e.event_id,e.vessel,e.argument,e.start_s,e.end_s
      FROM events e JOIN support s USING(event_id)
      WHERE kind=? AND s.supported60 AND end_s-start_s>=60
      ORDER BY hash(event_id,83) LIMIT 3""",[kind]).fetchall()
    for event,vessel,argument,start,end in rows:
        actors=[vessel]
        if kind in ["rendezVous","tugging"]: actors.append(int(argument))
        fig,axes=plt.subplots(1,2,figsize=(11,4))
        midpoint=(start+end)//2
        # Centre at most one hour to bound plotting, mark the retained portion explicitly.
        begin=max(start,midpoint-1800); finish=min(end,midpoint+1800)
        for actor in actors:
            p=db.execute("""SELECT t,lon,lat,speed FROM positions
              WHERE vessel=? AND t>=? AND t<? ORDER BY t""",[actor,begin,finish]).fetchnumpy()
            if not len(p["t"]): continue
            x=p["lon"].astype(float);y=p["lat"].astype(float)
            # Break lines across long gaps rather than drawing an observed path through them.
            breaks=np.r_[False,np.diff(p["t"])>60]
            axes[0].scatter(x,y,s=8,label=str(actor))
            xline=x.copy();yline=y.copy();xline[breaks]=np.nan;yline[breaks]=np.nan
            axes[0].plot(xline,yline,alpha=.5)
            axes[1].plot((p["t"]-begin)/60,p["speed"],".",markersize=3,label=str(actor))
        axes[0].set(xlabel="Longitude",ylabel="Latitude")
        axes[0].set_aspect(1/np.cos(np.deg2rad(48)))
        axes[1].set(xlabel="Minutes from displayed portion start",ylabel="Reported speed (knots)")
        axes[0].legend(fontsize=7)
        fig.suptitle(f"{kind}, event {event} | {finish-begin}s shown of {end-start}s interval")
        fig.tight_layout()
        name=f"sample_{kind}_{event}.png"
        fig.savefig(OUT/name,dpi=120);plt.close(fig)
        manifest.append(dict(kind=kind,event_id=event,file=name,start_s=begin,end_s=finish,
                             full_duration_s=end-start,actors=actors))
(OUT/"plot_manifest.json").write_text(json.dumps(manifest,indent=2))
# Internal checks on partition counts and canonical pair grouping.
source_count=db.execute("SELECT count(*) FROM events").fetchone()[0]
assert db.execute("SELECT sum(source_intervals) FROM operations_300").fetchone()[0]==source_count
counts=[db.execute(f"SELECT count(*) FROM operations_{s}").fetchone()[0] for s in [0,300,1800]]
assert counts[0]>=counts[1]>=counts[2]
assert db.execute("SELECT count(*) FROM legs WHERE gap_s<=0 OR distance_m<0").fetchone()[0]==0
(OUT/"further_checks.json").write_text(json.dumps(dict(elapsed_seconds=time.time()-started,
    operation_counts=counts,operation_count_order_check="passed",
    operation_source_interval_total=source_count,motion_nonnegative_check="passed"),indent=2))
print("Further checks complete",flush=True)

