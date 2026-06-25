#----------------------stıck man game----------------------#
import random
import time
words=["apple", "car", "configure", "window", "mountain", "river", "pencil", "keyboard", "guitar", "ocean", "journey", "planet", "bridge", "diamond", "umbrella"]
secre_words=random.choice(words)
guess=["_"] * len(secre_words)
deneme=6
sayi=len(secre_words)
liste=[]
STAGES = [
    r"""  +---+

  |   |
      |
      |
      |
      |
=========""",
    r"""  +---+

  |   |
  O   |
      |
      |
      |
=========""",
    r"""  +---+

  |   |
  O   |

  |   |
      |
      |
=========""",
    r"""  +---+

  |   |
  O   |
 /|   |
      |
      |
=========""",
    r"""  +---+

  |   |
  O   |
 /|\  |
      |
      |
=========""",
    r"""  +---+

  |   |
  O   |
 /|\  |
 /    |
      |
=========""",
    r"""  +---+

  |   |
  O   |
 /|\  |
 / \  |
      |
========="""
]
print("Gizli Kelime: ", " ".join(guess))
while deneme>=0 and "_" in guess:
    denemeler=6-deneme
    input_=input("your guess(one letter): ").lower()
    dogru=False
    print("#---------------------- STICKMAN GAME ----------------------#\n")
    print(STAGES[6 - deneme]) # Hata sayısına göre çöp adamı çizer
    print("\nGizli Kelime: ", " ".join(guess))
    print(f"Kalan Hak: {deneme}\n")
    for i in range(len(secre_words)):
        if secre_words[i] == input_:
            guess[i]=input_
            dogru=True
    
    if input_ in liste:
        print(f"HATA: '{input_}' harfini zaten yazdiniz! Başka bir harf deneyin.".center(90,"-"))
        continue 
    
    if dogru:    
        print("✅"," ".join(guess))
    else:
        print("❌"," ".join(guess))
        deneme-=1
        print(STAGES[6 - deneme]) 
        if deneme == 3:
            enter=input("If you need help, write to (help) or (no): ").title
            if enter == help:
                sayi2=random.choice(sayi)
                print(guess[sayi2])
                time.sleep(2)
            else:
                print("...")
                time.sleep(4)
    liste.append(input_)
    print("\nGizli Kelime: ", " ".join(guess))
    print(f"Kalan Hak: {deneme}   |-----------|   girmiş oldugun harf: {input_}")
    liste.append(input_)
if "_" not in guess:
    print(f"\ntebrikler kazandiniz.{secre_words}")
else:
    print(STAGES[6]) 
    print(f"\nMaalesef kaybettiniz! Gizli kelime şuydu: {secre_words} ")

print("sizin girmiş oldugunun harfler :" ,liste)