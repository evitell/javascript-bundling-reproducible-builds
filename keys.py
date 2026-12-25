#!/usr/bin/env python

import json
import sys
import argparse
def print_keys(data, start="",maxdepth=3):
    keys=data.keys()

    for k in keys:
        print("\item " + start +  k)

        if (type(data[k]) is dict) and ((len(start) <maxdepth ) or (maxdepth==-1)) :
            print_keys(data[k], start+" ",maxdepth)

parser = argparse.ArgumentParser()
parser.add_argument("fp")
parser.add_argument("-d",type=int,default=3)
args=parser.parse_args()
fp = args.fp
depth = args.d
# fp=sys.argv[1]reproducible/npm_success*100
with open(fp) as f:
    data = json.load(f)

print_keys(data, "",depth )
