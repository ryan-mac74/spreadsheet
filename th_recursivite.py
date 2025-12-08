# Source: https://studium.umontreal.ca/pluginfile.php/10719775/mod_resource/content/1/13-recursivite.pdf

def fusion(liste1, liste2):

    resultat = []
    i = 0  # index du prochain élément de liste1
    j = 0  # index du prochain élément de liste2

    while i < len(liste1) and j < len(liste2):
        if liste1[i] < liste2[j]:
            resultat.append(liste1[i])
            i += 1
        else:
            resultat.append(liste2[j])
            j += 1

    while i < len(liste1): resultat.append(liste1[i]) ; i += 1
    while j < len(liste2): resultat.append(liste2[j]) ; j += 1

    return resultat

def trier(liste):
    if len(liste) <= 1:
        return liste.copy()
    else:
        milieu = len(liste) // 2
        tri1 = trier( liste[:milieu] )
        tri2 = trier( liste[milieu:] )
        return fusion(tri1, tri2)
    
def positionFenetre(t, val, bas, haut):

    # si val est dans t sa position est dans
    # l'intervalle d’indexes bas..haut inclusivement

    if bas <= haut:
        i = (bas+haut) // 2
        if val < t[i]:
            return positionFenetre(t, val, bas, i-1)
        elif val > t[i]:
            return positionFenetre(t, val, i+1, haut)
        else:
            return i

    return -1  # pas trouvé

def positionTrie(t, val):
    return positionFenetre(t, val, 0, len(t)-1)
