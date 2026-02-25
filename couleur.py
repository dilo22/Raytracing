import numpy as np

class Couleur():
    def __init__(self,r: float,v: float,b: float):
        self.__r = self.couleur_valide(r)               # On regarde si la couleur est comprise entre 0 et 255
        self.__v = self.couleur_valide(v)               # On regarde si la couleur est comprise entre 0 et 255
        self.__b = self.couleur_valide(b)               # On regarde si la couleur est comprise entre 0 et 255
        self.__couleur = np.array([                     # Si pas de problème on créer le vecteur de lumière
            self.r,            
            self.v,
            self.b
        ])
        
    ##### Getter et Setter #####    
    @property
    def r(self):
        return self.__r
    @property
    def v(self):
        return self.__v
    @property
    def b(self):
        return self.__b
    @property
    def couleur(self):
        return self.__couleur
    @r.setter
    def r(self,n):
        self.couleur_valide(n)                          # On regarde que la nouvelle couleur est bien valide
        self.__r = n
    @v.setter
    def v(self,n):
        self.couleur_valide(n)                          # On regarde que la nouvelle couleur est bien valide
        self.__v = n
    @b.setter
    def b(self,n):
        self.couleur_valide(n)                          # On regarde que la nouvelle couleur est bien valide
        self.__b = n
        
    def __add__(self,c2):
        '''
        Mélange de deux couleurs
        '''
        r = (self.couleur[0] + c2.couleur[0]) // 2
        v = (self.couleur[1] + c2.couleur[1]) // 2
        b = (self.couleur[2] + c2.couleur[2]) // 2
        return np.array((r,v,b))                        # Si nos deux couleurs sont valides alors pas besoin de revérifier
    
    def __mul__(self,c2):
        """
        Surcharge de l'opérateur * pour la multiplication de couleurs.
        """
        r = min(self.r * c2.r, 255)
        v = min(self.v * c2.v, 255)
        b = min(self.b * c2.b, 255)
        return Couleur(r, v, b)
    
    def couleur_valide(self,c):
        '''
        On vérifie que notre valeur de couleur est bien comprise entre 0 et 255 sinon on renvoie une erreur
        '''
        if c < 0:
            c = 0
            return c
        
        elif c > 255:
            c = c/255
            return c
        else:
            return 