##
## EPITECH PROJECT, 2023
## B-CNA-500-TLS-5-1-graphanalysis-sergey.borisenko
## File description:
## utils
##

def print_links(links_list):
    """print the links

    Args:
        links_list (list): links list
    """
    for link in links_list:
        print(link[0] + "->" + link[1])

def get_list_of_friends(links_list):
    """get the list of friends

    Args:
        links_list (list): links list

    Returns:
        friends_list (list): friends list
    """
    friends_list = []
    for link in links_list:
        if (link[0] not in friends_list):
            friends_list.append(link[0])
        if (link[1] not in friends_list):
            friends_list.append(link[1])
    friends_list.sort()
    return friends_list

def display_result(friendA, friendB, distance):
    """display the result

    Args:
        friendA (str): first friend
        friendB (str): second friend
        distance (int): distance
    """
    print("Degree of separation between ", friendA, " and ", friendB, ": ", distance, sep="")

def display_plots(names_list):
    """display the plots

    Args:
        names_list (list): names list
    """
    print("Names:")
    for name in names_list:
        print(name)
    print("")
    print("Relationships:")

def print_matrix(matrix):
    """print the matrix

    Args:
        matrix (list): matrix
    """
    for row in matrix:
        for col in row:
            print(col, end=" ")
        print("")

def print_matrix_plots(matrix):
    """print the matrix

    Args:
        matrix (list): matrix
        max_distance (int): max distance
    """
    for row in matrix:
        i = len(row)
        i2 = 0
        for col in row:
            if i2 == i - 1:
                print(col, end="")
            else:
                print(col, end=" ")
            i2 += 1
        print("")

def compare_two_list(lista, listb):
    """compare two lists

    Args:
        lista (list): list a
        listb (list): list b

    Returns:
        bool: True if the lists are the same
    """
    if (len(lista) != len(listb)):
        return False
    for i in range(len(lista)):
        if (lista[i] != listb[i]):
            return False
    return True