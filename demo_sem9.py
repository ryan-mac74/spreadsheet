# Source: https://studium.umontreal.ca/pluginfile.php/10728525/mod_resource/content/3/sem9-solutions.html#!

from read_write_file import *
from th_fichiers import lire_csv

def copier(path_source, path_dest):
    write_file(path_dest, read_file(path_source))

def extraire(path, index):
    for rangee in lire_csv(path):
        print(rangee[index])

def justifier(path):
    contenu = read_file(path)
    phrases = contenu.split('.')

    for i in range(len(phrases)):
        phrases[i] = phrases[i].replace('\n', ' ')

    write_file(path+'.just', '.\n'.join(phrases))
