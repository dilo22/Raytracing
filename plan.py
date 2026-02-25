from objet import *

class Plan(Objet):
    def __init__(self,x,y,z,couleur,fact_reflex_diffu,fact_reflex_spec,fact_reflet,ombre,normalex,normaley,normalez):
        super().__init__(x,y,z,couleur,fact_reflex_diffu,fact_reflex_spec,fact_reflet,ombre)
        self.__normale = np.array([normalex,normaley,normalez])
        
    
    # Getter et setter
    @property
    def normale(self):
        return self.__normale
    @normale.setter
    def set_normale(self,x,y,z):
        self.__normale = np.array([x,y,z])
        
    # Implemente les methodes virtuelles 
    def intersection(self,vecteur_directeur,emplacement_camera):
        """
        Calcule l'intersection entre le rayon et ce plan.
        Retourne le paramètre t de l'intersection si elle existe, sinon None.
        """
        num = np.dot(self.normale, vecteur_directeur.get_origine) + self.eq_plan()
        denum = np.dot(self.normale, vecteur_directeur.get_vecteur)
        t = -num / denum
        return t if t > 0 else None
    
    def normale(self):
        """
        Calcule la normale à ce plan au point donné.
        """
        return self.normale
      
    
    def eq_plan(self):
        '''
        On essaye de trouver l'equation paramètrique du plan.
        Ax + By + Cz + D = 0
        On trouve le D qui va nous servir pour la suite des opérations
        '''
        D = self.normale[0]*self.x + self.normale[1]*self.y + self.normale[2]*self.z
        return D