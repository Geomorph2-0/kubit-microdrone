"""Summarize motor-disabled ESP-Drone bench logs; no automatic flight acceptance."""
import argparse,hashlib,json,math,re,statistics as st
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('log',type=Path);p.add_argument('--start',type=int,default=50000);p.add_argument('--end',type=int,default=350000);a=p.parse_args()
data=a.log.read_bytes();num=r'[+-]?\d+\.\d+';vec=rf'({num}),({num}),({num})'
pat=re.compile(rf'I \((\d+)\) imu_bench: RPY\[deg\]={vec} gyro\[dps\]={vec} \|a\|=({num}) acc\[g\]={vec} raw_acc\[g\]={vec}')
rows=[];bad=[];faults=[];counts=[];starts=[];cal=[];warnings=[]
for n,line in enumerate(data.decode('utf8',errors='replace').splitlines(),1):
 line=re.sub(r'\x1b\[[0-9;]*m','',line).strip()
 if 'app_init: Project name:' in line: starts.append({'line':n,'text':line})
 if 'Calibration complete;' in line: cal.append({'line':n,'text':line})
 if re.match(r'W \(\d+\)',line): warnings.append({'line':n,'text':line})
 if re.match(r'E \(\d+\)',line) or any(t in line for t in ['Guru Meditation','Brownout','abort()','INVALID all-six','Calibration timed out','No fresh IMU','IMU sample gap']): faults.append({'line':n,'text':line})
 c=re.search(r'\((\d+)\).*?(?:Bus reads|Stopped counts): ok=(\d+) failed=(\d+) invalid=(\d+)',line)
 if c: counts.append(dict(zip(['ms','ok','failed','invalid'],map(int,c.groups()))))
 if 'RPY[deg]=' not in line and 'raw_acc[g]=' not in line: continue
 m=pat.fullmatch(line)
 if not m: bad.append({'line':n,'text':line});continue
 v=list(map(float,m.groups()[1:]));t=int(m[1])
 if rows and t<=rows[-1]['ms']:faults.append({'line':n,'text':'non-increasing attitude timestamp'})
 rows.append({'ms':t,'rpy':v[:3],'gyro':v[3:6],'printed_norm':v[6],'acc':v[7:10],'raw_acc':v[10:13]})
w=[r for r in rows if a.start<=r['ms']<=a.end]
def stats(vals):return {'mean':st.mean(vals),'population_sd':st.pstdev(vals),'min':min(vals),'max':max(vals)}
s={'start_ms':a.start,'end_ms':a.end,'rows':len(w)}
if w:
 s.update({'first_ms':w[0]['ms'],'last_ms':w[-1]['ms'],'observed_span_ms':w[-1]['ms']-w[0]['ms'],'largest_logged_attitude_gap_ms':max((y['ms']-x['ms'] for x,y in zip(w,w[1:])),default=0)})
 for k in ['rpy','gyro','acc','raw_acc']:s[k]=[stats([r[k][i] for r in w]) for i in range(3)]
 for k in ['acc','raw_acc']:s[k+'_norm_g']=stats([math.sqrt(sum(v*v for v in r[k])) for r in w])
 s['rpy_first']=w[0]['rpy'];s['rpy_last']=w[-1]['rpy']
wc=[c for c in counts if a.start<=c['ms']<=a.end]
if len(wc)>1:
 f,l=wc[0],wc[-1];s['counter_interval']={'first':f,'last':l,'elapsed_s':(l['ms']-f['ms'])/1000,'ok_delta':l['ok']-f['ok'],'failed_delta':l['failed']-f['failed'],'invalid_delta':l['invalid']-f['invalid'],'successful_reads_per_s':(l['ok']-f['ok'])/((l['ms']-f['ms'])/1000)}
result={'source':str(a.log),'sha256':hashlib.sha256(data).hexdigest(),'parsed_attitude_rows':len(rows),'first_attitude_ms':rows[0]['ms'] if rows else None,'last_attitude_ms':rows[-1]['ms'] if rows else None,'malformed_attitude_rows':bad,'fault_records':faults,'warnings':warnings,'application_startups':starts,'calibration_messages':cal,'last_counters':counts[-1] if counts else None,'max_failed':max((c['failed'] for c in counts),default=None),'max_invalid':max((c['invalid'] for c in counts),default=None),'window':s,'scope':'Static sensor-only bench; logged attitude spacing is not per-interrupt acquisition timing. Counters count serviced reads, not every internal sample. No flight or full calibration acceptance.'}
print(json.dumps(result,indent=2,allow_nan=False))
