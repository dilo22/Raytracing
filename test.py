import numpy as np
import matplotlib.pyplot as plt

def normaliser(vecteur):
    return vecteur / np.linalg.norm(vecteur)

def reflected(vecteur, axe):
    return vecteur - 2 * np.dot(vecteur, axe) * axe

def sphere_intersect(centre, radius, ray_origine_rayon, ray_direction_rayon):
    b = 2 * np.dot(ray_direction_rayon, ray_origine_rayon - centre)
    c = np.linalg.norm(ray_origine_rayon - centre) ** 2 - radius ** 2
    delta = b ** 2 - 4 * c
    if delta > 0:
        t1 = (-b + np.sqrt(delta)) / 2
        t2 = (-b - np.sqrt(delta)) / 2
        if t1 > 0 and t2 > 0:
            return min(t1, t2)
    return None

def objet_plus_proche(objects, ray_origine_rayon, ray_direction_rayon):
    distances = [sphere_intersect(obj['centre'], obj['radius'], ray_origine_rayon, ray_direction_rayon) for obj in objects]
    nearest_object = None
    min_distance = np.inf
    for index, distance in enumerate(distances):
        if distance and distance < min_distance:
            min_distance = distance
            nearest_object = objects[index]
    return nearest_object, min_distance

width = 300
height = 200

max_depth = 3

camera = np.array([0, 0, 1])
ratio = float(width) / height
screen = (-1, 1 / ratio, 1, -1 / ratio) # left, top, right, bottom

light = { 'position': np.array([5, 5, 5]), 'ambient': np.array([1, 1, 1]), 'diffuse': np.array([1, 1, 1]), 'specular': np.array([1, 1, 1]) }

objects = [
    { 'centre': np.array([-0.2, 0, -1]), 'radius': 0.7, 'ambient': np.array([0.1, 0, 0]), 'diffuse': np.array([0.7, 0, 0]), 'specular': np.array([1, 1, 1]), 'shininess': 100, 'reflection': 0.5 },
    { 'centre': np.array([0.1, 0.1, 0]), 'radius': 0.1, 'ambient': np.array([0.1, 0, 0.1]), 'diffuse': np.array([0.7, 0, 0.7]), 'specular': np.array([1, 1, 1]), 'shininess': 100, 'reflection': 0.5 },
    #{ 'centre': np.array([-0.3, 0, 0]), 'radius': 0.15, 'ambient': np.array([0, 0.1, 0]), 'diffuse': np.array([0, 0.6, 0]), 'specular': np.array([1, 1, 1]), 'shininess': 100, 'reflection': 0.5 },
    { 'centre': np.array([0, -9000, 0]), 'radius': 9000 - 0.9, 'ambient': np.array([0.1, 0.1, 0.1]), 'diffuse': np.array([0.6, 0.6, 0.6]), 'specular': np.array([1, 1, 1]), 'shininess': 100, 'reflection': 0.5 }
]

image = np.zeros((height, width, 3))
for i, y in enumerate(np.linspace(screen[1], screen[3], height)):
    for j, x in enumerate(np.linspace(screen[0], screen[2], width)):
        # screen is on origine_rayon
        pixel = np.array([x, y, 0])
        origine_rayon = camera
        direction_rayon = normaliser(pixel - origine_rayon)

        color = np.zeros((3))
        reflection = 1

        for k in range(max_depth):
            # check for intersections
            nearest_object, min_distance = objet_plus_proche(objects, origine_rayon, direction_rayon)
            if nearest_object is None:
                break

            intersection = origine_rayon + min_distance * direction_rayon
            normale_a_surface = normaliser(intersection - nearest_object['centre'])
            shifted_point = intersection + 1e-5 * normale_a_surface
            intersection_to_light = normaliser(light['position'] - shifted_point)

            _, min_distance = objet_plus_proche(objects, shifted_point, intersection_to_light)
            intersection_to_light_distance = np.linalg.norm(light['position'] - intersection)
            is_shadowed = min_distance < intersection_to_light_distance

            if is_shadowed:
                break

            eclairage = np.zeros((3))

            # ambiant
            eclairage += nearest_object['ambient'] * light['ambient']

            # diffuse
            eclairage += nearest_object['diffuse'] * light['diffuse'] * np.dot(intersection_to_light, normale_a_surface)

            # specular
            intersection_to_camera = normaliser(camera - intersection)
            H = normaliser(intersection_to_light + intersection_to_camera)
            eclairage += nearest_object['specular'] * light['specular'] * np.dot(normale_a_surface, H) ** (nearest_object['shininess'] / 4)
 
            # reflection
            color += reflection * eclairage
            reflection *= nearest_object['reflection']

            origine_rayon = shifted_point
            direction_rayon = reflected(direction_rayon, normale_a_surface)

        image[i, j] = np.clip(color, 0, 1)
    print("%d/%d" % (i + 1, height))

plt.imsave('image.png', image)