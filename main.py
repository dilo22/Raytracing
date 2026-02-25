from vecteur import *
from couleur import *
from objet import *
from sphere import *
from camera import *
from scene import *
from lumiere import *
from plan import * 

LONGEUR = 300
HAUTEUR = 200

if __name__ == "__main__":
    
    
    
    ##### Test des couleurs #####
    c1 = [0,255,0]
    c2 = [255,255,255]
    
   
    ##### Test des sphères #####
    sphr1 = Sphere(0, 0, -1, c1, np.array([0.7, 0, 0]), np.array([1, 1, 1]), 0.5, True, 0.7)
    plan = Plan(0,-10,-10, [148,148,148], np.array([0.7, 0, 0]), np.array([1, 1, 1]),0.0,False,0,1,0)
    ##### Test des lumières #####
    lumiere = Lumiere(5, 5, 5, c2)
    
    ##### Test des notre caméra #####
    cam = Camera(LONGEUR,HAUTEUR,0,0,0,None,None,1)
    focale_position = np.array([cam.x,cam.y,cam.z+cam.distance_focale])
    ratio = LONGEUR/HAUTEUR
    ecran = (-1,1/ratio,1,-1/ratio)
    objets = [sphr1,plan]
    lumieres = [lumiere]
    p0 = cam.position + cam.H * (cam.h/2 - 1/2) - cam.D * (cam.l/2 - 1/2)

    ##### Test de notre scene #####
    scn = Scene(None,objets,lumieres,[0.7,0.7,0.7],None)
    
    scn.afficher(LONGEUR,HAUTEUR,p0,cam,focale_position,ecran)
