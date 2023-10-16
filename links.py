##
## EPITECH PROJECT, 2023
## B-CNA-500-TLS-5-1-graphanalysis-sergey.borisenko
## File description:
## links
##

import utils
import parsing

def links(pathToLinks):
    """main function for links

    Args:
        path to the raw file
    """
    links_list = parsing.parse_links(pathToLinks)
    utils.print_links(links_list)
    # print(links_list)