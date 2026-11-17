import numpy as np
from scipy.spatial.transform import Rotation
from scipy.optimize import least_squares
import json
rng=np.random.default_rng(42)
z=np.array([0,0,1.]);targets=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1.]])
def residual(x):
 n=np.array([np.sin(x[0]),0,np.cos(x[0])]);m=np.array([np.sin(x[1])*np.cos(x[2]),np.sin(x[1])*np.sin(x[2]),np.cos(x[1])])
 S=Rotation.from_rotvec(x[3:6]).as_matrix()
 a=x[6:12];b=x[12:18]
 v=Rotation.from_rotvec(-a[:,None]*n).apply(np.tile(z,(6,1)))
 v=Rotation.from_rotvec(-b[:,None]*m).apply(v)
 return (v@S-targets).ravel()
bound=np.deg2rad(85)
lo=np.r_[[0,0,-np.pi],[-6]*3,[-bound]*12];hi=np.r_[[np.pi,np.pi,np.pi],[6]*3,[bound]*12]
best=1e9
for i in range(80):
 x=rng.uniform(lo,hi);x[3:6]=rng.uniform(-2,2,3)
 r=least_squares(residual,x,bounds=(lo,hi),max_nfev=450,ftol=1e-9,xtol=1e-9,gtol=1e-9)
 err=np.linalg.norm(r.fun)
 if err<best:
  best=err;print(i,best,np.rad2deg(r.x),flush=True)
  open('/tmp/imu_search_best.json','w').write(json.dumps({'error':best,'x':r.x.tolist()}))
 if best<1e-7:break
