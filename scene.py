from camera import *
from lumiere import *
from sphere import *
from PIL import Image
from vecteur import *
from icecream import ic


class Scene():
    def __init__(self,cam,objs, lumieres,lumiere_amb,fichier_img):
        self.__camera = cam
        self.__objets = objs
        self.__lumieres = lumieres
        self.__lumiere_ambiante = lumiere_amb
        self.__fichier_image = fichier_img
        
    @property
    def objets(self):
        return self.__objets 
    @property
    def lumieres(self):
        return self.__lumieres
    
    @property
    def lumiere_ambiante(self):
        return self.__lumiere_ambiante
    
    def raytracing(self,p0,cam,focale_position,ecran):
        '''
        Méthode principale qui créer le raytracing
        '''
        liste_img = []
        for i, y in enumerate(np.linspace(ecran[1], ecran[3], cam.h)):
            for j, x in enumerate(np.linspace(ecran[0], ecran[2], cam.l)):
                
                pixel = np.array([x, y, 0])
                # Ici notre vecteur directeur de notre point que l'on normalise par la suite
                vect = Vecteur(focale_position,pixel)
                vect_normalise = vect.normalisation()
                # Pour chaque objet de notre scène on regarde si il y une intersection (a finir car pas au point)
                for objet in self.objets:
                    if (objet.intersection(vect_normalise,focale_position) is not None):
                        point_intersection , normale = objet.normale(vect_normalise,focale_position,pixel,objet)
                        # On créer un point d'intersection décalé afin de ne pas avoir de problème avec les ombres de notre propre objet
                        point_intersection_decale = point_intersection + 1e-5 * normale
                        # Ici on regarde si les rayons qui touche notre sphère touche aussi notre source lumineuse 
                        # si c'est le cas alors on additionne les deux couleurs afin d'obtenir une couleur (a finir car pas au point)
                        #ambiant= np.multiply(objet.couleur,0.2)
                        for lumiere in self.lumieres:
                            intersection_lumiere = Vecteur(point_intersection_decale, lumiere.position)
                           
                            # Diffuse
                            intersection_lumiere_normalise = intersection_lumiere.normalisation()
                            diffuse = max(0,np.dot(normale, intersection_lumiere_normalise))

                            # Speculaire
                            tmp = np.dot(normale, np.multiply(intersection_lumiere_normalise, -1))*2
                            reflet = intersection_lumiere_normalise + np.multiply(tmp, normale)
                            speculaire = max(0,np.dot(reflet, np.multiply(vect_normalise,-1)) )** 30
                            
        
                            couleur = [0,0,0]  #IA *KA                          #io              #L.N   *  KD             255           R.V                    ks
                            couleur[0] += self.lumiere_ambiante[0] + objet.couleur[0] * ((diffuse * objet.fact_reflex_diffu) + lumiere.couleur[0]*(speculaire * objet.fact_reflex_spec)  )
                            couleur[1] += self.lumiere_ambiante[1]  + objet.couleur[1] * ((diffuse * objet.fact_reflex_diffu) + lumiere.couleur[1]*(speculaire * objet.fact_reflex_spec ) )
                            couleur[2] += self.lumiere_ambiante[2]  + objet.couleur[2] * ((diffuse * objet.fact_reflex_diffu) + lumiere.couleur[2]*(speculaire * objet.fact_reflex_spec ) )
                            
                            """ couleur[0] += self.lumiere_ambiante[0] * 0.2 + objet.couleur[0] * ((diffuse * 0.2) + speculaire * objet.fact_reflex_spec)
                            couleur[1] += self.lumiere_ambiante[1] * 0.2 + objet.couleur[1] * ((diffuse * 0.2) + speculaire * objet.fact_reflex_spec)
                            couleur[2] += self.lumiere_ambiante[2] * 0.2 + objet.couleur[2] * ((diffuse * 0.2) + speculaire * objet.fact_reflex_spec) """
                            """ if(objet.intersection(intersection_lumiere_normalise,lumiere.position)is None):
                                couleur = [couleur[0],couleur[1],couleur[2]]
                                #couleur= [min(255,max(0,int(c)))for c in couleur]
                                ic(couleur)
                            else:
                                couleur = objet.couleur """ 
                            
                            
                        c=[couleur[0][0],couleur[1][0],couleur[2][0]]
                        liste_img.append([(i,j),c])
                    else :
                        couleur=[0,0,0]
        return liste_img
    
    def afficher(self,longeur,hauteur,p0,cam,focale_position,ecran):
        '''
        Créer un fichier image de notre scène avec le rendu qui va bien
        '''
        # Créer un écran virtuel vide (avec des pixels noirs)
        ecran_virtuelle = np.zeros((hauteur, longeur, 3), dtype=np.uint8)

        # Liste_image est de la forme [position, couleur]
        liste_img = self.raytracing(p0,cam,focale_position,ecran)
        # Mettre à jour l'écran virtuel avec les couleurs des pixels intersectés par le raycasting
        
        for (x, y), couleur in liste_img:
            
            if 0 <= x < longeur and 0 <= y < hauteur:
                ecran_virtuelle[y,x] = couleur  # Modifier la couleur du pixel

        # Convertir le tableau numpy en image PIL
        image = Image.fromarray(ecran_virtuelle)

        # Enregistrer l'image avec PIL
        image.save("raycasting_image12.png")
    
    