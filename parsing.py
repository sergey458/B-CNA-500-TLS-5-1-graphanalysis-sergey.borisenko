##
## EPITECH PROJECT, 2023
## B-CNA-500-TLS-5-1-graphanalysis-sergey.borisenko
## File description:
## parsing
##

def parse_links(pathToLinks):
    """take the raw file and make the links list

    Args:
        path to the raw file

    Returns:
        the links list
    """
    file = open(pathToLinks)
    lines = file.readlines()
    file.close()
    links_list = []
    for line in lines:
        links_list.append(line.split('-'))
    links_list = parse_friends(pathToLinks)
    return links_list

def parse_friends(pathToFriends):
    """remove the extra text

    Args:
        take the raw link list

    Returns:
        return a cleaned list
    """
    file = open(pathToFriends)
    lines = file.readlines()
    file.close()
    friends_list = []
    for line in lines:
        friends_list.append(line.split(' is friends with '))
    return remove_back_to_line(friends_list)

def remove_back_to_line(links_list):
    """remove the back to line

    Args:
        take the raw link list

    Returns:
        return a cleaned list
    """
    for link in links_list:
        link[1] = link[1].replace('\n', '')
    return links_list

def parse_plots(pathToPlots):
    """take the raw file and make the plots list

    Args:
        path to the raw file

    Returns:
        the plots list
    """
    file = open(pathToPlots)
    lines = file.readlines()
    file.close()
    plots_list = []
    for line in lines:
        plots_list.append(line.split(' is plotting against '))
    return remove_back_to_line(plots_list)
