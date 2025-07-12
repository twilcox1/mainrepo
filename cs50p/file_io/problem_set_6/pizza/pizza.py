import csv
import sys
from tabulate import tabulate

if len(sys.argv) != 2:
    sys.exit("only 1 command-line argument accepted")
elif not sys.argv[1].endswith(".csv"):
    sys.exit("not a .csv file")

def main():
      exist = sys.argv[1]
      check_exist(exist)
      tab(exist)



def check_exist(a):
      try:
            with open(a, "r") as f:
                  return
      except FileNotFoundError:
            sys.exit("file not found")

def tab(b):
      with open(b, "r", newline='') as f:
            readerr = csv.reader(f)
            print(tabulate(readerr, tablefmt='grid'))


if __name__ == "__main__":
      main()










