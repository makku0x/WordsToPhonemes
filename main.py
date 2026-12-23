import json
import os
from string import digits
from pathlib import Path
from compact_json import Formatter
from g2p_en import G2p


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




def LibriMapping(dict):
    p = "./LibriSpeech/dev-clean/"
    
    output = {}


    missingWords= [] #List of missing words including their count
    utterance = 0 #Sentences Read
    saved = 0   #Sentences saved with every word translated
    skipped = 0 #Sentences skipped as a result of missing words 
    
    for root, dirs, files in os.walk(p):

        rootUrl = Path(root).as_posix().strip("./LibriSpeech/")
        for name in files:
            if name.endswith((".txt")):
                with open(os.path.join(root, name), "r") as data:

                    for line in data:
                        missingWord = False
                        utterance += 1
                        splitLine = line.split()
                        phonemes = []
                        key = ''

                        for i, member in enumerate(splitLine):
                            if i == 0:
                                output[member] = {}
                                key = member
                            else:
                                word = GetWordPhonemes(member,dict)

                                if word is None:
                                    missingWord = True
                                    if any(member in sl for sl in missingWords):
                                        for lists in missingWords:
                                            if(lists[0] == member):
                                                lists[1] += 1
                                    else:
                                        missingWords.append([member,1])
                                else:
                                    for phonem in word:
                                        phonemes.append(phonem)

                        if missingWord:
                            del output[key]
                            skipped += 1
                        else:
                            audioUrl = f"{rootUrl}/{key}.flac"
                            output[key]["audio"] =  audioUrl
                            output[key]["phonemes"] = phonemes
                            output[key]["text"] = line.strip(key).split(" ",1)[1]
                            saved += 1

    stats = {"utterance": utterance, "saved": saved, "skipped": skipped, "top_missing": missingWords}

    with open('Stats.json', 'w', encoding='utf-8') as f:
        formatter = Formatter(indent_spaces=2, max_inline_length=1000, max_inline_complexity=1)
        formatter.dump(stats, output_file="Stats.json")

    with open('LibriSpeechData.json', 'w', encoding='utf-8') as f:
        formatter = Formatter(indent_spaces=2, max_inline_length=1000, max_inline_complexity=1)
        formatter.dump(output, output_file="LibriSpeechData.json")




def GetMissingWordG2P(word, refrence):
    validPhonemes = refrence
    g2p = G2p()
    out = g2p(word)
    out.append("Ä")

    remove_digits = str.maketrans('', '', digits)

    for phonemes in out:
        phoneme = out[out.index(phonemes)] = phonemes.translate(remove_digits)

        if phoneme not in validPhonemes:
            out.remove(phoneme)

    if not out:
        return None

    return(out)


def getCasheG2P():
        with open("CachedG2P.json", "r") as file:
            cachedWords = json.load(file)

        return cachedWords


def GetMissingWord(word,g2pCache, phonemList):
    if word in g2pCache:
        return g2pCache[word]
    else:
        missingPhonemes = GetMissingWordG2P(word,phonemList)
        g2pCache[word] = missingPhonemes
        return missingPhonemes

def WriteMissingCashe(cashe):
        with open('CachedG2P.json', 'w', encoding='utf-8') as f:
            formatter = Formatter(indent_spaces=2, max_inline_length=1000, max_inline_complexity=1)
            formatter.dump(cashe, output_file="CachedG2P.json")



cleanDict = CleanDict()
phonemList = PhonemeList(cleanDict)
cache = getCasheG2P()

LibriMapping(cleanDict)
ExportDictAsJson(phonemList)
GetMissingWord("GWYNPLAINE",cache,phonemList)
GetMissingWord("VERLOC",cache,phonemList)
GetMissingWord("CANNIBALISTIC",cache,phonemList)
GetMissingWord("VERLOC",cache,phonemList)
GetMissingWord("WOW",cache,phonemList)
GetMissingWord("Test",cache,phonemList)

WriteMissingCashe(cache)

'''
TODO
    Safely Open and Close files (getCasheG2P)
    Optemize Code
'''


print("--- %s seconds ---" % (time.time() - start_time))
