import ast
from string import digits



def CleanDict():

    phonems = dict()

    with open("cmudict.dict", "r") as data:
      for line in data:
     
        values = ((line.replace('\n','')))

        remove_digits = str.maketrans('', '', digits)
        values = values.translate(remove_digits)
        values = values.replace(')', '')
        values = values.replace('(', '')
        values = values.split(" ",1)

        if values[0] not in phonems.keys():
            phonems[values[0]] = []

        phonems[values[0]].append(values[1].split())
    return(phonems)

"""
TODO

    Phonem Dictionary Functon need to
    return clean numerated Phonems 
    Starting with 1

    [EXAMPLE]
        '1':'AA'
        '2':'AE'
        '3':'AH'
        '4':'AO'
        '5':'AW'
        '6':'AY'
        '7':'B'
        '8':'CH'
        .
        .
        .
    
    Export function for phonems must
    export this dic in json format
"""


def PhonemList(filtered):

    listPhonems = dict()
    output = []

    for Word in filtered:
        for phonems in cleanDict[Word]:
            for Letters in phonems:
                if Letters not in output:
                    output.append(Letters)

    output = sorted(output)

    for idx, x in enumerate(output):
        #print(repr(str(idx+1)))
        #print(repr(x))
        listPhonems.update({(idx+1): [x]})
    print(listPhonems)

    return sorted(output)

cleanDict = CleanDict()
PhonemList(cleanDict)

"""
print(phonemList)
print(len(phonemList))
print(len(cleanDict))
"""
