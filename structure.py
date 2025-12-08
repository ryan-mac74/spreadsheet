# Source: https://studium.umontreal.ca/pluginfile.php/10685138/mod_resource/content/1/08-structures-tableaux.pdf

class struct:
    def __init__(self, **fields):
        self.__dict__.update(fields)
    
    def __repr__(self):
        return 'struct('+(', '.join(list(map(lambda f:f+'='+repr(self.__dict__[f]),
                                             self.__dict__))))+')'
