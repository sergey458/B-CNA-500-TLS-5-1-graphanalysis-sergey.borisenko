##
## EPITECH PROJECT, 2023
## B-CNA-500-TLS-5-1-graphanalysis-sergey.borisenko
## File description:
## links_core
##

import utils
from collections import defaultdict, deque

def check_if_obvious(friendA, friendB):
    """check if the link is obvious

    Args:
        friendA (str): first friend
        friendB (str): second friend
    """
    if (friendA == friendB):
        print("Degree of separation between ", friendA, " and ", friendB, ": 0", sep="")

def check_if_linked(links_list, friendA, friendB):
    """check if the two friends are linked

    Args:
        links_list (list): links list
        friendA (str): first friend
        friendB (str): second friend
    """
    for link in links_list:
        if (link[0] == friendA and link[1] == friendB):
            # print("Degree of separation between ", friendA, " and ", friendB, ": 1", sep="")
            return True
        
def distance_between_friends(relations, friendA, friendB):
    """calculate the distance between two friends

    Args:
        relations (list): relations list
        friendA (str): first friend
        friendB (str): second friend

    Returns:
        int: distance
    """
    graph = {}

    for relation in relations:
        a, b = relation
        if a not in graph:
            graph[a] = []
        if b not in graph:
            graph[b] = []
        graph[a].append(b)
        graph[b].append(a)
    queue = []
    distance = {friendA: 0}
    queue.append(friendA)
    while queue:
        ami = queue.pop(0)
        for neighbourg in graph[ami]:
            if neighbourg not in distance:
                distance[neighbourg] = distance[ami] + 1
                queue.append(neighbourg)
    if friendB in distance:
        return distance[friendB]
    else:
        return -1

def create_matrix(links_list, distance_max):
    """create a matrix

    Args:
        links_list (list): links list
        distance_max (int): max distance

    Returns:
        matrix (list): matrix
    """
    fiends_list = utils.get_list_of_friends(links_list)
    size = len(fiends_list)
    matrix = [[0 for x in range(size)] for y in range(size)]
    for x in range(0, size):
        for y in range(0, size):
            temp = distance_between_friends(links_list, fiends_list[x], fiends_list[y])
            if (temp > int(distance_max)):
                temp = 0
            matrix[x][y] = temp
    return matrix