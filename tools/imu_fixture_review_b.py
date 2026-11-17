#!/usr/bin/env python3
"""Review B concept envelopes and sketches, no CAD / firmware / hardware control."""
import sys, json, math, itertools
from pathlib import Path
import numpy as np
import imu_fixture_review as old
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/hardware/imu-fixture-review/review-b'
BASE_GEOMETRY=old.geometry
p=json.loads(old.PARAMS.read_text())
p.update(base_width=80., pitch_height_above_base=75.,roll_axis_y=20.,roll_horn_x=36.,tray_start_x=39.,tray_length=36.,tray_width=36.,board_length=24.,board_width=20.,board_component_height=10.)
p['status']='Review B concept only; full board/connector envelope provisional; approval pending'
p['payload_type']='Complete breakout PCB including components and retained connectors inside assumed envelope; flexible lead separately assessed'
p['unmeasured']=[s for s in p['unmeasured'] if 'SG90 safe travel' not in s]+['Per-unit SG90 pulse map and loaded behavior, accepting established 180-degree travel','Complete board AND connector bounding box, mounting flatness and lead exit','Pitch screw access corridor and actual horn/screw geometry']

def geometry(p,a=0.,b=0.):
    items,o,ro=BASE_GEOMETRY(p,0.,0.)
    def setbox(ob,lo,hi):
        lo,hi=np.array(lo,float),np.array(hi,float)
        ob.center=o+(lo+hi)/2;ob.half=(hi-lo)/2
    for ob in items:
        if ob.name=='arm channel floor':setbox(ob,[-8,0,-25],[31,30,-23.5])
        if ob.name=='arm channel near wall':setbox(ob,[-8,0,-25],[31,1.5,-8])
        if ob.name=='arm channel far wall':setbox(ob,[-8,28.5,-25],[31,30,-8])
        if ob.name=='roll cradle rear pad':setbox(ob,[7,10,-23.5],[12,24,-17])
        if ob.name=='roll cradle front pad':setbox(ob,[26,10,-23.5],[30,24,-17])
        if ob.name in ['roll servo case','roll servo tabs']:ob.center+=np.array([4,0,0])
        if ob.name=='B shaft':setbox(ob,[31.3,18,-2],[36,22,2])
        if ob.name=='sensor chip':
            # Entire upper component/connector keep-out, not just one IC.
            ob.name='components + connector envelope'
            setbox(ob,[57-12,20-10,10.1],[57+12,20+10,20.1])
            ob.color='#b6cfbf'
    # Local gusset envelope behind tray; same rigid rotating group.
    for yy in [12.,26.5]:
        items.append(old.Box('tray gusset','roll',o+np.array([42.,yy+.75,1.]),np.array([3.,.75,4.]),np.eye(3),old.CARD,True))
    ra,rb=old.rot('y',a),old.rot('x',b)
    for ob in items:
        if ob.group=='roll':
            ob.center=o+ra@(ro+rb@(ob.center-o-ro));ob.rotation=ra@rb@ob.rotation
        elif ob.group=='arm':
            ob.center=o+ra@(ob.center-o);ob.rotation=ra@ob.rotation
    return items,o,ro
old.geometry=geometry
old.OUT=OUT

def checks():
    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/'parameters.json').write_text(json.dumps(p,indent=2)+'\n')
    # Existing check writes new outputs only, into review-b.
    old.check(p)
    records=[]
    for face,a,b in old.POSES:
        q=(b-45)/2
        r=old.rot('y',a)@old.rot('x',45)@old.rot('x',q)@old.rot('x',q)@old.rot('z',45)
        f=r.T@np.array([0,0,1.]);target=np.zeros(3);target['XYZ'.index(face[1])]=1 if face[0]=='+' else -1
        assert np.linalg.norm(f-target)<1e-12
        records.append(dict(face=face,a=a,qB=q,qC=q,f=f.tolist()))
    from scipy.spatial.transform import Rotation
    m=np.array([1,1,0.])/math.sqrt(2)
    S=np.array([[.5,.5,1/math.sqrt(2)],[.5,.5,-1/math.sqrt(2)],[-1/math.sqrt(2),1/math.sqrt(2),0.]])
    assert np.allclose(S.T@S,np.eye(3)) and np.linalg.det(S)>0
    d=[]
    for face,a,b in [('+X',-90,-90),('-X',90,-90),('+Y',-90,90),('-Y',90,90),('+Z',0,-90),('-Z',0,90)]:
        r=old.rot('y',a)@Rotation.from_rotvec(m*math.radians(b)).as_matrix()@S
        f=r.T@np.array([0,0,1.]);target=np.zeros(3);target['XYZ'.index(face[1])]=1 if face[0]=='+' else -1
        assert np.linalg.norm(f-target)<1e-12
        d.append(dict(face=face,a=a,b=b,f=f.tolist(),error=float(np.linalg.norm(f-target))))
    (OUT/'alternative-kinematics.json').write_text(json.dumps(dict(serial_SG90=records,oblique_two_SG90=dict(axis_A=[0,1,0],axis_B_at_zero=m.tolist(),S=S.tolist(),poses=d,required_spans_deg=[180,180],endpoint_reserve_deg=0),scope='ideal kinematics only; oblique and serial mechanics NOT collision validated'),indent=2)+'\n')
    # Upper bound for B horn's gravity bending from assumed payload, not shaft rating.
    print('Alternative tables PASS; original source/firmware unchanged')


def scene(s,p,screen_center,scale,camera=(1,-1,.65),a=0,b=0,axes=True,brace=True):
    objects,o,ro=geometry(p,a,b)
    pr,cam=old.project(camera,np.array([0,0,47.]),scale,screen_center)
    faces=[];keepouts=[]
    for ob in objects:
        verts=ob.vertices()
        if ob.name=='components + connector envelope':keepouts.append(verts);continue
        if ob.name=='brace envelope':
            lo,hi=verts.min(0),verts.max(0)
            vvlist=[]
            for yy in [lo[1],hi[1]-1.5]:
                v=np.array([[lo[0],yy,lo[2]],[hi[0],yy,lo[2]],[hi[0],yy,hi[2]],
                            [lo[0],yy+1.5,lo[2]],[hi[0],yy+1.5,lo[2]],[hi[0],yy+1.5,hi[2]]])
                for f in [[0,1,2],[3,5,4],[0,3,4,1],[1,4,5,2],[0,2,5,3]]:vvlist.append(v[f])
        elif ob.name=='tray gusset':
            # Local triangle rises from tab at x=39 to tray underside z=5.
            lo=-ob.half;hi=ob.half
            v=np.array([[lo[0],lo[1],lo[2]],[lo[0],lo[1],hi[2]],[hi[0],lo[1],hi[2]],
                        [lo[0],hi[1],lo[2]],[lo[0],hi[1],hi[2]],[hi[0],hi[1],hi[2]]])@ob.rotation.T+ob.center
            vvlist=[v[f] for f in [[0,1,2],[3,5,4],[0,3,4,1],[1,4,5,2],[0,2,5,3]]]
        else:vvlist=[verts[f] for f in old.FACES]
        for vv in vvlist:
            n=np.cross(vv[1]-vv[0],vv[2]-vv[0]);n=n/(np.linalg.norm(n)+1e-12)
            light=.87+.15*abs(n@np.array([.3,-.4,.86]))
            faces.append((vv.mean(0)@cam,vv,old.shade(ob.color,light)))
    for _,verts,col in sorted(faces,key=lambda t:t[0]):s.poly(pr(verts),fill=col,stroke=old.INK,width=.45 if scale<2 else .65)
    for verts in keepouts:
        for i,j in itertools.combinations(range(8),2):
            if np.sum(old.SIGNS[i]!=old.SIGNS[j])==1:s.line(pr(verts[i]),pr(verts[j]),'#648f77',.65,True)
    ra,rb=old.rot('y',a),old.rot('x',b)
    def w(local):return o+ra@np.array(local)
    def r(local):return o+ra@(ro+rb@(np.array(local)-ro))
    if axes:
        s.line(pr(o+[0,-43,0]),pr(o+[0,36,0]),old.BLUE,1.,True)
        s.line(pr(w([-5,20,0])),pr(w([85,20,0])),old.TEAL,1.,True)
        board=next(ob for ob in objects if ob.name=='IMU board')
        start=board.center+board.rotation@np.array([0,0,1.])
        for k,col in [(0,old.RED),(1,old.TEAL)]:
            end=pr(start+board.rotation[:,k]*12)
            s.arrow(pr(start),end,col,1.,4)
            if scale>2.5:s.text(end[0]+3,end[1]-3,'XY'[k],8,col,True)
        # Screw access openings indicated, actual sizes pending.
        th=np.linspace(0,2*np.pi,33)
        ac=np.array([w([2.5*np.cos(t),3.1,2.5*np.sin(t)]) for t in th])
        bc=np.array([r([39.1,20+2.5*np.cos(t),2.5*np.sin(t)]) for t in th])
        if cam @ ra[:,1] > 0.1:s.poly(pr(ac),fill='#ffffff',stroke=old.INK,width=.5)
        if cam @ (ra@rb)[:,0] > 0.1:s.poly(pr(bc),fill='#ffffff',stroke=old.INK,width=.5)
    return pr,o,w,r
old.scene=scene

def header(s,title,subtitle,page):
    s.text(32,36,'MICRODRONE / IMU CALIBRATION FIXTURE',10,old.TEAL,True)
    s.text(32,67,title,25,old.INK,True)
    s.text(32,88,subtitle,11,'#5b6d79')
    s.line([32,103],[1158,103],'#b7c5cc',.8)
    s.text(1158,36,f'REVIEW B / 06 NOV 2026 / {page:02d}',9,anchor='end')
    s.line([32,809],[1158,809],'#b7c5cc',.8)
    s.text(32,827,'CONCEPT REVIEW ONLY | Dimensions in mm | Not for cutting | Real hardware and loaded performance unverified',9)
    s.text(1158,827,'Approval pending / Phases 1-3',9,anchor='end')
old.header=header

def textblock(s,x,y,title,lines,width=0):
    s.text(x,y,title,12,old.TEAL,True)
    s.lines(x,y+24,lines,11,leading=17)

def table(s,x,y,widths,rows,rowheights,font=10):
    for ri,row in enumerate(rows):
        xx=x;h=rowheights[ri] if isinstance(rowheights,list) else rowheights
        for ci,(txt,wid) in enumerate(zip(row,widths)):
            fill=old.INK if ri==0 else ('#f0f5f7' if ri%2 else '#ffffff')
            s.poly([[xx,y],[xx+wid,y],[xx+wid,y+h],[xx,y+h]],fill=fill,stroke='#cbd7de',width=.5)
            s.lines(xx+8,y+17,txt.split('\n'),font,'#ffffff' if ri==0 else old.INK,ri==0,leading=14)
            xx+=wid
        y+=h
    return y

def decision_sheet(s,p,v):
    header(s,'Two actuators are sufficient','Preferred: SG90 pitch + verified wide-travel positional roll. No purchase or detailed fabrication authorized.',1)
    textblock(s,32,133,'RECOMMENDATION',[
        'Retain the perpendicular axes, short folded arm and flat taped-board tray.',
        'The 45-degree board mounting needs 90 degrees of pitch and 270 degrees of roll.',
        'Accept the roll unit only after >=280 degrees of smooth usable travel is measured.',
        'SER0053 is a candidate; its range, backlash and loaded accuracy are not yet validated.'
    ])
    textblock(s,666,133,'NEW FINDING',[
        'Two ordinary 180-degree SG90s can reach all six faces',
        'with axes 45 degrees apart and different tray indexing.',
        'Both joints use their full travel, leaving zero reserve.',
        'This is a valid alternative, not a proven mechanical build.'
    ])
    rows=[['Criterion','A / wide roll','B / three SG90s','C / 2:1 transmission','D / 45-degree axes'],
      ['Actuators / reach','2 / exact','3 / exact','2 / ideal ratio','2 / exact'],
      ['Joint spans','90 / 270 deg','90 / 135 / 135 deg','90 / 135 motor deg','180 / 180 deg'],
      ['Endpoint reserve','Pitch 45; roll >=5 deg','Pitch 45; rolls 22.5 deg','Pitch 45; roll 22.5 deg','Zero at both joints'],
      ['Extra mechanism','One roll cradle; tray tab','Moving cradle + servo','Wheels, axle, supports,\nbelt/tension adjustment','Oblique cradle +\nnew tray indexing'],
      ['Lash / stability','Two gear trains;\nstiffness to test','Roll errors add;\nmore bending','Motor error multiplied;\ntransmission error added','Two gear trains;\nendpoint trim limited'],
      ['Moving mass budget','~27 g','~39-45 g','~32-42 g','~27-33 g'],
      ['Pitch gravity estimate','~0.10 kgf.cm','~0.17-0.20 kgf.cm','~0.12-0.17 kgf.cm','Layout dependent'],
      ['Cardboard / assembly','Best / simple square folds','Possible / more interfaces','Least attractive / precise','Possible / 45-deg alignment'],
      ['Incremental cost','US$5 reference servo\n+ shipping / taxes','Zero if third SG90 owned','Extra transmission parts;\nprice not established','Zero if two SG90s owned'],
      ['Later 3D printing','Simple rigid cradles','Feasible; still 3 joints','Improves wheel accuracy','Improves axis alignment']]
    table(s,32,250,[172,238,238,238,240],rows,[30,31,31,31,45,45,31,31,31,45,31],10)
    textblock(s,32,728,'WHY A WINS',[
        'Two direct drives, comfortable travel reserve, ordinary square card mounts and no added shaft or transmission.',
        'D is cheaper but consumes both endpoints; B and C introduce more compliance, parts and assembly work.'
    ])
    s.text(32,794,'Published specs: dfrobot.com/product-2118.html | towerpro.com.tw/product/sg90-analog/ | checked 06 Nov 2026',8)

def alternatives_sheet(s,p,v):
    header(s,'Alternatives checked, limits made explicit','Kinematic reachability is separate from clearance, servo accuracy and the ability to fabricate a stiff mechanism.',2)
    textblock(s,32,133,'D / EXACT TWO-SG90 COUNTEREXAMPLE',[
        'A axis: world Y. B axis at zero: m = (1,1,0) / sqrt(2).',
        'Axes are 45 degrees apart; B follows A. R = Ry(a) Rot(m,b) S.',
        'S columns are sensor X, Y and Z at the joint-center position:'
    ])
    s.lines(50,222,['[ 0.5       0.5        +0.707107 ]',
                    '[ 0.5       0.5        -0.707107 ]',
                    '[-0.707107  +0.707107   0       ]'],13,leading=20)
    table(s,32,296,[160,160,160],[['Face up','A angle','B angle'],['+X','-90 deg','-90 deg'],['-X','+90 deg','-90 deg'],['+Y','-90 deg','+90 deg'],['-Y','+90 deg','+90 deg'],['+Z','0 deg','-90 deg'],['-Z','0 deg','+90 deg']],29,10)
    textblock(s,32,529,'MECHANICAL CONSEQUENCE',[
        'At joint centers the board is vertical; its plane contains B and Z.',
        'Board X/Y lie at +/-45 degrees within that plane.',
        'A folded 45-degree saddle can set the oblique servo direction.',
        'Both joints require their full 180-degree range. No reserve remains',
        'for mounting error, pulse trimming or comfortable endpoint approach.',
        'The larger pitch sweep needs a separate clearance study.',
        'This table does not authorize building from Review B drawings.'
    ])
    textblock(s,610,133,'B / SERIAL ROLL IS PLAUSIBLE, BUT LARGER',[
        'B horn -> folded cradle carrying C body -> C horn -> tray.',
        'Parallel axes suffice for orientation; offset adds translation.',
        'Coaxial stacking needs ~29-35 mm more axial packaging.',
        'Likely board reach: ~85-95 mm; pivot height must be revisited.',
        'B carries C mass and cantilever bending, not just roll torque.',
        'Separate cable loops at pitch, B and C; roll backlash adds.',
        'Do not reuse A clearance results for a three-servo assembly.'
    ])
    textblock(s,610,304,'C / 2:1 ROLL TRANSMISSION',[
        '270 degrees output / 2 = 135 degrees SG90 input.',
        'Ideal output torque is half the input; friction reduces it further.',
        'Motor angular error doubles before belt/gear error is added.',
        'Needs two wheels, an output axle, supports and tension control.',
        'Card gears wear; cord can slip; belt tension loads the shaft.',
        'A 1.5:1 ratio uses all 180 degrees and leaves no reserve.',
        'A printed supported drive is credible later, but not simpler now.'
    ])
    textblock(s,610,475,'WHAT DOES NOT SOLVE THE ORIGINAL LIMIT',[
        'Moving axis locations changes clearance, not orientation reach.',
        'Changing only board yaw cannot fix the centered 180/180 layout.',
        'An outer vertical yaw cancels: (Rz(yaw) Q).T z = Q.T z.',
        '45-degree in-plane board mounting minimizes the original pitch span.',
        'A bounded multi-start search found no reserve-rich two-SG90 result;',
        'that failed search is not a general impossibility proof.'
    ])
    textblock(s,32,706,'MINIMUM PRACTICAL COUNT: TWO',[
        'One fixed-axis joint traces a small circle of gravity vectors and cannot visit all six independent signed axes.',
        'A one-motor cam/indexer could impose a multi-axis sequence, but adds mechanisms outside the simplicity objective.',
        'Three SG90s are a fallback with reserve, not an unavoidable actuator minimum.'
    ])

def assembly_sheet(s,p,v):
    header(s,'Preferred mechanical concept','SG90 pitch + SER0053-reference roll / complete board at 45 degrees / dimensions provisional',3)
    s.text(32,127,'01  ISOMETRIC / a=0, b=0',12,old.TEAL,True)
    s.line([730,117],[730,654],'#d9e1e5',.6)
    pr,o,w,r=scene(s,p,[340,355],2.9)
    old.callout(s,pr(o+np.array([3,-23,0])),38,180,['A / existing SG90','Horizontal +Y output','Pitch: -45 to +45 deg'],old.BLUE)
    old.callout(s,pr(w([22,20,-4])),471,170,['B / wide positional servo','Output along local +X','Roll: -90 to +180 deg'],old.TEAL)
    old.callout(s,pr(r([57,20,17])),535,315,['Complete PCB + connectors','24 x 20 board; 10 high keep-out','Dashed green: provisional envelope'])
    old.callout(s,pr(w([20,29,-15])),526,402,['Short folded channel','Two pads + tape case straps','No added output bearing'])
    old.callout(s,pr([-31,-31,26]),38,461,['Closed folded pedestal','Two triangular braces','Tape base to bench'])
    old.callout(s,pr(r([39,20,0])),552,493,['Horn screw access opening','Folded tray tab + two gussets','Supplied horn and center screw'])
    s.dimension(pr([-45,-40,0]),pr([45,-40,0]),'90 base',[0,24])
    s.dimension(pr([45,-40,0]),pr([45,40,0]),'80 base',[26,6])
    s.poly(pr([o+np.array(vv) for vv in [(2,4,-9),(5,8,-31),(15,12,-34),(24,25,-17)]]),stroke=old.RED,width=1.4,dash=True,closed=False)
    s.poly(pr([w(vv) for vv in [(29,29,-10),(42,43,-3),(58,42,17),(62,25,13)]]),stroke=old.RED,width=1.4,dash=True,closed=False)
    s.text(44,634,'Red dashed: separate pitch and roll service loops; physical routing still to verify.',9,old.RED)
    s.text(750,127,'02  FRONT / looking along +Y',12,old.TEAL,True)
    pr,o,w,r=scene(s,p,[948,269],1.95,camera=(0,-1,0))
    s.dimension(pr([53,0,3]),pr([53,0,78]),'75 axis height',[14,0])
    s.dimension(pr(w([0,20,22])),pr(w([57,20,22])),'57 to board center',[0,-24])
    s.dimension(pr(w([0,20,10])),pr(w([36,20,10])),'36 to B horn',[0,-14])
    arc=np.array([o+old.rot('y',q)@np.array([-27,20,0]) for q in np.linspace(-45,45,37)])
    s.poly(pr(arc),stroke=old.BLUE,width=.9,dash=True,closed=False);s.arrow(pr(arc[-3]),pr(arc[-1]),old.BLUE,.9,4)
    s.text(750,397,'+a lowers the forward end. Blue arrow: positive pitch.',9,old.BLUE)
    s.text(750,430,'03  SIDE / looking along -X',12,old.TEAL,True)
    pr,o,w,r=scene(s,p,[947,551],1.75,camera=(1,0,0))
    s.dimension(pr(w([0,0,0])),pr(w([0,20,0])),'20 offset',[0,-58])
    s.dimension(pr(r([57,2,5])),pr(r([57,38,5])),'36 tray',[0,-29])
    arc=np.array([w([36,20-29*np.sin(np.radians(q)),29*np.cos(np.radians(q))]) for q in np.linspace(35,180,45)])
    s.poly(pr(arc),stroke=old.TEAL,width=.8,dash=True,closed=False);s.arrow(pr(arc[-3]),pr(arc[-1]),old.TEAL,.8,4)
    s.text(750,680,'+b follows right-hand rule about forward +X.',9,old.TEAL)
    s.line([32,698],[1158,698],'#b7c5cc',.7)
    textblock(s,32,722,'REVISED DIMENSIONS',[
        'Base 90 x 80 x 3; tray 36 x 36 x 3; pitch pivot 75 above base.',
        'Roll case starts 4 forward of A screw line; center reach grows to 57.',
        'Whole board and connectors must fit the provisional keep-out.'
    ])
    textblock(s,670,722,'CONCEPT ENVELOPE CHECK',[
        f"Relative bulk clearance bound: {v['continuous_path_conservative_lower_bound_mm']:.2f} mm.",
        f"Moving-to-base height bound: {v['continuous_height_lower_bound_mm']:.2f} mm.",
        'Wires, real horns, straps, flex and tolerances remain unvalidated.'
    ])

def poses_sheet(s,p,v):
    # Same scene and geometry as assembly, with the established original table.
    header(s,'Six faces / preferred perpendicular-axis assembly','R = Ry(a) Rx(b) Rz(45 deg). All six panels use the same geometry as sheet 3.',4)
    for i,(name,a,b) in enumerate(old.POSES):
        col,row=i%3,i//3;x,y=32+col*380,124+row*226
        s.poly([[x,y],[x+366,y],[x+366,y+212],[x,y+212]],fill='#f7f9fa',stroke='#d9e1e5',width=.6)
        s.text(x+13,y+23,name+' UP',17,old.TEAL,True)
        s.text(x+353,y+22,f'A {a:+d} / B {b:+d} deg',10,anchor='end')
        pr,o,w,r=scene(s,p,[x+178,y+116],1.05,a=a,b=b,axes=False)
        items,_,_=geometry(p,a,b);board=next(q for q in items if q.name=='IMU board')
        axis=board.rotation[:,'XYZ'.index(name[1])]*(1 if name[0]=='+' else -1)
        start=board.center+np.array([0,0,2.5]);s.arrow(pr(start),pr(start+axis*22),old.RED,1.5,5)
        s.text(x+13,y+198,f'Roll offset from motor center: {b-45:+d} deg',9)
    textblock(s,32,605,'INDEXING / SIGNS',[
        'At a=0, b=0 the tray is horizontal; the board is rotated 45 degrees on it.',
        'Index roll motor center to tray b=+45 deg; offset = b - 45 deg.',
        'Required roll offsets: -135 to +135 deg, with >=5 deg reserve each end.',
        'Measure command maps and installation signs; these are not PWM values.'
    ])
    textblock(s,670,605,'DEFINED TRANSITIONS',[
        '1. Return pitch to a=0 at the present roll angle.',
        '2. Change roll within the bounded -90 to +180 deg interval.',
        '3. Set target pitch; start with a two-second settling period.',
        '4. Collect only after motion has settled; never accumulate turns.'
    ])
    s.line([32,713],[1158,713],'#b7c5cc',.7)
    textblock(s,32,741,'NUMERICAL RESULT',[
        f"Six force vectors agree to {v['kinematic_max_vector_error']:.2e}; 903 envelope samples plus a between-sample bound.",
        'This proves the ideal pose table and screens provisional rigid envelopes; it does not prove servo accuracy or wire clearance.'
    ])

def detail_sheet(s,p,v):
    header(s,'Mounting, loads and independent acceptance','Review the concept before cutting patterns; develop CAD only after the cardboard concept is validated.',5)
    s.text(32,133,'04  TOP / neutral tray',12,old.TEAL,True)
    # Near-top orthographic projection, annotated as top with slight tilt avoided via explicit projection.
    pr,o,w,r=scene(s,p,[275,309],2.6,camera=(0,-.000001,1))
    old.callout(s,pr(r([57,20,10])),449,181,['Board at 45 deg','Tape pads under clear PCB areas','Confirm connector overhang'])
    old.callout(s,pr(w([0,3,0])),45,449,['A screw approach along +Y to -Y','Roll case begins 4 mm forward','Opening in laminated horn plate'])
    old.callout(s,pr(r([39,20,0])),430,410,['B screw approach along -X','Opening through tray tab','Tray above access line'])
    s.dimension(pr(r([39,2,5])),pr(r([75,2,5])),'36 tray',[0,24])
    textblock(s,745,133,'LOAD PATH / SMALL NUMBER OF PARTS',[
        'Pedestal -> A case -> A horn -> channel arm.',
        'Arm pads / bands -> B case -> B horn -> tab -> tray.',
        'Servo internal supports carry the short cantilevers.',
        'Two supplied horn screws retain the horns.',
        'Use glued broad faces, local gussets and tape bands.',
        'Do not glue over center screws or trap the leads.'
    ])
    textblock(s,745,294,'ILLUSTRATIVE LOAD BUDGET',[
        'Moving assembly ~27 g; payload allocation 12 g.',
        'Pitch gravity: 0.101 kgf.cm (~0.010 N.m).',
        'Roll gravity: 0.017 kgf.cm at 14 mm COM offset.',
        'B shaft bending: ~0.025 kgf.cm; rating unknown.',
        'Wire torque and acceleration require extra margin.',
        'Stall torque is not a continuous working rating.'
    ])
    s.line([32,513],[1158,513],'#b7c5cc',.7)
    textblock(s,32,541,'INDEPENDENT ORIENTATION / REPEATABILITY CHECK',[
        'Use light PCB-aligned fiducials, a square-established normal and two perpendicular camera views.',
        'Calibrate image scale / perspective and include plumb references; one view can hide tilt.',
        '60 mm pointer: about 1.05 mm tip motion per degree; target reference uncertainty <=0.3-0.5 deg.',
        'Ten full cycles per face, both approaches: maximum absolute tilt <=2 deg; pairwise spread <=1 deg.',
        'Record bias, hysteresis, warm-up drift and cable-load effects. These are acceptance targets.',
        'PCB/package/die alignment is a separate uncertainty. Do not use the uncalibrated IMU alone.'
    ])
    textblock(s,32,686,'REVIEW GATE',[
        'A remains conditional on >=280 deg usable roll and successful loaded checks. D remains an optional zero-reserve alternative.',
        'After approval: measure cardboard thickness and hardware, then develop cutting patterns and practical build verification.',
        'After cardboard validation: build123d assembly, complete motion checks, STEP/STL. No such exports have been made.'
    ])
    s.text(32,782,'Detailed assumptions, sources, serial-stage assessment and independent test method: review-b/engineering-review.md',9)

def render():
    from reportlab.pdfgen import canvas
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    for name,file in [('ReviewSans','LiberationSans-Regular.ttf'),('ReviewSans-Bold','LiberationSans-Bold.ttf')]:
        pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/liberation/'+file))
    v=json.loads((OUT/'verification.json').read_text())
    assert v['status']=='PASS' and v['model_fingerprint']==old.fingerprint(p)
    pdf=ROOT/'output/pdf/imu-fixture-actuator-concept-review-b.pdf'
    c=canvas.Canvas(str(pdf),pagesize=(1190.55,841.89));c.setTitle('IMU Fixture - Actuator and Mechanical Concept Review B')
    for i,draw in enumerate([decision_sheet,alternatives_sheet,assembly_sheet,poses_sheet,detail_sheet],1):
        s=old.Sheet(c);draw(s,p,v);s.save(OUT/f'sheet-{i}.svg');c.showPage()
    c.save();print(pdf)

if __name__=='__main__':
    if '--render' in sys.argv:render()
    else:checks()
