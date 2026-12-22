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



def GetWordPhonems(word):
    phonems = CleanDict().get(word.lower())

    if phonems is None or phonems[0] is None:
        return "Null"
    
    return phonems[0]



def TextToPhonem():
    p = "./LibriSpeech/dev-clean/"
    
    output = {}
    
    for root, dirs, files in os.walk(p):
        for name in files:
            if name.endswith((".txt")):
                with open(os.path.join(root, name), "r") as data:
                    for line in data:

                        splitLine = line.split()
                        key = ''
                        for i, member in enumerate(splitLine):
                            if i == 0:
                                output[member] = []
                                key = member
                            else:
                                output[key].append(GetWordPhonems(member))
                                print(output)



TextToPhonem()

#TextToPhonem()
#print(CleanDict())
#cleanDict = CleanDict()
#phonemList = PhonemList(cleanDict)

#print(phonemList)
#ExportDictAsJson(PhonemList)
