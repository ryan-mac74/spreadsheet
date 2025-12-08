# Source: https://studium.umontreal.ca/pluginfile.php/10728525/mod_resource/content/3/sem9-solutions.html#!

def read_file(path):
    return open(path, 'rb').read().decode('utf-8')

def write_file(path, texte):
    f = open(path, 'wb')
    f.write(texte.encode('utf-8'))
    f.close()
