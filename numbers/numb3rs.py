import re
import sys


def main():
     print(validate(input("IPv4 Address: ")))

def validate(ip):
     import re
     match=re.search(r"^[0-9]{1,3}.[0-9]{1,3}+.[0-9]{1,3}+.[0-9]{1,3}+$", ip)
     if match:
          a,b,c,d=ip.split(".")
          groups=[a,b,c,d]
          for i in groups:
               if len(i)<3:
                    match=re.search(r"^[0-9]?[0-9]$",i)
               elif len(i)==3:
                    match=re.search(r"^[1][0-9][0-9]|[2][0-4][0-9]|^[2][5][0-5]$",i)
               else:
                    return False
               if match:
                    continue
               else:
                    return False
          return True
     else:
          return False

if __name__ == "__main__":
    main()
