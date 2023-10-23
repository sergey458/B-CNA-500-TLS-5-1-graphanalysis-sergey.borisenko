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
    print("=======================================")
    conspiracy_graph = build_conspiracy_graph(plot_list)
    print(conspiracy_graph)
    print("=================CLOSE FRIENDS======================")
    closes_friends = find_close_friends(matrix, names_list)
    print(closes_friends)
    # print("=======================================")
    # direct_enemies = find_direct_enemies(conspiracy_graph, closes_friends)
    # print(direct_enemies)
    # print("=======================================")
    # result = stop_direct_enemies(conspiracy_graph, closes_friends)
    # print(result)
    # print("=======================================")
    # indirect_enemies = find_indirect_enemies(conspiracy_graph, closes_friends, direct_enemies)
    # print(indirect_enemies)
    # print("=======================================")
    # result = stop_indirect_enemies(conspiracy_graph, closes_friends, indirect_enemies)
    # print(result)
    # print("=======================================")
    # result = stop_enemies(conspiracy_graph, closes_friends, names_list)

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
    # close_friends = set()

    # queen_position = friend_list.index('Cersei Lannister')
    # for friend in friend_list:
    #     if friend in conspiracy_graph:
    #         friend_position = friend_list.index(friend)
    #         proximity = abs(friend_position - queen_position)
    #         if proximity <= int(n):
    #             close_friends.add(friend)
    # return close_friends
    close_friends = []
    queen_position = friend_list.index('Cersei Lannister')
    for raw in matrix:
        if raw[queen_position] != 0:
            close_friends.append(friend_list[matrix.index(raw)])
    return close_friends

def find_direct_enemies(conspiracy_graph, close_friends):
    direct_enemies = []

    for target, conspirators in conspiracy_graph.items():
        for conspirator in conspirators:
            if conspirator not in close_friends:
                direct_enemies.append(target)
    return direct_enemies

def stop_direct_enemies(conspiracy_graph, close_friends):
    chains_of_treason = []

    for friend in close_friends:
        if friend in conspiracy_graph:
            for enemy in conspiracy_graph[friend]:
                chain = [friend, enemy, 'Reine']
                chains_of_treason.append(chain)
    chains_of_treason.sort(key=lambda x: (len(x), x[0], x[1]))
    for chain in chains_of_treason:
        print(f"{chain[0]} -> {chain[1]} -> {chain[2]}")
    return "La Couronne est en sécurité !"


def stop_indirect_enemies(conspiracy_graph, close_friends, queen_name):
    chains_of_treason = []

    for friend in close_friends:
        if friend in conspiracy_graph:
            for enemy in conspiracy_graph[friend]:
                if enemy not in close_friends:
                    chain = [friend, enemy, queen_name]
                    chains_of_treason.append(chain)
    if not chains_of_treason:
        return "Il n'y a qu'une issue : la trahison !"
    chains_of_treason.sort(key=lambda x: (len(x), x[0], x[1]))
    for chain in chains_of_treason:
        print(f"{chain[0]} -> {chain[1]} -> {chain[2]}")
    return "La Couronne est en sécurité !"

def find_indirect_enemies(conspiracy_graph, close_friends, queen_name):
    indirect_enemies = []

    for friend in close_friends:
        if friend in conspiracy_graph:
            conspirators = conspiracy_graph[friend]
            for conspirator in conspirators:
                if conspirator != queen_name and conspirator not in close_friends:
                    indirect_enemies.append(conspirator)

    return indirect_enemies