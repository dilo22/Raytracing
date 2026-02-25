from objet import *

class Sphere(Objet):
    def __init__(self,x,y,z,couleur,fact_reflex_diffu,fact_reflex_spec,fact_reflet,ombre,rayon):
        super().__init__(x,y,z,couleur,fact_reflex_diffu,fact_reflex_spec,fact_reflet,ombre)
        self.__rayon = rayon
        
    
    ##### Getter et setter ######
    @property
    def rayon(self):
        return self.__rayon
    @rayon.setter
    def rayon(self,n):
        self.__rayon = n
        
    # Implemente les methodes virtuelles 
    def intersection(self,vecteur_directeur,emplacement_camera):
        b = 2 * np.dot(vecteur_directeur, emplacement_camera - self.position)
        c = np.linalg.norm(emplacement_camera - self.position) ** 2 - self.rayon ** 2
        delta = b ** 2 - 4 * c
        if delta > 0:
            t1 = (-b + np.sqrt(delta)) / 2
            t2 = (-b - np.sqrt(delta)) / 2
            if t1 > 0 and t2 > 0:
                return min(t1, t2)
        elif delta == 0:
            t = -b / 2
            return t
        else: 
            return None
            
    def normale(self, vecteur_directeur,emplacmement_camera,pixel,obj):
            pt_inter = pixel + obj.intersection(vecteur_directeur,emplacmement_camera) * vecteur_directeur
            normale = Vecteur(pt_inter, obj.position)
            normale_normalise = normale.normalisation()
            return pt_inter,normale_normalise
        
        