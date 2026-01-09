import random

alphabet = list(
    "abcdefghijklmnopqrstuvwxyz"
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    "0123456789"
    " !@#$%^&*()-_=+[];:'\",.<>?/\\"
)

def caesar(texte, decalage):
    resultat = []
    n = len(alphabet)

    for c in texte:
        if c in alphabet:
            i = alphabet.index(c)
            resultat.append(alphabet[(i + decalage) % n])
        else:
            resultat.append(c)

    return "".join(resultat)


reponse = input("Dans quel sens voulez-vous utiliser Enigma ? Tapez 1 pour encoder et 2 pour décoder : ")

if reponse == "1":
    txt = input("Veuillez entrer le texte que vous voulez encoder : ")
    resultat = caesar(txt, 1)
    print(f"Voici la version encodée : {resultat}")

elif reponse == "2":
    txt = input("Veuillez entrer le texte à décoder : ")
    resultat = caesar(txt, -14)
    print(f"Voici la version décodée : {resultat}")

else:
    print("Réponse non reconnue, veuillez relancer le programme et entrer une réponse valide.")