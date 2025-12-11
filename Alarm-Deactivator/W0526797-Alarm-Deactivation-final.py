import os

def convert_ascii_to_number(password_str):
    if password_str.isdigit() and len(password_str) == 5:
        return int(password_str)
    else:
        return None
    
def load_password_list(filename="passwords.txt"):
    passwords = []
    path = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(path, filename)
    try:
        with open(filepath, "r") as file:
            for line in file:
                line = line.strip()
                clean = ''.join(ch for ch in line if ch.isdigit())
                if len(clean) == 5 and clean.isdigit():
                    passwords.append(int(clean))
    except FileNotFoundError:
        return []
    return passwords

def main():
    alarm_status = "On"
    alarm_activated_status = "On"
    password_attempts = 3

    print("\nAlarm System Starting...")
    print("Enter your 5-digit password.")

    while password_attempts > 0:

        raw_password = input("Password: ")

        password_number = convert_ascii_to_number(raw_password)

        if password_number is None:
            print("\nInvalid Password")
            password_attempts -= 1
        else:
            password_list = load_password_list()

            if not password_list:
                print("\nNo passwords found — cannot validate. Exiting.")
                return
            else:
                password_match = False
                for p in password_list:
                    if password_number == p:
                        password_match = True
                        break

                if password_match:
                    print("\nPassword Match!")
                    alarm_status = "Off"
                    alarm_activated_status = "Off"
                    break
                else:
                    print("\nInvalid Password")
                    password_attempts -= 1

        if password_attempts > 0:
            print(f"Attempts remaining: {password_attempts}") 
        else:
            print("Alarm Active – Too Many Incorrect Attempts")
            alarm_status = "ON"
            alarm_activated_status = "Alarm Activated"

    print("\n--- Alarm Status ---")
    print("Alarm Status:", alarm_status)
    print("Activation Status:", alarm_activated_status)


if __name__ == "__main__":
    main()
