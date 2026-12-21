import ast
import json
from string import digits

def CleanDict():

    phonems = dict()

    with open("dictionary/cmudict.dict", "r") as data:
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
        listPhonems.update({(idx+1): [x]})

    return listPhonems

def ExportDictAsJson(dictionary):
    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump(dictionary, f, indent=2)




cleanDict = CleanDict()
phonemList = PhonemList(cleanDict)

ExportDictAsJson(phonemList)
