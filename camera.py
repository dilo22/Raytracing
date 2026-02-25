import numpy as np
from vecteur import *

class Camera():
    def __init__(self,l,h,x,y,z,dir,orient,dist_foc):
        self.__longeur = l
        self.__hauteur = h
        self.__dimension = [self.l,self.h]
        self.__x = x
        self.__y = y
        self.__z = z
        self.__position = np.array([x,y,z])
        self.__direction = dir
        self.__orientation = orient
        self.__distance_focale = dist_foc
        p0 = np.array([0,0,0])
        ph = np.array([0,1,0])
        pd = np.array([1,0,0])
        self.__H = Vecteur(p0,ph)
        self.__D = Vecteur(p0,pd)
    
    ##### Getter et Setter #####
    @property
    def l(self):
        return self.__longeur
    @property
    def h(self):
        return self.__hauteur
    @property
    def dimension(self):
        return self.__dimension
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
    def direction(self):
        return self.__direction
    @property
    def orientation(self):
        return self.__orientation
    @property
    def distance_focale(self):
        return self.__distance_focale
    @property
    def H(self):
        return self.__H
    @property
    def D(self):
        return self.__D
    @l.setter
    def l(self, l):
        self.__longeur = l
    @h.setter
    def h(self, h):
        self.__hauteur = h
    @x.setter
    def x(self, x):
        self.__x = x
        self.__position = np.array([x, self.__y, self.__z])
    @y.setter
    def y(self, y):
        self.__y = y
        self.__position = np.array([self.__x, y, self.__z])
    @z.setter
    def z(self, z):
        self.__z = z
        self.__position = np.array([self.__x, self.__y, z])
    @direction.setter
    def direction(self, dir):
        self.__direction = dir
    @orientation.setter
    def orientation(self, orient):
        self.__orientation = orient
    @distance_focale.setter
    def distance_focale(self, dist_foc):
        self.__distance_focale = dist_foc
    def rayon(self, x, y):
        """
        Génère un rayon partant de la caméra et passant par le pixel (x, y) de l'écran.
        """
        pixel = np.array([x, y, 0])
        direction = pixel - self.__position
        return Vecteur(self.__position, direction)