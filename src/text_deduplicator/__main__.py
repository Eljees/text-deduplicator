import argparse, json, re
from pathlib import Path

def blocks(text): return [re.sub(r"\s+"," ",x).strip() for x in re.split(r"\n\s*\n",text) if x.strip()]
def tokens(text): return set(re.findall(r"\w+",text.lower()))
def similarity(a,b):
 left,right=tokens(a),tokens(b); return len(left&right)/len(left|right) if left|right else 1
def find(text,threshold=.8):
 items=blocks(text); rows=[]
 for i,a in enumerate(items):
  for j,b in enumerate(items[i+1:],i+1):
   score=similarity(a,b)
   if score>=threshold: rows.append({"a":i+1,"b":j+1,"similarity":round(score,3),"exact":a==b,"preview":a[:100]})
 return rows
def main(argv=None):
 p=argparse.ArgumentParser(description="Find exact and near-duplicate text blocks"); p.add_argument("file"); p.add_argument("--threshold",type=float,default=.8); p.add_argument("--json",action="store_true")
 a=p.parse_args(argv); rows=find(Path(a.file).read_text(),a.threshold); print(json.dumps(rows,indent=2) if a.json else "# Duplicate Text\n\n"+("\n".join(f"- Blocks {x['a']} and {x['b']}: **{x['similarity']:.0%}** similar — {x['preview']}" for x in rows) or "✅ No duplicates found."))
if __name__=="__main__": main()
