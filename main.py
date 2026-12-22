import ast
import json
import os
from string import digits
from pathlib import Path
from compact_json import Formatter

import time
start_time = time.time()

def CleanDict():

    phonemes = dict()

    with open("dictionary/cmudict.dict", "r") as data:
      for line in data:
     
        values = ((line.replace('\n','')))

        remove_digits = str.maketrans('', '', digits)
        values = values.translate(remove_digits)
        values = values.replace(')', '')
        values = values.replace('(', '')
        values = values.split(" ",1)

        if values[0] not in phonemes.keys():
            phonemes[values[0]] = []

        phonemes[values[0]].append(values[1].split())
    return(phonemes)



def PhonemeList(filtered):
    output = []

    for Word in filtered:
        for phonemes in cleanDict[Word]:
            for Letters in phonemes:
                if Letters not in output:
                    output.append(Letters)

    output = sorted(output)
    output.insert(0,"<blank>")

    return output



def ExportDictAsJson(dictionary):
    with open('Phonem.json', 'w', encoding='utf-8') as f:
        json.dump(dictionary, f, indent=2)



def GetWordPhonemes(word,dict):
    phonemes = dict.get(word.lower())

    if phonemes is None or phonemes[0] is None:
        return None
    
    return phonemes[0]



def TextToPhoneme(dict):
    p = "./LibriSpeech/dev-clean/"
    
    output = {}
    
    for root, dirs, files in os.walk(p):

        rootUrl = Path(root).as_posix().strip("./LibriSpeech/")
        for name in files:
            if name.endswith((".txt")):
                with open(os.path.join(root, name), "r") as data:

                    missingWord = False

                    for line in data:
                        if missingWord: continue

                        splitLine = line.split()
                        phonemes = []
                        rootUrl = ''
                        key = ''

                        for i, member in enumerate(splitLine):
                            if missingWord: break

                            if i == 0:
                                output[member] = {}
                                key = member
                            else:
                                word = GetWordPhonemes(member,dict)

                                print(word)
                                if word is None:
                                    missingWord = True
                                    break

                                for phonem in word:
                                    phonemes.append(phonem)

                        if missingWord:
                            del output[key]
                            break
                        
                        rootUrl = f"{rootUrl}/{key}.flac"

                        output[key]["audio"] =  rootUrl
                        output[key]["phonemes"] = phonemes
                        output[key]["text"] = line.strip(key).split(" ",1)[1]
                        print(output)

    with open('LibriSpeechData.json', 'w', encoding='utf-8') as f:
        formatter = Formatter(indent_spaces=2, max_inline_length=1000, max_inline_complexity=1)
        formatter.dump(output, output_file="LibriSpeechData.json")

    print("LIBRI SPEECH COMPLETE")

cleanDict = CleanDict()
TextToPhoneme(cleanDict)
ExportDictAsJson(PhonemeList(cleanDict))


print("--- %s seconds ---" % (time.time() - start_time))
