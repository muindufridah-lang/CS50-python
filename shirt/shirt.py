import sys
from PIL import Image
from PIL import ImageOps


if len(sys.argv)>3:
    sys.exit("Too many command-line arguments")
elif len(sys.argv)<3:
    sys.exit("Too few command-line arguments")
else:
    before=sys.argv[1]
    after=sys.argv[2]
    if before[-4:]!=".jpg" and before[-5:]!=".jpeg" and before[-4:]!=".png":
        sys.exit("Invalid input")
    else:
        if before[-4:]==".jpg" or before[-4:]==".png":
             if before[-4:]!=after[-4:]:
                 sys.exit("Input and output have different extensions")
        elif before[-5:]==".jpeg":
             if before[-5:]!=after[-5:]:
                  sys.exit("Input and output have different extensions")

with Image.open(before) as image:
        image=ImageOps.fit(image,(600,600))
        with Image.open("shirt.png") as shirt:
            image.paste(shirt,shirt)
            image.save(after)


