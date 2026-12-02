#!/usr/bin/env python3
import argparse,shutil,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from framework import bundled
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();bundled();shutil.copytree(ROOT/'framework',a.out,ignore=shutil.ignore_patterns('__pycache__','*.pyc'));print(a.out)
