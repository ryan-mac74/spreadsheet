# Source: https://studium.umontreal.ca/pluginfile.php/10763673/mod_resource/content/2/sem11-solutions.html#!

def premiers(n):  # retourne un tableau des n premiers nombres premiers
    resultat = [2]
    i = 3
    while len(resultat) < n:
        d = 2
        while d*d <= i:
            if i % d == 0:
                break
            d += 1
        else:
            resultat.append(i)
        i += 2
    return resultat

def table(contenu): return '<table>' + contenu + '</table>'
def tr(contenu): return '<tr>' + contenu + '</tr>'
def td(contenu): return '<td>' + contenu + '</td>'

def grouper(lst, taille):  # taille = taille maximale des groupes
    groupes = []
    accum = []
    for elem in lst:
        accum.append(elem)
        if len(accum) == taille:
            groupes.append(accum)
            accum = []
    if len(accum) > 0:
        groupes.append(accum)
    return groupes

def trJoin(lst): return tr(''.join(lst))
def tableJoin(lst): return table(''.join(lst))

def listToTable(lst, taille):
    return tableJoin(list(map(trJoin, grouper(list(map(td, lst)), taille))))

def styler(n):
    s = str(n)
    if len(s) >= 2 and s[0] == s[-1]:
        return '<div style="background-color: lime">'+s+'</div>'
    else:
        return s
    
css = """
<style>
#cb-body { font-size: 24px; }
#cb-body td { border: 1px solid black; padding:0; }
</style>
"""

# body = document.body
# body.innerHTML = css + listToTable(list(map(styler, premiers(200))), 10)
