#!/usr/bin/env python3
"""Review theatre prompt-book cue sequences from CSV."""
import argparse,csv
from pathlib import Path

def analyze_cues(rows):
    errors=[]; warnings=[]; seen=set(); standby_orders=set(); go_orders=set()
    for line,row in enumerate(rows,start=2):
        cue=str(row.get("cue_id","")).strip()
        if not cue: errors.append(f"line {line}: missing cue_id"); continue
        if cue in seen: errors.append(f"line {line}: duplicate cue_id {cue}")
        seen.add(cue)
        if not str(row.get("description","")).strip(): warnings.append(f"line {line}: {cue} has no description")
        try:
            standby=int(row["standby_order"]) if str(row.get("standby_order","")).strip() else None
            go=int(row["go_order"]) if str(row.get("go_order","")).strip() else None
        except ValueError:
            errors.append(f"line {line}: standby_order and go_order must be integers"); continue
        if standby is None and go is not None: errors.append(f"line {line}: {cue} has GO without standby")
        if standby is not None and go is None: warnings.append(f"line {line}: {cue} has standby but no GO")
        if standby is not None and go is not None and go<standby: errors.append(f"line {line}: {cue} GO occurs before standby")
        if standby is not None:
            if standby in standby_orders: errors.append(f"line {line}: duplicate standby order {standby}")
            standby_orders.add(standby)
        if go is not None:
            if go in go_orders: errors.append(f"line {line}: duplicate GO order {go}")
            go_orders.add(go)
    return {"count":len(rows),"errors":errors,"warnings":warnings}

def render_report(result):
    out=["# Cue sheet review","",f'Rows reviewed: {result["count"]}',f'Errors: {len(result["errors"])} · Warnings: {len(result["warnings"])}',""]
    for title,key in [("Errors","errors"),("Warnings","warnings")]:
        out += [f"## {title}",""] + ([f"- {x}" for x in result[key]] or ["- None"]) + [""]
    return "\n".join(out)

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("csv_file"); p.add_argument("--report",default="cue-report.md"); a=p.parse_args()
    try:
        with open(a.csv_file,newline="",encoding="utf-8-sig") as f: rows=list(csv.DictReader(f))
        if not rows: p.error("CSV contains no cue rows")
        result=analyze_cues(rows); Path(a.report).write_text(render_report(result),encoding="utf-8")
        print(render_report(result)); print("Report written to",a.report)
    except OSError as e: p.error(str(e))
if __name__=="__main__": main()
