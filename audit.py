"""Portable Chrome policy audit; read JSON snapshot, do not change registry."""
import argparse,json
from pathlib import Path

def assess(actual, desired):
    findings=[]
    for name, expected in sorted(desired.items()):
        observed=actual.get(name)
        match=name in actual and type(observed) is type(expected) and observed==expected
        findings.append({"policy":name,"expected":expected,"observed":observed,"status":"PASS" if match else "FAIL"})
    return findings

def main():
    p=argparse.ArgumentParser()
    p.add_argument("snapshot",type=Path);p.add_argument("--baseline",type=Path,default=Path("baseline.json"))
    a=p.parse_args(); results=assess(json.loads(a.snapshot.read_text()),json.loads(a.baseline.read_text()))
    print(json.dumps(results,indent=2));raise SystemExit(any(r["status"]=="FAIL" for r in results))
if __name__=="__main__":main()
