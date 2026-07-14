import random
import string

def generate_password():
    print("=========================================")
    print("      Secure Password Generator          ")
    print("=========================================")
    
    # Accept user input for password length
    user_input = input("Enter the desired password length (minimum 4): ")
    
    if not user_input.strip().isdigit() or int(user_input) < 4:
        print("❌ Please enter a valid number greater than or equal to 4.")
        return

    length = int(user_input)
    
    # Pool of characters to choose from
    all_characters = string.ascii_letters + string.digits + string.punctuation
    
    # Build the password using a loop
    password = "".join(random.choice(all_characters) for _ in range(length))
    
    print(f"\n🔑 Generated Password: {password}")

if __name__ == "__main__":
    generate_password()