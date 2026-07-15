name=input("What is the name of the file? ")


name=name.strip().lower()

#gdjdjdudjdn

pos=name.rfind(".")
match name[pos:]:
    case ".gif":
        print ("image/gif")
        #hsjs,nskks
    case ".jpg":
        print ("image/jpeg")
    case ".jpeg":
        print ("image/jpeg")
    case ".png":
        print ("image/png")
    case ".pdf":
        print ("application/pdf")
    case ".txt":
        print ("text/plain")
    case ".zip":
        print ("application/zip")
    case _:
        print("application/octet-stream")
