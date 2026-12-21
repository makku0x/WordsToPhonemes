import ast
import json
import os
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
    output = []

    for Word in filtered:
        for phonems in cleanDict[Word]:
            for Letters in phonems:
                if Letters not in output:
                    output.append(Letters)

    output = sorted(output)
    output.insert(0,"<blank>")

    return output


def ExportDictAsJson(dictionary):
    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump(dictionary, f, indent=2)


words = CleanDict()


def GetWordPhonems(word):
    print(CleanDict().get(word.lower())[0])


GetWordPhonems("absolve")


def TextToPhonem():
    p = "./LibriSpeech/dev-clean/"
    
    output = []
    
    for root, dirs, files in os.walk(p):
        for name in files:
            if name.endswith((".txt")):
                with open(os.path.join(root, name), "r") as data:
                    for line in data:

                        splitLine = line.split()

                        for i, member in enumerate(splitLine):
                            if i == 0:
                                print(member)



TextToPhonem()

#TextToPhonem()
#print(CleanDict())
#cleanDict = CleanDict()
#phonemList = PhonemList(cleanDict)

#print(phonemList)
#ExportDictAsJson(phonemList)
