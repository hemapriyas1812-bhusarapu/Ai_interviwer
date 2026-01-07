import os
from dotenv import load_dotenv

def check_api_connection():
    # load the.env file 
    load_dotenv()

    # Key is taken from the Environment variable 
    my_key = os.getenv("GROQ_API_KEY")

    print("-" * 30)
    if my_key:
        print(" Success: API Key loaded from .env file!")
        # shows only starting 5 charectors in the key (for Security)
        print(f"Key Preview: {my_key[:8]}********") 
    else:
        print(" Error: API Key does not match!")
        print("Tip: Make sure the file name '.env' is correct and it's in the right folder.")
    print("-" * 30)

if __name__ == "__main__":
    check_api_connection()
    