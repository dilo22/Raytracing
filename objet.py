from couleur import *
from vecteur import *
from abc import ABC,abstractmethod

class Objet():
    def __init__(self,x,y,z,couleur,fact_reflex_diffu,fact_reflex_spec,fact_reflet,ombre):
        self.__x = x
        self.__y = y
        self.__z = z
        self.__position = np.array([x,y,z])
        self.__couleur = couleur
        self.__fact_reflex_diffu = fact_reflex_diffu
        self.__fact_reflex_spec = fact_reflex_spec
        self.__fact_reflet = fact_reflet
        self.__ombre = ombre
    
    
    ##### Getter et setter #####
    @property
    def x(self):
        return self.__x
    @property
    def y(self):
        return self.__y
    @property
    def z(self):
        return self.__z
    @property
    def position(self):
        return self.__position
    @property
    def couleur(self):
        return self.__couleur
    @property
    def fact_reflex_diffu(self):
        return self.__fact_reflex_diffu
    @property
    def fact_reflex_spec(self):
        return self.__fact_reflex_spec
    @property
    def fact_reflet(self):
        return self.__fact_reflet
    @property
    def ombre(self):
        return self.__ombre
    @x.setter
    def x(self, n):
        self.__x = n
        self.__position = np.array([self.__x,self.__y,self.__z])
    @y.setter
    def y(self, n):
        self.__y = n
        self.__position = np.array([self.__x,self.__y,self.__z])
    @z.setter
    def z(self, n):
        self.__z = n
        self.__position = np.array([self.__x,self.__y,self.__z])
    @position.setter
    def position(self, nouvelle_position):
        self.__position = nouvelle_position
    @couleur.setter
    def couleur(self,nouvelle_couleur):
        self.__couleur = nouvelle_couleur
    @fact_reflex_diffu.setter
    def fact_reflex_diffu(self, nouveau_fact_reflex_diffu):
        self.__fact_reflex_diffu = nouveau_fact_reflex_diffu
    @fact_reflex_spec.setter
    def fact_reflex_spec(self, nouveau_fact_reflex_spec):
        self.__fact_reflex_spec = nouveau_fact_reflex_spec
    @fact_reflet.setter
    def fact_reflet(self, nouveau_fact_reflet):
        self.__fact_reflet = nouveau_fact_reflet
    @ombre.setter
    def ombre(self, nouvelle_ombre):
        self.__ombre = nouvelle_ombre
     
    @abstractmethod    
    def intersection(self,origine,position):
        pass
    
    @abstractmethod 
    def normale(self):
        pass