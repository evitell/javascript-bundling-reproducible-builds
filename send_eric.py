
from lib import utils 

def a():
    ps =['data/gh_diffoscope/7_ms.json',
    'data/gh_diffoscope/25_uuid.json',
    'data/gh_diffoscope/75_undici-types.json',
    'data/gh_diffoscope/101_schema-utils.json',
    'data/gh_diffoscope/132_ci-info.json',
    'data/gh_diffoscope/137_cosmiconfig.json',
    'data/gh_diffoscope/403_@sinonjs__slash__fake-timers.json',
    'data/gh_diffoscope/465_@sinonjs__slash__commons.json',
    'data/gh_diffoscope/495_dedent.json',
    'data/gh_diffoscope/650_terser-webpack-plugin.json',
    'data/gh_diffoscope/752_collect-v8-coverage.json',
    'data/gh_diffoscope/802_undici.json']



    for p in ps:
        data = utils.read_json(p)
        # n = (data["build1"]["package_json"]["name"])
        pkgj = data["build1"]["package_json"]
        r = (pkgj["repository"])
        n = (pkgj["name"])
        try: 
            keys = r.keys()
        except:
            # print(pkgj.keys())
            pass
            print(r)
        # print(f"")
        print(n)



gh_repos=utils.read_json("data/gh_repos.json")

ps = ['data/github_projects/1_javascript-algorithms.json',
 'data/github_projects/198_lowdb.json',
 'data/github_projects/253_Fuse.json',
 'data/github_projects/268_decap-cms.json',
 'data/github_projects/274_vant-weapp.json']

for p in ps:
    fp = p.split("/")[-1]

    index = fp.split("_")[0]
    index = int(index)
    # print(index, fp)
    repo = gh_repos[index]
    print(repo["html_url"])
    # print()


print(gh_repos[201]["html_url"])