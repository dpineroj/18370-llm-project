"""Check that targeted verifiers reject pre-correction Final Answer text.

The answer reader is patched in memory; repository answer files are never swapped.
This only tests the known regressions, not general answer-binding coverage.
"""
from pathlib import Path
import subprocess
import sys
import json

ROOT=Path(__file__).resolve().parents[2]
targets=[('hard',46),('hard',67),('hard',69),('medium',56),('medium',64)]
worker=r'''
import sys,runpy,subprocess
from pathlib import Path
root=Path.cwd();sys.path.insert(0,str(root));sys.path.insert(0,str(root/'verify'))
from tools.schema import parse_entry,final_answer
import _lib.answer as binding
tier,n=sys.argv[1],int(sys.argv[2]);path=f'q1/{tier}/{n:02}.md'
old=subprocess.run(['git','show','HEAD:'+path],capture_output=True,check=True,timeout=15).stdout.decode('utf-8')
old_final=final_answer(parse_entry(old))
binding.final_answer_text=lambda *args,**kwargs:old_final
runpy.run_path(str(root/f'verify/{tier}/{n:02}.py'),run_name='__main__')
'''
results=[]
for tier,n in targets:
    r=subprocess.run([sys.executable,'-c',worker,tier,str(n)],cwd=ROOT,capture_output=True,text=True,encoding='utf-8',timeout=90)
    failed=[line for line in r.stdout.splitlines() if line.startswith('FAIL')]
    result={'id':f'1.{n}.{tier}','exit_code':r.returncode,'failed_checks':failed,'stderr':r.stderr}
    results.append(result)
    print(result['id'],r.returncode,failed,flush=True)
    assert r.returncode==1 and failed and 'Traceback' not in r.stderr,result
Path(__file__).with_name('old_answer_regression_results.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
