##
## EPITECH PROJECT, 2023
## B-CNA-500-TLS-5-1-graphanalysis-sergey.borisenko
## File description:
## error_handling
##

def check_if_file_correctly_formated(file_path):
    file = open(file_path)
    lines = file.readlines()
    file.close()
    for line in lines:
        if len(line.split(' is friends with ')) != 2:
            return False
        
def check_if_file_correctly_formated2(file_path):
    file = open(file_path)
    lines = file.readlines()
    file.close()
    for line in lines:
        if len(line.split(' is plotting against ')) != 2:
            return False