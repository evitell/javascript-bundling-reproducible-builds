import sys
from analyser.analyse_utils import show_diff_from_fp

s = show_diff_from_fp(sys.argv[1])
print(s)
