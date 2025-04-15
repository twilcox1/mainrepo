from PIL import Image
from PIL import ImageOps
import sys
import os

def main():
    check_valid()


def check_valid():
    filename, ext = os.path.splitext(sys.argv[1])
    filename2, ext2 = os.path.splitext(sys.argv[2])
    match ext.lower():
        case '.jpg' | '.png' | '.jpeg':
            match ext2.lower():
                case '.jpeg' | '.png' | '.jpeg':
                    return
                case _:
                    sys.exit("incorrect file type for new file")
        case _:
            sys.exit('incorrect file type for the input')

    match ext2:
        case '.jpg':
            return
        case '.jpeg':
            return
        case '.png':
            return
        case _:
            sys.exit("incorrect file type for the new file")

    print(filename)
    print(ext)


##def resize():



shirt = Image.open("shirt.png")
size = shirt.size
input = Image.open("before1.jpg")
output = ImageOps.fit(input, size)

output.paste(shirt,shirt)

output.save("new.jpg")

main()






