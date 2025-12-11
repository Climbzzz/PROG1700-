def convert_ascii_to_number(password_str):
    if password_str.isdigit() and len(password_str) == 5:
        return int(password_str)
    else:
        return None

def load_password_list(filename="passwords.txt"):
    passwords = []
    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if line.isdigit():
                    passwords.append(int(line))
    except FileNotFoundError:
        print("Password list file not found!")
    return passwords

def main():

    alarm_status = "On"
    alarm_activated_status = "On"
    password_attempts = 3

    print("Alarm System Starting...")
    print("Enter your 5-digit password.")

    while True:

        raw_password = input("Password: ")

        password_number = convert_ascii_to_number(raw_password)

        if password_number is None:
            print("Invalid Password Format")
            password_attempts -= 1
        else:
            if password_attempts > 0:

                password_list = load_password_list()

                password_match = False
                for p in password_list:
                    if password_number == p:
                        password_match = True
                        break

                if password_match:
                    print("Password Match!")
                    alarm_status = "Off"
                    alarm_activated_status = "Off"
                    break
                else:
                    print(" Incorrect Password")
                    password_attempts -= 1
            else:
                print("No attempts remaining. Alarm Activated.")
                break

        if password_attempts > 0:
            print(f"Attempts remaining: {password_attempts}")
        else:
            print("Alarm Active – Too Many Incorrect Attempts")
            break

    print("\n--- Final Alarm Status ---")
    print("Alarm Status:", alarm_status)
    print("Activation Status:", alarm_activated_status)
    print("--------------------------")


# Run program
main()