# Password Strength Checker
import re

def check_password_strength(Password):
        if len(Password) < 8:
                return "Weak : Password must be at least 8 Character"
        
        if not any(char.isdigit() for char in Password):
                return "Weak: Password must contain a digit"
        
        if not any(char.isupper() for char in Password):
                return "Weak : Password must contain an uppercase letter"
        
        if not any(char.islower() for char in Password):
                return "Weak: Password must contain a lowercase letter"
        
        if not re.search(r'[!@#$%^&*(){}<>.?]',Password):
                return "Medium: Password must contain a special character"
        
        return "Strong:Your Password is Secured!"

def password_checker():
        print("Welcome to the password strength checker")

        while True:
                Password = input("Enter your password (or type 'exit' to quit):")

                if Password.lower() == 'exit':
                        print("Thank you For using this tool")
                        break
                result = check_password_strength(Password)
                print(result)

# Run the password checker tool
if __name__ == "__main__":
        password_checker()
                        


        


        

        

        

                
     