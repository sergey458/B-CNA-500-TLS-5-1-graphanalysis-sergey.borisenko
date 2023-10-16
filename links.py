##
## EPITECH PROJECT, 2023
## B-CNA-500-TLS-5-1-graphanalysis-sergey.borisenko
## File description:
## links
##

import utils
import parsing
import links_core as core

# TO DO
# check if the two friends are in the list

def links(pathToLinks, friendA, friendB):
    """main function for links

    Args:
        path to the raw file
    """
    links_list = parsing.parse_links(pathToLinks)
    # utils.print_links(links_list)
    # core.check_if_obvious(friendA, friendB)
    # core.create_matrix(links_list)
    # print(core.distance_between_friends(links_list, friendA, friendB))
    utils.display_result(friendA, friendB, core.distance_between_friends(links_list, friendA, friendB))