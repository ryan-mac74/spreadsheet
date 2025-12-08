# Source: https://studium.umontreal.ca/pluginfile.php/10719778/mod_resource/content/1/11-operations-tableaux.pdf

import functools

def renverser(tab):
    return functools.reduce(lambda x,y: [y]+x, tab, [])
