import ast

phonems = [];


def lookup():

    with open("cmudict.dict", "r") as data:
      for line in data:
         #phonems.append(line.replace('\n',''))      
           x =((line.replace('\n','')))
           x= x.split(" ",1)
           print(x)
lookup()


"""
for i  in phonems:
   print(repr((i)) + "\n")
"""