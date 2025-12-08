# Source: https://studium.umontreal.ca/pluginfile.php/10685138/mod_resource/content/1/08-structures-tableaux.pdf

from structure import struct

def minmax(t):

    # suppose que len(t) >= 1

    mm = struct(min=t[0], max=t[0])

    for i in range(1, len(t)):
        if t[i] < mm.min:
            mm.min = t[i]
        elif t[i] > mm.max:
            mm.max = t[i]

    return mm

def renverserTab(t):
    for i in range(len(t)//2):
        j = -1 - i
        temp = t[i]
        t[i] = t[j]
        t[j] = temp
        