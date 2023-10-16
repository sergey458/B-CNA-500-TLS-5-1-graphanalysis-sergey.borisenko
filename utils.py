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