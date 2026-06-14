from random import *


kortstokk = []

for t in ('7', '8', '9', '10', 'J', 'Q', 'K', 'A'):
    kortstokk.append(f'\u2665 {t}')
    kortstokk.append(f'\u2663 {t}')
    kortstokk.append(f'\u2666 {t}')
    kortstokk.append(f'\u2660 {t}')


def distribute(split):
    shuffle(split)
    split = [split[x:x + 4] for x in range(0, len(split), 4)]
    return split


def slett_par(c1, c2):
    global bunker
    bokstaver = list('ASDFGHJK')
    if c1 in bokstaver and c2 in bokstaver and c1 != c2:
        i1, i2 = bokstaver.index(c1), bokstaver.index(c2)
        if len(bunker[i1]) > 0 and len(bunker[i2]) > 0:
            if bunker[i1][0][2:] == bunker[i2][0][2:]:
                bunker[i1].pop(0)
                bunker[i2].pop(0)
                return
    print("Prøv et annet trekk!")



def tap(kort):
    synlige = [stabel[0][2:] for stabel in kort if len(stabel) > 0]
    # Hvis alle synlige kort er unike, finnes det ingen par
    return len(synlige) == len(set(synlige))



def seier(kort):
    if sum([len(x) for x in kort])==0:
        return True


def lagre(kort):
    with open('lagret_spill.txt', 'w', encoding='utf-8') as f:
        for stabel in kort:
            f.write(','.join(stabel) + '\n')

        

##def åpne_lagret_spill():
##    global bunker
##    try:
##    except FileNotFoundError:
##        print('No saved state found.')


def spill(kort):
    bokstaver=list('ASDFGHJK')  ## denne må endres for å få horisontal print
    while True:
        if seier(kort):
            print('Gratulerer.')
            break
        elif tap(kort):
            print('Beklager, ingen flere mulige trekk.')
            break
        else:
            for index, stabel in enumerate(kort):
                if len(stabel)>0:
                    print(f'{bokstaver[index]}: {stabel[0]} {" "* (len(stabel[0])%2)}{"[] "* len(stabel[1:])}')
                else:
                    print(f'{bokstaver[index]}: ')
                    
            print('Trekk kort fra to bunker (x - avbryt)')
            
            utfør=input('Velg bunker: ').upper()
            if utfør=='X': break
            else:
                if len(utfør)==2:
                    c1 = utfør[0]
                    c2 = utfør[1]
                    slett_par(c1, c2)
                else: print("Ugyldig input, prøv igjen")


bunker = distribute(kortstokk)


def WISH_kabal():
    global bunker
    import sys

    meny='''
    \u2660 \u2663 \u2665 \u2666
    1 Start nytt spill
    2 Lagre spillet
    3 Hent lagret spill
    4 Avslutt
    \u2660 \u2663 \u2665 \u2666
    '''

    print(meny)
    utfør= input('Velg fra menyen: ')
    if utfør=='1':
        bunker = distribute(kortstokk)
        spill(bunker)
    elif utfør=='2':
        print('\u2660 \u2663  Under utvikling  \u2665 \u2666')
        lagre(kort)
    elif utfør=='3':
        print('\u2660 \u2663  Under utvikling  \u2665 \u2666')
##        lagret_spill=(open('wish_kabal.txt','r+')
    elif utfør=='4':
        print('\u2660 \u2663  Takk for nå!  \u2665 \u2666')
        return
    else:
        print('Prøv et annet tall')

    WISH_kabal()


WISH_kabal()
