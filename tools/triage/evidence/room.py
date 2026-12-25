"""room.py I/N: on each refused body, the picked edges' lengths and the room beside them on the faces they join."""
import sys,json,glob,os,hashlib
from OCP.STEPControl import STEPControl_Reader
from OCP.TopExp import TopExp
from OCP.TopAbs import *
from OCP.TopoDS import TopoDS
from OCP.TopTools import *
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeVertex
from OCP.BRepAdaptor import BRepAdaptor_Curve, BRepAdaptor_Surface
from OCP.GCPnts import GCPnts_AbscissaPoint
from OCP.BRep import BRep_Tool
from OCP.gp import gp_Pnt
I,N=map(int,sys.argv[1].split('/')); out={}; ST={0:'plane',1:'cylinder',2:'cone',3:'sphere',4:'torus',5:'bezier',6:'bspline'}
def dist(a,b):
    x=BRepExtrema_DistShapeShape(a,b); return x.Value(),x.PointOnShape1(1)
o={}
for f in glob.glob('o/?.json'): o.update(json.load(open(f)))
for f in sorted(o)[I::N]:
    h='step/'+hashlib.md5(f.encode()).hexdigest()[:12]
    if not os.path.exists(h+'.json'): continue
    J=json.load(open(h+'.json')); r=STEPControl_Reader(); r.ReadFile(J['step']); r.TransferRoots(); s=r.OneShape()
    M=TopTools_IndexedMapOfShape(); TopExp.MapShapes_s(s,TopAbs_EDGE,M); F=TopTools_IndexedDataMapOfShapeListOfShape(); TopExp.MapShapesAndAncestors_s(s,TopAbs_EDGE,TopAbs_FACE,F)
    L=lambda e:GCPnts_AbscissaPoint.Length_s(BRepAdaptor_Curve(TopoDS.Edge_s(e)))
    P=[]
    for p in J['edges']:
        v=BRepBuilderAPI_MakeVertex(gp_Pnt(*p)).Vertex(); P.append(min((dist(v,M.FindKey(i))[0],i) for i in range(1,M.Extent()+1))[1])
    P=sorted(set(P)); E=[]
    if M.Extent()>250: out[f]=dict(note='large'); continue
    vs=lambda e:(TopExp.FirstVertex_s(TopoDS.Edge_s(e)),TopExp.LastVertex_s(TopoDS.Edge_s(e)))
    PV=[v for i in P for v in vs(M.FindKey(i))]
    adj=[]
    for i in range(1,M.Extent()+1):
        if i in P: continue
        e=M.FindKey(i)
        if BRep_Tool.Degenerated_s(TopoDS.Edge_s(e)): continue
        if any(v.IsSame(w) for v in vs(e) for w in PV): adj.append((round(L(e),6),i))
    room=[]
    for i in P:
        e=M.FindKey(i); fs=[x for x in F.FindFromKey(e)]; ty=[ST.get(int(BRepAdaptor_Surface(TopoDS.Face_s(x)).GetType()),'?') if True else 0 for x in fs]; E.append((round(L(e),6),ty))
        for x in fs:
            m=TopTools_IndexedMapOfShape(); TopExp.MapShapes_s(x,TopAbs_EDGE,m)
            for j in range(1,m.Extent()+1):
                g=m.FindKey(j)
                if M.FindIndex(g) in P or any(v.IsSame(w) for v in vs(g) for w in vs(e)) or BRep_Tool.Degenerated_s(TopoDS.Edge_s(g)): continue
                d,q=dist(e,g); room.append((round(d,6),[round(q.X(),3),round(q.Y(),3),round(q.Z(),3)],str(BRepAdaptor_Surface(TopoDS.Face_s(x)).GetType()).split('_')[-1]))
    out[f]=dict(picks=[a for a in sorted(E)],adjacent=sorted(adj)[:3],room=sorted(room)[:3])
    json.dump(out,open(f'room_{I}.json','w'))
print(len(out))
