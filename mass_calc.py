# Tags:
# Volume: RFCC_3605_V
# Density: RFCC_3605_D
# Формула для вычисления массы резервуара: Mass = Volume * Density

# Задача: Создать автоматический расчет массы операции. Пользователь вводит время начала (DD.MM.YY HH:MM:SS) и время окончания операции (DD.MM.YY HH:MM:SS) 
# и получает значение массы этой операции. Масса операции = Масса резервуара на конец операции - Масса резервуара на начало операции
# 2026-07-29 11:00:00
# 2026-07-30 11:00:00

from connectfile import Connection
from dbreader import *
from constants import *
from equation import equation
from regnlog import *

connection = Connection()
connection.connect_to_Server("SSHYB2045PI")

tag_volume = "RFCC_3608_V"
tag_density = "RFCC_3608_D"
userdb()
create_db()
system_cycle = 0
register_cycle = 0
work_cycle = 0

while system_cycle == 0:

    while register_cycle == 0:
        print(reg)
        reg_choice = int(input("Login or register a new user?: "))
        if reg_choice == 1:
            uname = str(input("Enter username: "))
            pas = str(input("Enter pasword: "))
            if log_in(uname, pas) == True:
                register_cycle = 1
                work_cycle = 0
            else:
                print("\nWrong username or password!")
        elif reg_choice == 2:
            uname = str(input("Enter new username: "))
            pas = str(input("Enter pasword: "))
            register(uname, pas)
            print("\nRegistered successfully")

    while work_cycle == 0:
        print(command)
        operation_type = str(input("Operation type: "))

        if operation_type == "1":
            start = str(input("Start time: "))
            end = str(input("End time: "))

            data_list = equation(start, end, uname)
            log_add(data_list)

        elif operation_type == "2" or operation_type == "3":
            
            if operation_type == "2":
                start = str(input("Start time: "))
                end = str(input("End time: "))
                logs = log_find(start, end)
                result = []
                for row in logs:
                    result.append(list(row))
            elif operation_type == "3":
                logs = log_list()
                result = []
                for row in logs:
                    result.append(list(row))
            
            for num, row in enumerate(result, start = 1):
                print(num, ".", listoutput.format(row[0], row[1], row[2], row[3], row[4], row[5]))

            element = int(input("Choose the element you wish to work with: "))
            operation = result[element - 1]
            
            print(instruction)

            action = str(input("What operation you wish to perform?: "))
            if action == "1":
                if operation[-1] == uname:
                    log_delete(operation[0])
                    print("Log deleted")
                else:
                    print("Access denied")
            elif action == "2":
                if operation[-1] == uname:
                    start = str(input("Start time: "))
                    end = str(input("End time: "))
                    data_list = equation(start, end, uname)
                    log_edit(operation[0], data_list)
                    print("Log edited")
                else:
                    print("Access denied")
        elif operation_type == "0":
            work_cycle = 1
            register_cycle = 0