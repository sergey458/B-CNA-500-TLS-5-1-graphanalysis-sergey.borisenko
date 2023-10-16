##
## EPITECH PROJECT, 2023
## B-CNA-500-TLS-5-1-graphanalysis-sergey.borisenko
## File description:
## links_core
##

import utils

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

def create_matrix(links_list):
    """create a matrix

    Args:
        links_list (list): links list

    Returns:
        matrix (list): matrix
    """
    fiends_list = utils.get_list_of_friends(links_list)
    print(fiends_list)
    size = len(links_list)
    for x in range(0, size + 1):
        for y in range(0, size +1):
            if (x == y):
                print("0", end="")
            elif (check_if_linked(links_list, fiends_list[x], fiends_list[y]) or check_if_linked(links_list, fiends_list[y], fiends_list[x])):
                print("1", end="")
            else: 
                print(".", end="") 
            # print(links_list[x][0], links_list[y][1], end=" ")
        print("")