import ast

"""
with open("cmudict.dict", "r") as data:
    dictionary = ast.literal_eval(data.read())
"""

def lookup():

    with open("cmudict.dict", "r") as data:
        ast.literal_eval(data.read())

lookup()

