"""
While loop getting user input for choosing to enter password as well as displaying finished password(s)

Parameters: None

Return: None

"""

def main():
    passwordList = []
    while True:
        print("A valid password has 8 - 12 characters and contains 1 number.")
        play = input("Enter YES to continue. Enter NO to exit. ")
        if (play.upper() == "NO"):
            break
        elif (play.upper() == "YES"):
            password = length()
            passwordList.append(password)
            print(f"Your valid password is {password}")
            print(f"Your list of passwords is {passwordList}")
        else:
            print("Please try again. ")

"""
While loop getting user's chosen password

Parameters: None

Return: Valid password inputted by user

"""

def length():
    while True:
        password = input("Please enter your password. ")
        count = 0
        for i in range (0, len(password)):
            if password[i].isnumeric():
                count+=1
        if count == 0:
            print("Please try again (no number(s) detected).")
        elif len(password) < 8 or len (password) > 12:
            print("Please try again (invalid length or characters).")
        else:        
            return password

# Start of program      
main()
