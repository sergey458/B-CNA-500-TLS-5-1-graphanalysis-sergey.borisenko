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
    matrix = core.create_matrix(friend_list, distance_max)
    utils.print_matrix_plots(matrix)
    plot_list = parsing.parse_plots(plot_list)
    # print(names_list)
    # print(plot_list)
    print("\nConspiracies:")
    conspiracy_graph = build_conspiracy_graph(plot_list)
    closes_friends = find_close_friends(matrix, names_list)
    direct_enemies = find_direct_enemies(conspiracy_graph)
    result = stop_direct_enemies(conspiracy_graph, closes_friends, direct_enemies)
    print("\nResult:")
    print(result)

def build_conspiracy_graph(conspiracy_list):
    graph = {}

    for conspirators in conspiracy_list:
        conspirator, target = conspirators
        if target not in graph:
            graph[target] = [conspirator]
        else:
            graph[target].append(conspirator)
    return graph

def find_close_friends(matrix, friend_list):
    close_friends = []
    queen_position = friend_list.index('Cersei Lannister')
    for raw in matrix:
        if raw[queen_position] != 0:
            close_friends.append(friend_list[matrix.index(raw)])
    return close_friends

def find_direct_enemies(conspiracy_graph):
    direct_enemies = []

    direct_enemies = conspiracy_graph['Cersei Lannister']
    return direct_enemies

def stop_direct_enemies(conspiracy_graph, close_friends, direct_enemies):
    dead_enemies = []
    complots = []
    for enemy in direct_enemies:
        for friend in close_friends:
            if friend in conspiracy_graph[enemy]:
                complots.append([friend, enemy])
                dead_enemies.append(enemy)

    complots.sort(key=lambda x: (len(x), x[0], x[1]))
    for complot in complots:
        print(f"{complot[0]} -> {complot[1]}")

    dead_enemies.sort()
    direct_enemies.sort()
    if utils.compare_two_list(direct_enemies, dead_enemies):
        return "The crown is safe !"
    else:
        return "There is only one way out: treason !"






