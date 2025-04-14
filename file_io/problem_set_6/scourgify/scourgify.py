import sys
import csv

def main():
    exist = sys.argv[1]
    newfile = sys.argv[2]
    check_exist(exist)
    create_new(exist, newfile)


def check_exist(a):
    if len(sys.argv) != 3:
        sys.exit("only 2 command-line argument accepted")
    elif not sys.argv[1].endswith(".csv"):
        sys.exit("not a .csv file")
    elif not sys.argv[2].endswith(".csv"):
        sys.exit("new file name must be in .csv format")
    try:
        with open(a, "r") as f:
            return
    except FileNotFoundError:
        sys.exit("File does not exist")

def create_new(b, c):
    with open(b, "r") as oldfile, open(c, "w") as newfile:
        fieldname = ['first', 'last', 'house']
        reader = csv.DictReader(oldfile)
        writer = csv.DictWriter(newfile, fieldnames=fieldname)
        writer.writeheader()
        for row in reader:
            last, first = row['name'].split(',')
            house = row['house']
            writer.writerow(first)
            writer.writerow(last)
            writer.writerow(house)



if __name__ == "__main__":
    main()



