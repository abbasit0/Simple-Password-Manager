def display():
    print("What do you want to do?")
    print("1.  Add a password\n2.  View Passwords \n")
    global to_ask
    to_ask = input("1 for add, 2 for view and q for quit program.\n").lower()

def add():
    app_name = input("Enter the name of the web or app you wanna save password: ")
    username = input("Enter username: ")
    pwd = input("Enter password: ")
    with open("Password.txt", "a") as f:
        f.write('App/Web name  = ' + app_name + '\n' + 'Username = ' + username + '\n' + 'Password = ' + pwd + '\n')

def view():
    try:
        with open("Password.txt", "r") as f:
            lines = f.readlines()
            if lines:
                for line in lines:
                    print(line.strip())
            else:
                print("There are no passwords in the file\n")
    except FileNotFoundError:
        print("There are no passwords in the file\n")

def main():
    while True:
        display()
        if to_ask == 'q':
            break
        elif to_ask == '1':
            add()
        elif to_ask == '2':
            view()
        else:
            print("Enter a valid number")

if __name__ == "__main__":
    main()
