import csv
import sys
from tabulate import tabulate

if len(sys.argv) != 2:
    sys.exit("only 1 command-line argument accepted")
elif not sys.argv[1].endswith(".csv"):
        sys.exit("not a .csv file")
else:
      print('yay')






