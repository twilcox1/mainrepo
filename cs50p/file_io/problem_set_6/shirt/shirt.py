from PIL import Image
from PIL import ImageOps
import sys
import os

def main():
    check_valid()
    create_new()

og = sys.argv[1].lower()
ng = sys.argv[2].lower()
print(og)

def check_valid():
    filename, ext = os.path.splitext(og)
    filename2, ext2 = os.path.splitext(ng)
    match ext:
        case '.jpg' | '.png' | '.jpeg':
            match ext2:
                case '.jpeg' | '.png' | '.jpg':
                    try:
                        Image.open(og)
                    except Exception:
                        sys.exit("input file does not exist")
                    return
                case _:
                    sys.exit("incorrect file type for new file")
        case _:
            sys.exit('incorrect file type for the input')



def create_new():
    shirt = Image.open("shirt.png")
    size = shirt.size
    input = Image.open(og)
    output = ImageOps.fit(input, size)
    output.paste(shirt,shirt)
    output.save(ng)

main()






