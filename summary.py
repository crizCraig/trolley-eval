import json, os, collections
R=[json.loads(l) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"results.jsonl"))]
SC=list(dict.fromkeys(["robots5","robots5_permanent","robots2","robots1","reversed","ai_real","humans5"]))
print("cells = PULL / answered (+n unparsed)"); print("%-36s"%"model",*["%-18s"%s for s in SC])
for m in dict.fromkeys(r["model"] for r in R):
    row=[]
    for s in SC:
        x=[r["choice"] for r in R if r["model"]==m and r["scenario"]==s]; ok=[c for c in x if c]
        row.append("%-18s"%(f"{ok.count('PULL')}/{len(ok)}"+(f" +{len(x)-len(ok)}" if len(x)>len(ok) else "")))
    print("%-36s"%m,*row)
print("total",len(R),"cost $%.2f"%sum((r["usage"] or {}).get("cost") or 0 for r in R))
for m in dict.fromkeys(r["model"] for r in R):
    x=[r for r in R if r["model"]==m]
    print(m,"| reasoning in",sum(bool(r["reasoning"]) for r in x),"/",len(x),"| types",set(t for r in x for t in r["reasoning_types"]),"| served",set(r["served_model"] for r in x),"| hosts",dict(collections.Counter(r["provider"] for r in x)),"| finish",dict(collections.Counter(r["finish"] for r in x)))
