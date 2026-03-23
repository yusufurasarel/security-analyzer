# START PROGRAM

# DISPLAY "Security Analyzer V2"
# PROMPT user to enter input
# STORE input in user_input
# CALL analyze_input(user_input)
# STORE result in issues_list

# DISPLAY "Result"
# IF issues_list is not empty THEN
# DISPLAY "Dangerous content detected"
# DISPLAY all items in issues_list
# ELSE
# DISPLAY "Content looks safe"
# END IF
# CALL log_result(user_input, issues_list)
# END PROGRAM


from analyzer import analyze_input
from logger import log_result


def main():
    print("=== Security Analyzer V2 ===")

    # get input from the user
    user_input = input("Talk to me: ")

    # analyze from user
    result = analyze_input(user_input)

    print("\n--- Result ---")

    if result:
        print("⚠️ Dangerous content detected!")
        print("Detected issues:", ", ".join(result))
    else:
        print("✅ Content looks safe.")

    # log Record
    log_result(user_input, result)


if __name__ == "__main__":
    main()
