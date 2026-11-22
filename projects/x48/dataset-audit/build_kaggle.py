"""Build a standalone Kaggle script from the checked-in audit modules."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent
JOB=ROOT/"kaggle-job"
JOB.mkdir(exist_ok=True)
sources={name:(ROOT/name).read_text(encoding="utf-8") for name in
         ["download.py","audit.py","checks.py","further_checks.py"]}
bootstrap="""import json,sys,subprocess,time,traceback,shutil
from pathlib import Path
started=time.time()
root=Path('/kaggle/temp/x48-audit')
root.mkdir(parents=True,exist_ok=True)
output=Path('/kaggle/working/x48-audit-results')
output.mkdir(exist_ok=True)
subprocess.run([sys.executable,'-m','pip','install','-q','duckdb==2.0.1','matplotlib'],check=True)
SOURCES = """+repr(sources)+"""
for name,source in SOURCES.items():
    (root/name).write_text(source,encoding='utf-8')
status={'status':'running'}
try:
    for name in SOURCES:
        print('RUNNING '+name,flush=True)
        subprocess.run([sys.executable,'-u',str(root/name)],check=True,cwd=root)
    status['status']='complete'
except Exception:
    status['status']='failed'
    status['error']=traceback.format_exc()
    raise
finally:
    status['elapsed_seconds']=time.time()-started
    if (root/'results').exists():
        shutil.copytree(root/'results',output,dirs_exist_ok=True)
    for name in ['sources.json']+list(SOURCES):
        if (root/name).exists(): shutil.copyfile(root/name,output/name)
    (output/'run_status.json').write_text(json.dumps(status,indent=2))
    shutil.make_archive('/kaggle/working/x48-audit-results','zip',output)
    print(json.dumps(status),flush=True)
"""
(JOB/"run_audit.py").write_text(bootstrap,encoding="utf-8")
metadata=dict(id="rashmithachamikara/x48-brest-dataset-feasibility-audit",
 title="X48 Brest Dataset Feasibility Audit",code_file="run_audit.py",
 language="python",kernel_type="script",is_private=True,enable_gpu=False,
 enable_internet=True,dataset_sources=[],competition_sources=[],kernel_sources=[])
(JOB/"kernel-metadata.json").write_text(json.dumps(metadata,indent=2),encoding="utf-8")
print(JOB)

