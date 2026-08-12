import time

from connectfile import Connection
from mailfile import send_mail
from constants import *
from configreader import get_config

Main_address = 'Aman.Kirgizbayev@petrokazakhstan.com'
All_address = 'Aman.Kirgizbayev@petrokazakhstan.com'
cycle_live = 0
taglist = get_config('configs.txt', 'tags')
for element in taglist:
    element.append(0)
i = 0
connection = Connection()

connection.connect_to_Server("SSHYB2045PI")

while cycle_live == 0:

    tag_name = taglist[i][0]
    max_value = taglist[i][1]
    min_value = taglist[i][2]
    spam_detection = taglist[i][3]
    current_value = connection.get_tag_snapshot(tag_name)

    if current_value > max_value:
        print(title_higher.format(tag_name, str(max_value), str(current_value)))
        if spam_detection == 0:
            send_mail(title_higher.format(tag_name, str(max_value), str(current_value)), Main_address, subj_higher.format(tag_name))
            print("Mail sent to one")
            taglist[i][3] = 1
        elif spam_detection == 1:
            send_mail(title_higher.format(tag_name, str(max_value), str(current_value)), All_address, subj_higher.format(tag_name))
            print("Mail sent to all")
            taglist[i][3] = 2

    elif current_value < min_value:
        print(title_lower.format(tag_name, str(max_value), str(current_value)))
        if spam_detection == 0:
            send_mail(title_lower.format(tag_name, str(max_value), str(current_value)), Main_address, subj_lower.format(tag_name))
            print("Mail sent to one")
            taglist[i][3] = 1
        elif spam_detection == 1:
            send_mail(title_lower.format(tag_name, str(max_value), str(current_value)), All_address, subj_lower.format(tag_name))
            print("Mail sent to all")
            taglist[i][3] = 2

    else:
        print("The value of", tag_name, "is in normal state:", current_value)
        taglist[i][3] = 0

    if i < len(taglist) - 1:
        i += 1
        time.sleep(3)
    else:
        i = 0
        print("\n")
        time.sleep(10)