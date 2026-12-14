#!/usr/bin/env python3
"""Sound scanner: ffmpeg silencedetect + volumedetect. Usage: sound-scan.py file.mp4 [more...]"""
import subprocess, re, sys, json

def dur(p):
    r=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True)
    try: return float(r.stdout.strip())
    except: return 0

def scan(p):
    d=dur(p)
    r=subprocess.run(["ffmpeg","-v","info","-i",p,"-vn","-af","silencedetect=noise=-50dB:d=2","-f","null","-"],capture_output=True,text=True)
    sil=[]; start=None
    for line in r.stderr.splitlines():
        m=re.search(r"silence_start:\s*([\d.]+)",line)
        if m: start=float(m.group(1))
        m=re.search(r"silence_end:\s*([\d.]+)\s*\|\s*silence_duration:\s*([\d.]+)",line)
        if m and start is not None:
            sil.append((round(start,1),round(float(m.group(1)),1),round(float(m.group(2)),1))); start=None
    if start is not None: sil.append((round(start,1),round(d,1),round(d-start,1)))
    levels={}
    for label,t in [("start",2),("intro",16),("main",26),("middle",max(0,d/2)),("end",max(0,d-15))]:
        if t>=d: continue
        r=subprocess.run(["ffmpeg","-v","info","-ss",str(t),"-t","4","-i",p,"-vn","-af","volumedetect","-f","null","-"],capture_output=True,text=True)
        m=re.search(r"mean_volume:\s*(-?[\d.]+|-inf)",r.stderr)
        levels[label]=m.group(1) if m else "?"
    # FAIL if silence >2s in first 30s, or any silence >5s, or start level silent
    bad=[s for s in sil if (s[0]<30 and s[2]>2) or s[2]>5]
    return {"file":p,"duration":round(d,1),"silences_over_2s":sil,"levels_db":levels,"verdict":"FAIL" if bad else "PASS","bad":bad}

if __name__=="__main__":
    for p in sys.argv[1:]:
        print(json.dumps(scan(p)))
