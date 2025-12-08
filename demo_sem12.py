# Source: https://studium.umontreal.ca/pluginfile.php/10772716/mod_resource/content/3/sem12-solutions.html#!

def somme_chiffres(n):
    if n <= 99:
        return n%10 + n//10
    else:
        return n%10 + somme_chiffres(n//10)
