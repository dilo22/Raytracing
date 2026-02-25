from couleur import *

class Lumiere():
    def __init__(self,x,y,z,couleur):
        self.__position = np.array([x,y,z])
        self.__couleur = couleur
        
        
    ##### Getter et setter ######
    @property
    def position(self):
        return self.__position
    @property
    def couleur(self):
        return self.__couleur
    @position.setter
    def position(self,x,y,z):
        self.__position = np.array([x,y,z])