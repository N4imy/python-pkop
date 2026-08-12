from connectfile import Connection
from constants import *

connection = Connection()
connection.connect_to_Server("SSHYB2045PI")

tag_volume = "RFCC_3608_V"
tag_density = "RFCC_3608_D"

def equation(start_d, end_d, usr):
    mass_s = connection.recorded_value(tag_volume, start_d) * connection.recorded_value(tag_density, start_d)
    mass_e = connection.recorded_value(tag_volume, end_d) * connection.recorded_value(tag_density, end_d)

    res = mass_e - mass_s
    data_list = [start_d, end_d, mass_s, mass_e, res, usr]

    print(operand.format(start_d, mass_s, end_d, mass_e, res, usr))
    return data_list