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
    _direct_enemies = direct_enemies.copy()

    _close_friends = list(set(close_friends))  # temporaire car doublons présents


    for enemy in direct_enemies:
        for conspiracy in conspiracy_graph.items():
            if (enemy == conspiracy[0]):
                for conspirator in conspiracy[1]:
                    for friend in close_friends:
                        if (friend == conspirator):
                            complots.append([friend, enemy])
                            dead_enemies.append(enemy)
                            _direct_enemies.remove(enemy)
                            break
                break


    for friend in close_friends:
        for complot in complots:
            if (friend == complot[0]):
                print(complot[0], "->", complot[1])
                break
    complots.clear()
            

    if (len(_direct_enemies) != 0):
        for enemy in _direct_enemies: # 3 ennemies
            for conspiracy in conspiracy_graph.items():
                if (enemy == conspiracy[0]):
                    for conspirator in conspiracy[1]: # les gens qui complotent contre les ennemies de la reinne [a, b, c]
                        for conspiracy2 in conspiracy_graph.items():
                            if (conspirator == conspiracy2[0]):
                                complots.append([conspirator, enemy])
                                dead_enemies.append(enemy)
                                for conspirator2 in conspiracy2[1]: # les gens qui complotent contre les gens qui complotent contre les ennemies de la reinne
                                    for conspiracy3 in conspiracy_graph.items():
                                        if (conspirator2 == conspiracy3[0]):
                                            for conspirator3 in conspiracy3[1]:
                                                for friend in close_friends:
                                                    if (friend == conspirator3):
                                                        complots.append([friend, conspirator2, conspirator, enemy])
                                                        dead_enemies.append(conspirator3)
                                                        _direct_enemies.remove(enemy)
                                                        break
                                            break
                                break
                    break


    for friend in _close_friends:
        for complot in complots:
            if (friend == complot[0]):
                print(complot[0], "->", complot[1], "->", complot[2], "->", complot[3])
                break


    if (len(_direct_enemies) != 0):
        for enemy in _direct_enemies:
            print("No conspiracy possible against", enemy)

    dead_enemies.sort()
    direct_enemies.sort()
    if len(_direct_enemies) == 0:
        return "The crown is safe !"
    else:
        return "There is only one way out: treason !"






