from lib import utils

data = utils.read_json("data/gh_diffoscope/7_ms.json")

b1 = data["build1"]
b2 = data["build2"]
# print(b1.keys())
# print(b1["install_log_out"])
# print(b2["install_log_out"])


l = []
for p in b1["stage_hashes"]["post_hashes"]:
    if p.startswith(".husky"):
        l.append(p)

l.sort()

for elem in l:
    print(elem)