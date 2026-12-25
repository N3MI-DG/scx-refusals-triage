"""occ.py: a fillet or chamfer in OpenCascade on a STEP body. occ.py JOB.json -> prints JSON"""
import sys, json, math
from OCP.STEPControl import STEPControl_Reader
from OCP.TopExp import TopExp, TopExp_Explorer
from OCP.TopAbs import *
from OCP.TopoDS import TopoDS
from OCP.TopTools import TopTools_IndexedMapOfShape, TopTools_IndexedDataMapOfShapeListOfShape
from OCP.BRepFilletAPI import BRepFilletAPI_MakeFillet, BRepFilletAPI_MakeChamfer
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeVertex
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from OCP.gp import gp_Pnt
def vol(s):
    g=GProp_GProps(); BRepGProp.VolumeProperties_s(s,g,1e-7); return g.Mass()
def count(s,k):
    m=TopTools_IndexedMapOfShape(); TopExp.MapShapes_s(s,k,m); return m.Extent()
J=json.load(open(sys.argv[1])); r=STEPControl_Reader(); r.ReadFile(J["step"]); r.TransferRoots(); s=r.OneShape()
sol=[]; e=TopExp_Explorer(s,TopAbs_SOLID)
while e.More(): sol.append(e.Current()); e.Next()
M=TopTools_IndexedMapOfShape(); TopExp.MapShapes_s(s,TopAbs_EDGE,M); F=TopTools_IndexedDataMapOfShapeListOfShape(); TopExp.MapShapesAndAncestors_s(s,TopAbs_EDGE,TopAbs_FACE,F)
out=dict(base_volume=vol(s),base_valid=BRepCheck_Analyzer(s).IsValid(),solids=len(sol)); picks=[]
for p in J["edges"]:
    v=BRepBuilderAPI_MakeVertex(gp_Pnt(*p)).Vertex(); best=min(((BRepExtrema_DistShapeShape(v,M.FindKey(i)).Value(),i) for i in range(1,M.Extent()+1)))
    picks.append(best)
out["pick_distance"]=max(d for d,i in picks); out["runs"]=[]
print(json.dumps(out),flush=True)
for z in J["sizes"]:
    q=dict(size=z)
    try:
        b=BRepFilletAPI_MakeFillet(s) if J["kind"]=="fillet" else BRepFilletAPI_MakeChamfer(s)
        for i in sorted({i for d,i in picks}):
            b.Add(z,TopoDS.Edge_s(M.FindKey(i)))
        b.Build()
        if b.IsDone():
            t=b.Shape(); q.update(done=True,valid=BRepCheck_Analyzer(t).IsValid(),volume=vol(t),faces=count(t,TopAbs_FACE),solids=count(t,TopAbs_SOLID))
        else: q.update(done=False)
    except Exception as x: q.update(done=False,error=str(x)[:120])
    print(json.dumps(q),flush=True)
