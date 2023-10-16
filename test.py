from collections import defaultdict, deque

def distance_entre_amis(relations, ami1, ami2):
    # Créer un dictionnaire pour représenter le graphe d'amitié
    graph = defaultdict(list)
    for relation in relations:
        a, b = relation
        graph[a].append(b)
        graph[b].append(a)
    
    # Initialiser une file pour le BFS
    queue = deque()
    
    # Créer un dictionnaire pour enregistrer la distance entre les amis
    distance = {ami1: 0}
    
    # Commencer par le premier ami
    queue.append(ami1)
    
    while queue:
        ami = queue.popleft()
        
        # Parcourir les amis liés à ami
        for ami_voisin in graph[ami]:
            # Si l'ami voisin n'a pas encore de distance calculée
            if ami_voisin not in distance:
                distance[ami_voisin] = distance[ami] + 1
                queue.append(ami_voisin)
    
    # La distance entre les deux amis est la valeur enregistrée dans le dictionnaire
    if ami2 in distance:
        return distance[ami2]
    else:
        # Si les deux amis ne sont pas reliés, retournez -1 ou une autre valeur appropriée
        return -1

# Exemple d'utilisation
relations = [["a", "e"], ["b", "a"], ["c", "a"]]
ami1 = "b"
ami2 = "c"

resultat = distance_entre_amis(relations, ami1, ami2)
print(f"La distance entre {ami1} et {ami2} est de {resultat} amis.")
