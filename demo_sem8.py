# Source: https://studium.umontreal.ca/pluginfile.php/10722071/mod_resource/content/4/sem8-solutions.html#!

from structure import struct

def position(t, val):  # voir notes de cours
    for i in range(len(t)):
        if t[i] == val:
            return i  # on a trouvé!

    return -1  # code indiquant échec

def decouper_en_mots(texte):  # voir notes de cours
    resultat = []
    debut = 0

    while debut < len(texte):
        if texte[debut].isalpha():
            i = debut+1
            while i < len(texte) and texte[i].isalpha():
                i += 1
            resultat.append(texte[debut:i])
            debut = i+1
        else:
            debut += 1

    return resultat

def frequence_mots(texte):
    vus = []       # mots vus à date
    resultat = []  # chaque mot vu avec sa fréquence
    
    for mot in decouper_en_mots(texte):
        pos = position(vus, mot)
        if pos >= 0:
            resultat[pos].freq += 1
        else:
            vus.append(mot)
            resultat.append(struct(mot=mot, freq=1))
    return resultat

def imprimer_freq(freq_mots):
    for f in freq_mots:
        print(f.mot, f.freq)

def analyser(texte):
    imprimer_freq(frequence_mots(texte))
