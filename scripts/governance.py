#!/usr/bin/env python3
import sys,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from framework import bundled,read,validate
from framework.registry import plan,parser
if __name__=='__main__':
    a=parser().parse_args();p=bundled()
    if a.operation=='validate': r={'valid':True,'version':validate(read(a.input) if a.input else p)['version']}
    elif a.operation=='plan': r=plan(p,read(a.input),'framework')
    elif a.operation=='status':r={'version':p['version'],'status':p['status']}
    else:raise SystemExit('Usar ax-data-gov para registro de versiones del workspace; este repo es la fuente canónica.')
    if a.out:
        from framework import write
        write(a.out,r,replace=False)
    print(json.dumps(r,ensure_ascii=False,indent=2))
