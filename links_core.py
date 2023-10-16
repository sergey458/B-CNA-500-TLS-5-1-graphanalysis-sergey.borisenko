##
## EPITECH PROJECT, 2023
## B-CNA-500-TLS-5-1-graphanalysis-sergey.borisenko
## File description:
## links_core
##

def check_if_obvious(friendA, friendB):
    """check if the link is obvious

    Args:
        friendA (str): first friend
        friendB (str): second friend
    """
    if (friendA == friendB):
        print("Degree of separation between ", friendA, " and ", friendB, ": 0", sep="")