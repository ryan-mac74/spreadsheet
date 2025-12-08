# Source: https://studium.umontreal.ca/pluginfile.php/10719779/mod_resource/content/1/10-fichiers.pdf

from read_write_file import *
from structure import struct

def decouperEnLignes(contenu):
    lignes = contenu.split('\n')
    if lignes[-1] == '':
        lignes.pop()
    return lignes

def lireCSV(path):
    lignes = decouperEnLignes(read_file(path))
    resultat = []
    for ligne in lignes:
        resultat.append(ligne.split(','))
    return resultat

def ecrireCSV(path, matrice):
    contenu = ''
    for rangee in matrice:
        contenu += ','.join(rangee) + '\n'
    write_file(path, contenu)

def listmap(fn, tab):
    resultat = []
    for elem in tab:
        resultat.append(fn(elem))
    return resultat

def valNum(tab):
    return listmap(int, tab)

def somme(tab):
    s = 0
    for elem in tab:
        s += elem
    return s

def cols2Rec(cols):
    return struct(id=struct(nom=cols[0], prenom=cols[1]),
                  notes=valNum(cols[2:]))
   
def mat2RecArray(mat):
    return listmap(cols2Rec, mat)

def texteNum(tab):
    return listmap(str, tab)

def rec2Cols(rec):
    return [rec.id.nom, rec.id.prenom] + texteNum(rec.notes)

def recArray2Mat(tab):
    return listmap(rec2Cols, tab)

# La fonction comparerId(id1,id2) retourne 0 si les
# deux identifiants sont égaux, -1 si id1 est
# plus petit que id2, et 1 si id1 est plus grand
# que id2.

def comparerId(id1, id2):
    if id1.nom < id2.nom: return -1
    if id1.nom > id2.nom: return 1
    if id1.prenom < id2.prenom: return -1
    if id1.prenom > id2.prenom: return 1
    return 0

def comparerRec(rec1, rec2):
    return comparerId(rec1.id, rec2.id)

def tableauNul(n):
    return [0]*n

def fusion(liste1, liste2):

    if len(liste1) == 0: return liste2  # cas spéciaux
    if len(liste2) == 0: return liste1

    tabNul1 = tableauNul(len(liste1[0].notes))
    tabNul2 = tableauNul(len(liste2[0].notes))

    resultat = []
    i = 0  # index du prochain élément de liste1
    j = 0  # index du prochain élément de liste2

    while i < len(liste1) and j < len(liste2):
        rec1 = liste1[i]
        rec2 = liste2[j]
        comp = comparerRec(rec1, rec2)
        if comp < 0:
            resultat.append(struct(id=rec1.id,
                                   notes=rec1.notes+tabNul2))
            i += 1
        elif comp > 0:
            resultat.append(struct(id=rec2.id,
                                   notes=tabNul1+rec2.notes))
            j += 1
        else:
            resultat.append(struct(id=rec1.id,
                                   notes=rec1.notes+rec2.notes))
            i += 1
            j += 1

    while i < len(liste1):
        rec1 = liste1[i]
        resultat.append(struct(id=rec1.id,
                               notes=rec1.notes+tabNul2))
        i += 1

    while j < len(liste2):
        rec2 = liste2[j]
        resultat.append(struct(id=rec2.id,
                               notes=tabNul1+rec2.notes))
        j += 1

    return resultat

def lireNotes(path):
    return mat2RecArray(lireCSV(path))

def ecrireNotes(path, notes):
    ecrireCSV(path, recArray2Mat(notes))

def fusionNotesCSV(entree1, entree2, sortie):

    notes1 = lireNotes(entree1)
    notes2 = lireNotes(entree2)

    notes3 = fusion(notes1, notes2)

    ecrireNotes(sortie, notes3)
