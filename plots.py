##
## EPITECH PROJECT, 2023
## B-CNA-500-TLS-5-1-graphanalysis-sergey.borisenko
## File description:
## plots
##

import utils
import parsing
import links_core as core

def plots(friend_list, plot_list, distance_max):
    friend_list = parsing.parse_friends(friend_list)
    names_list = utils.get_list_of_friends(friend_list)
    utils.display_plots(names_list)
    matrix = core.create_matrix(friend_list)
    utils.print_matrix_plots(matrix, distance_max)