import random,os,time

letter = [] #Excluded letters
word_v = ["AUDIO","ADIEU","AULOI","AUREI","LOUIE","MIAOU","OUIJA","OURIE","URAEI"]
# word_c = [""]
start_word = random.choice(word_v)

print("First input: ", start_word)
letter = [char for char in input("Excluded: ").upper().split()]

