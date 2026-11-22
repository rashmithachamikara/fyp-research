"""Local descriptive audit. Run with python audit.py after download.py."""
from pathlib import Path
import sys, tarfile, zipfile, shutil, csv, json, time, os
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "working/packages"))
import duckdb
import numpy as np
OUT = ROOT / "results"
WORK = ROOT / "working"
OUT.mkdir(exist_ok=True)
WORK.mkdir(exist_ok=True)
db = duckdb.connect(str(WORK / "audit.duckdb"))
db.execute("SET memory_limit='2GB'")
db.execute("SET threads=4")
db.execute("SET temp_directory='" + str(WORK / "spill").replace("\\", "/") + "'")

def export(name, query):
    result = db.execute(query)
    with (OUT / (name + ".csv")).open("w", newline="", encoding="utf-8") as f:
        w=csv.writer(f)
        w.writerow([c[0] for c in result.description])
        w.writerows(result.fetchall())
    print(name, flush=True)

def load_events():
    p=WORK/"events.csv"
    if not p.exists():
        with tarfile.open(ROOT/"raw/MaritimeCompositeEvents.tar.gz") as archive:
            with archive.extractfile("Maritime Composite Events/CEs/recognised_CEs.csv") as src, p.open("wb") as dst:
                shutil.copyfileobj(src,dst)
            (OUT/"source_event_readme.txt").write_bytes(archive.extractfile("Maritime Composite Events/readme.txt").read())
    db.execute("""CREATE OR REPLACE TABLE events AS SELECT row_number() OVER () AS event_id,
        * FROM read_csv(?, delim='|', header=false, columns={
        'kind':'VARCHAR','vessel':'BIGINT','argument':'VARCHAR','value':'VARCHAR',
        'start_s':'BIGINT','end_s':'BIGINT'})""", [str(p)])
    export("event_counts", """SELECT kind,count(*) intervals,count(distinct vessel) first_actor_vessels,
        count(distinct floor(start_s/86400)) start_days,
        quantile_cont(end_s-start_s,0.5) median_seconds,
        quantile_cont(end_s-start_s,0.9) p90_seconds,
        count(*) FILTER(WHERE end_s<=start_s) invalid_duration FROM events GROUP BY kind ORDER BY kind""")
    db.execute("""CREATE OR REPLACE TABLE actors AS
        SELECT event_id,kind,vessel,start_s,end_s,1 actor FROM events UNION ALL
        SELECT event_id,kind,try_cast(argument AS BIGINT),start_s,end_s,2 FROM events
        WHERE kind IN ('rendezVous','pilotBoarding','tugging')""")
    export("pair_counts", """SELECT kind,count(*) intervals,
        count(distinct least(vessel,try_cast(argument AS BIGINT))::VARCHAR || '-' ||
        greatest(vessel,try_cast(argument AS BIGINT))::VARCHAR) distinct_unordered_pairs
        FROM events WHERE kind IN ('rendezVous','pilotBoarding','tugging') GROUP BY kind""")
    export("vessel_split_counts", """SELECT kind,
        CASE WHEN hash(vessel)%100<70 THEN 'train' WHEN hash(vessel)%100<85 THEN 'development'
        ELSE 'test' END proposed_group,count(*) actor_intervals,count(distinct vessel) vessels
        FROM actors GROUP BY ALL ORDER BY kind,proposed_group""")
    export("actor_counts", "SELECT kind,count(distinct vessel) vessels FROM actors GROUP BY kind ORDER BY kind")
    export("event_quality", """SELECT count(*) rows,count(distinct (kind,vessel,argument,value,start_s,end_s)) distinct_rows,
        min(start_s) earliest_start_s,max(end_s) latest_end_s,count(*) FILTER(WHERE end_s<=start_s) invalid_intervals FROM events""")


def load_positions():
    with zipfile.ZipFile(ROOT/"raw/ais.zip") as z:
        for name in ["nari_dynamic.csv","nari_static.csv"]:
            p=WORK/name
            if not p.exists():
                with z.open(name) as src,p.open("wb") as dst:
                    shutil.copyfileobj(src,dst)
        (OUT/"source_ais_readme.txt").write_bytes(z.read("README_parameters.txt"))
    db.execute("""CREATE OR REPLACE TABLE raw_positions AS SELECT * FROM read_csv(?,header=true)""",
               [str(WORK/"nari_dynamic.csv")])
    export("position_quality", """SELECT count(*) rows,count(distinct sourcemmsi) vessels,
        min(t) first_epoch,max(t) last_epoch,
        count(*) FILTER(WHERE NOT(lon BETWEEN -180 AND 180 AND lat BETWEEN -90 AND 90)
        OR lon IS NULL OR lat IS NULL OR t IS NULL OR sourcemmsi IS NULL) invalid_key_or_position,
        count(*) FILTER(WHERE speedoverground<0 OR speedoverground>102.2 OR speedoverground IS NULL) invalid_speed,
        count(*) FILTER(WHERE courseoverground<0 OR courseoverground>=360 OR courseoverground IS NULL) invalid_course,
        count(*) FILTER(WHERE trueheading<0 OR trueheading>=360 OR trueheading IS NULL) invalid_heading
        FROM raw_positions""")
    export("duplicate_times", """SELECT count(*) duplicated_vessel_timestamps,sum(n-1) extra_rows,
        count(*) FILTER(WHERE locations>1) conflicting_positions
        FROM (SELECT sourcemmsi,t,count(*) n,count(distinct (lon,lat)) locations
        FROM raw_positions GROUP BY ALL HAVING count(*)>1)""")
    # Only unambiguous locations at each vessel/time enter the coverage audit.
    db.execute("""CREATE OR REPLACE TABLE positions AS SELECT sourcemmsi vessel,t,
        min(lon) lon,min(lat) lat,avg(CASE WHEN speedoverground BETWEEN 0 AND 102.2
        THEN speedoverground END) speed
        FROM raw_positions WHERE lon BETWEEN -180 AND 180 AND lat BETWEEN -90 AND 90
        AND t IS NOT NULL AND sourcemmsi IS NOT NULL
        GROUP BY sourcemmsi,t HAVING count(distinct (lon,lat))=1""")
    db.execute("""CREATE OR REPLACE TABLE gaps AS SELECT *,t-lag(t) OVER
        (PARTITION BY vessel ORDER BY t) gap_s FROM positions""")
    export("cadence", """SELECT CASE WHEN speed IS NULL THEN 'unknown'
        WHEN speed<0.5 THEN 'below_0.5_knots' ELSE 'at_least_0.5_knots' END speed_group,
        count(*) reports,count(distinct vessel) vessels,
        quantile_cont(gap_s,0.5) median_gap_s,quantile_cont(gap_s,0.9) p90_gap_s,
        quantile_cont(gap_s,0.99) p99_gap_s,
        avg((gap_s<=10)::INT) fraction_gaps_le10,
        avg((gap_s<=60)::INT) fraction_gaps_le60,
        count(*) FILTER(WHERE gap_s>3600) gaps_above_1h
        FROM gaps GROUP BY ALL""")
    export("daily_coverage", """SELECT strftime(to_timestamp(t),'%Y-%m-%d') utc_date,
        count(*) reports,count(distinct vessel) vessels FROM positions GROUP BY ALL ORDER BY 1""")
    db.execute("CREATE OR REPLACE TABLE static AS SELECT * FROM read_csv(?,header=true,all_varchar=true)",
               [str(WORK/"nari_static.csv")])
    export("static_metadata", """SELECT count(*) vessels,
        count(*) FILTER(WHERE types>1) vessels_multiple_nonzero_types,
        count(*) FILTER(WHERE types=0) vessels_no_nonzero_type,
        count(*) FILTER(WHERE lengths>0) vessels_positive_reported_length
        FROM (SELECT sourcemmsi,count(distinct nullif(shiptype,'0')) types,
        count(*) FILTER(WHERE try_cast(tobow AS DOUBLE)+try_cast(tostern AS DOUBLE)>0) lengths
        FROM static GROUP BY sourcemmsi)""")
    export("position_static_overlap", """SELECT count(distinct p.vessel) position_vessels,
        count(distinct p.vessel) FILTER(WHERE s.sourcemmsi IS NOT NULL) with_static
        FROM positions p LEFT JOIN (SELECT DISTINCT try_cast(sourcemmsi AS BIGINT) sourcemmsi
        FROM static) s ON p.vessel=s.sourcemmsi""")

def join_coverage():
    print("Joining every event actor to original timestamp support",flush=True)
    pos=db.execute("SELECT vessel,t FROM positions ORDER BY vessel,t").fetchnumpy()
    act=db.execute("SELECT event_id,vessel,start_s,end_s,actor FROM actors ORDER BY vessel,event_id").fetchnumpy()
    pv,pi,pc=np.unique(pos["vessel"],return_index=True,return_counts=True)
    lookup={int(v):(int(i),int(n)) for v,i,n in zip(pv,pi,pc)}
    av,ai,ac=np.unique(act["vessel"],return_index=True,return_counts=True)
    path=WORK/"actor_coverage.csv"
    with path.open("w",newline="") as f:
        w=csv.writer(f)
        w.writerow(["event_id","actor","positions_inside","first_inside_delay_s","last_inside_delay_s",
                    "max_gap_with_boundaries_s","bracketed_within_60s"])
        for vessel,offset,count in zip(av,ai,ac):
            sl=slice(offset,offset+count)
            starts=act["start_s"][sl]; ends=act["end_s"][sl]
            ix,n=lookup.get(int(vessel),(0,0))
            ts=pos["t"][ix:ix+n]
            left=np.searchsorted(ts,starts); right=np.searchsorted(ts,ends)
            for j in range(int(count)):
                lo,hi=int(left[j]),int(right[j])
                first=last=gap=None
                if hi>lo:
                    first=int(ts[lo]-starts[j]);last=int(ends[j]-ts[hi-1])
                    gap=max(first,last,int(np.max(np.diff(ts[lo:hi])))) if hi-lo>1 else max(first,last)
                before=int(np.searchsorted(ts,starts[j],side="right"))-1
                after=hi
                bracket=bool(before>=0 and after<len(ts) and starts[j]-ts[before]<=60 and ts[after]-ends[j]<=60)
                w.writerow([int(act["event_id"][offset+j]),int(act["actor"][offset+j]),hi-lo,first,last,gap,int(bracket)])
    db.execute("CREATE OR REPLACE TABLE actor_support AS SELECT * FROM read_csv(?,header=true)",[str(path)])
    db.execute("""CREATE OR REPLACE TABLE support AS SELECT event_id,min(positions_inside) min_positions,
        max(max_gap_with_boundaries_s) max_gap_s,
        bool_and(positions_inside>=2 AND coalesce(max_gap_with_boundaries_s<=10,false)) supported10,
        bool_and(positions_inside>=2 AND coalesce(max_gap_with_boundaries_s<=60,false)) supported60,
        bool_and(positions_inside>=2 AND coalesce(max_gap_with_boundaries_s<=300,false)) supported300,
        bool_and(bracketed_within_60s=1) bracketed60
        FROM actor_support GROUP BY event_id""")
    export("event_position_support", """SELECT kind,count(*) intervals,
        count(*) FILTER(WHERE min_positions=0) missing_at_least_one_actor,
        count(*) FILTER(WHERE min_positions>=2) at_least_two_positions_each_actor,
        sum(supported10::INT) supported_10s,sum(supported60::INT) supported_60s,
        sum(supported300::INT) supported_300s,sum(bracketed60::INT) bracketed_within_60s,
        count(distinct vessel) FILTER(WHERE supported60) first_actor_vessels_supported60
        FROM events JOIN support USING(event_id) GROUP BY kind ORDER BY kind""")
    export("supported_split_counts", """SELECT kind,
        CASE WHEN hash(vessel)%100<70 THEN 'train' WHEN hash(vessel)%100<85 THEN 'development' ELSE 'test' END proposed_group,
        count(*) intervals,count(distinct vessel) first_actor_vessels FROM events JOIN support USING(event_id)
        WHERE supported60 GROUP BY ALL ORDER BY 1,2""")
    export("event_support_examples", """SELECT * EXCLUDE(rn) FROM (
        SELECT e.*,s.*,row_number() OVER(PARTITION BY kind,supported60 ORDER BY hash(event_id)) rn
        FROM events e JOIN support s USING(event_id)) WHERE rn<=3 ORDER BY kind,supported60""")

def plots():
    os.environ["MPLCONFIGDIR"] = str(WORK / "matplotlib")
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    for kind in ["loitering","trawling","rendezVous","stopped","changingSpeed","tugging"]:
        row=db.execute("""SELECT e.vessel,e.argument,e.start_s,e.end_s,e.event_id,s.max_gap_s FROM events e
            JOIN support s USING(event_id) WHERE kind=? AND supported60
            ORDER BY hash(event_id) LIMIT 1""",[kind]).fetchone()
        if row is None: continue
        vessel,argument,start,end,event,gap=row
        vessels=[vessel]
        if kind in ["rendezVous","tugging"]: vessels.append(int(argument))
        fig,ax=plt.subplots(1,2,figsize=(11,4))
        for v in vessels:
            points=db.execute("SELECT t,lon,lat,speed FROM positions WHERE vessel=? AND t>=? AND t<? ORDER BY t",
                              [v,start,end]).fetchnumpy()
            ax[0].plot(points["lon"],points["lat"],".-",markersize=3,label=str(v))
            ax[1].plot((points["t"]-start)/60,points["speed"],".-",markersize=3,label=str(v))
        ax[0].set(xlabel="Longitude",ylabel="Latitude")
        ax[0].set_aspect(1/np.cos(np.deg2rad(float(np.mean(points["lat"])))))
        ax[1].set(xlabel="Minutes from interval start",ylabel="Reported speed (knots)")
        ax[0].legend(fontsize=7)
        fig.suptitle(f"{kind} | source event {event} | maximum support gap {gap:.0f} s")
        fig.tight_layout()
        fig.savefig(OUT/(kind+".png"),dpi=140)
        plt.close(fig)
    print("Saved source-position plots",flush=True)

if __name__ == "__main__":
    started=time.time()
    load_events()
    load_positions()
    join_coverage()
    plots()
    (OUT/'runtime.json').write_text(json.dumps({'elapsed_seconds':time.time()-started,'duckdb':duckdb.__version__,'numpy':np.__version__},indent=2))

