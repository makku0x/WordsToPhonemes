import ast
from string import digits



def lookup(word):

    phonems = []

    with open("cmudict.dict", "r") as data:
      for line in data:
     
        x = ((line.replace('\n','')))

        remove_digits = str.maketrans('', '', digits)
        x = x.translate(remove_digits)
        x = x.replace(')', '')
        x = x.replace('(', '')
        x = x.split(" ",1)

        phonems.append(x)

    phonems = ([x for x in phonems if  word in x])
    return(phonems)



print(lookup("aspirants"))


