import wonderwords
from wonderwords import RandomWord
r=RandomWord()

word=r.word(word_max_length=7)
parts = ['head', 'l_arm', 'body', 'r_arm', 'l_leg', 'r_leg']

def hangman():
    while len(parts) > 0:
        print(parts)
        guess = input('Enter a guess: \n')
        if guess==word:
            print('CORRECT! YOU GOT IT RIGHT🎉')
            break
        else:
            for letter in guess:
                if letter in word:
                    print(letter, "IS IN THE WORD")
                else:
                    parts.pop(-1)
                    print('INCORRECT👎')
    print(f'THE WORD WAS {word}')


if __name__ == "__main__":
    hangman()

