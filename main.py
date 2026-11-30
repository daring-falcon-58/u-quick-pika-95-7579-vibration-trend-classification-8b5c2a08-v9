import json,os
f=os.listdir('/input')[0]
t,v=json.load(open('/input/'+f)).values()
s=sorted(v)
m,g=max((y/x,x)for x,y in zip(s[3:-4]+[1],s[4:-3]+[1]))
p=[w for w in zip(t,v)if m<=1.55 or w[1]>g]
l='no_change';o=None
if len(p)>14 and p[-1][0]-p[0][0]>=14:
 u=len(p)//6;q=[sorted(w[1]for w in p[i*u:i*u+u])[u//2]for i in range(6)];r=max(q)/min(q)
 if r>=1.271:
  if[i for i in range(5)if q[i+1]>q[i]*r**.5]:j=[i for i in range(5)if q[i+1]>q[i]*r**.5][0];l='spike_recovery'if q[-1]<=.75*max(q)else'step_stable';o=[w for w in p[j*u:]if w[1]>=(q[j]*q[j+1])**.5][0][0]
  else:l='sustained_rise';o=[w for w in p[u:]if w[1]>=q[1]*r**.15][0][0]
else:l='insufficient_data'
json.dump({'label':l,'onset_time':o},open('/output/'+f[:-2]+'out','w'))