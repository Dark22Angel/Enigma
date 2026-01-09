alphabet = [c for pair in zip("abcdefghijklmnopqrstuvwxyz", "ABCDEFGHIJKLMNOPQRSTUVWXYZ","0123456789"," !@#$%^&*()-_=+[];:'\",.<>?/") for c in pair]


def caesar(texte):
    resultat = []
    n = len(alphabet)

    for c in texte:
        if c in alphabet:
            i = alphabet.index(c)
            resultat.append(alphabet[(i + 1) % n])
        else:
            resultat.append(c)

    return "".join(resultat)    