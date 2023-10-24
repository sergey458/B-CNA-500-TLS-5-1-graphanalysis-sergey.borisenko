import sys
import links as ln
import plots as pl

import error_handling

def friends_to_matrices(pathToFriends):
    piLines = ""

    with open(pathToFriends) as piFile:
       piLines = piFile.read()
       piFile.close()

    print(piLines)
    return 0



def plots_to_matrices(pathToPlots):
    crFile = open(pathToPlots)
    crLines = ""
    #for i in range(crFile):
    #    crLines += crFile[i]
    #print(crLines)
    return 0

def error_handling_args(args):
    if (len(args) != 5):
        return 84
    if (args[1] != "--links" and args[1] != "--plots"):
        return 84

    if (args[1] == "--links"):
        try:
            file = open(args[2])
            file.close()
        except FileNotFoundError:
            return 84
        try:
            if (error_handling.check_if_file_correctly_formated(args[2]) == False):
                return 84
        except:
            return 84
    
    if (args[1] == "--plots"):
        try:
            file = open(args[2])
            file.close()
        except FileNotFoundError:
            return 84
        try:
            file = open(args[3])
            file.close()
        except FileNotFoundError:
            return 84
        try:
            int(args[4])
        except ValueError:
            return 84
        try:
            if (error_handling.check_if_file_correctly_formated(args[2]) == False):
                return 84
        except:
            return 84
        try:
            if (error_handling.check_if_file_correctly_formated2(args[3]) == False):
                return 84
        except:
            return 84

    return 0

def main(args):
    try :
        if (error_handling_args(args) == 84):
            return 84
        if (args[1] == "--links"):
            ln.links(args[2], args[3], args[4])
        if (args[1] == "--plots"):
            # friends_to_matrices(args[2])
            # plots_to_matrices(args[3])
            pl.plots(args[2], args[3], args[4])
    except:
        return 84
    return 0

sys.exit(main(sys.argv))
