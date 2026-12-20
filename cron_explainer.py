#!/usr/bin/env python3
"""Explain a cron expression in plain English and Arabic. Offline, no dependencies."""
import sys

MONTHS=["","January","February","March","April","May","June","July","August","September","October","November","December"]
MONTHS_AR=["","يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"]
DAYS=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]
DAYS_AR=["الأحد","الاثنين","الثلاثاء","الأربعاء","الخميس","الجمعة","السبت"]
ALIASES={"@hourly":"0 * * * *","@daily":"0 0 * * *","@midnight":"0 0 * * *","@weekly":"0 0 * * 0","@monthly":"0 0 1 * *","@yearly":"0 0 1 1 *","@annually":"0 0 1 1 *"}

def parse_field(field, lo, hi, names=None):
    """Return sorted list of values for one cron field; raise ValueError if invalid."""
    values=set()
    for part in field.split(","):
        step=1
        if "/" in part:
            part, step_s = part.split("/",1)
            step=int(step_s)
            if step<=0: raise ValueError("step must be positive")
        if part=="*":
            start,end=lo,hi
        elif "-" in part:
            a,b=part.split("-",1)
            start,end=_val(a,names),_val(b,names)
        else:
            start=end=_val(part,names)
        if not (lo<=start<=hi and lo<=end<=hi and start<=end):
            raise ValueError(f"value out of range {lo}-{hi}: {field}")
        values.update(range(start,end+1,step))
    return sorted(values)

def _val(token,names):
    if names and token.upper() in names: return names[token.upper()]
    return int(token)

def _join(vals, names=None):
    return ", ".join(str(names[v]) if names else str(v) for v in vals)

def explain(expr):
    expr=ALIASES.get(expr.strip().lower(), expr.strip())
    parts=expr.split()
    if len(parts)!=5: raise ValueError("cron needs 5 fields: minute hour day month weekday")
    minute,hour,dom,month,dow=parts
    minutes=parse_field(minute,0,59); hours=parse_field(hour,0,23)
    doms=parse_field(dom,1,31)
    months=parse_field(month,1,12,{m[:3].upper():i for i,m in enumerate(MONTHS) if m})
    dows=parse_field(dow,0,7,{d[:3].upper():i for i,d in enumerate(DAYS)})
    dows=sorted({0 if d==7 else d for d in dows})
    en=[]; ar=[]
    if minute=="*" and hour=="*":
        en.append("every minute"); ar.append("كل دقيقة")
    elif minute.startswith("*/"):
        en.append(f"every {minute[2:]} minutes"); ar.append(f"كل {minute[2:]} دقيقة")
    elif hour=="*":
        en.append(f"at minute {_join(minutes)} of every hour"); ar.append(f"عند الدقيقة {_join(minutes)} من كل ساعة")
    else:
        times=", ".join(f"{h:02d}:{m:02d}" for h in hours for m in minutes)
        en.append(f"at {times}"); ar.append(f"الساعة {times}")
    if dom!="*": en.append(f"on day {_join(doms)} of the month"); ar.append(f"يوم {_join(doms)} من الشهر")
    if month!="*": en.append(f"in {_join(months,MONTHS)}"); ar.append(f"في {_join(months,MONTHS_AR)}")
    if dow!="*": en.append(f"on {_join(dows,DAYS)}"); ar.append(f"يوم {_join(dows,DAYS_AR)}")
    if dom=="*" and month=="*" and dow=="*": en.append("every day"); ar.append("كل يوم")
    return " ".join(en), " ".join(ar)

def main(argv=None):
    argv=sys.argv[1:] if argv is None else argv
    if not argv:
        print('Usage: python3 cron_explainer.py "30 9 * * 1-5"'); return 2
    try:
        en,ar=explain(" ".join(argv))
    except ValueError as e:
        print(f"Invalid cron expression: {e}"); return 1
    print(en); print(ar); return 0

if __name__=="__main__":
    raise SystemExit(main())
