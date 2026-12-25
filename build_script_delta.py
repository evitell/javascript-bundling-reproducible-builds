
import json
import subprocess

with open("tmp-all.json") as f:
    paths=list(json.load(f).keys())


for p in paths:
    old = p.replace("data/g","data.back/g")
    with open(old) as f:
        d1 = json.load(f)["diff"]
    with open(p) as f:
        try:
            d2=json.load(f)["diff"]
        except TypeError:
            continue
    with open("/tmp/d1.json","w") as f:
        json.dump(d1,f)
    with open("/tmp/d2.json","w") as f:
            json.dump(d2,f)
            
    # print(d1,d2)
    # subprocess.run(["diff",old,p],check=True)
    print(f"p={p}")
    out = subprocess.run(["diffoscope","/tmp/d1.json","/tmp/d2.json"],capture_output=True)
    print(out.stdout.decode())
    # subprocess.run(["diff","--brief","/tmp/d1.json","/tmp/d2.json"])


# print(paths)
