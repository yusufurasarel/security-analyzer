# Presudocode
# This is the so-called code logic of this field.
# It saves every analysis result to a file.
# This is very important in real systems.

# FUNCTION log_result(user_input, issues_list)
# GET current date and time
# OPEN file "log.txt" in append mode
# WRITE:
# timestamp + user_input + issues_list
# CLOSE file
# END FUNCTION
from datetime import datetime


def log_result(user_input, issues):
    with open("log.txt", "a") as file:
        file.write(
            f"{datetime.now()} | INPUT: {user_input} | ISSUES: {issues}\n")
