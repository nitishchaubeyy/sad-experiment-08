# password_cracker.py
import itertools
import string
import time

def dictionary_attack(password, wordlist_file):
    """
    Attempts to crack a password using a list of words from a file.
    """
    print("--- Starting Dictionary Attack ---")
    start_time = time.time()
    
    with open(wordlist_file, 'r') as f:
        for i, line in enumerate(f):
            word = line.strip()
            print(f"Attempt #{i+1}: Trying '{word}'...")
            if word == password:
                end_time = time.time()
                print(f"\n✅ Password FOUND: '{word}'")
                print(f"It took {end_time - start_time:.4f} seconds.")
                return True
                
    end_time = time.time()
    print("\n❌ Password NOT FOUND in the wordlist.")
    print(f"Attack took {end_time - start_time:.4f} seconds.")
    return False

def brute_force_attack(password):
    """
    Attempts to crack a password by trying all possible combinations.
    For this demo, we'll only try 3-character lowercase passwords to make it fast.
    """
    print("\n--- Starting Brute-Force Attack (up to 3 lowercase letters) ---")
    start_time = time.time()
    chars = string.ascii_lowercase
    attempts = 0
    
    # This will generate all combinations of 3 letters (aaa, aab, aac, ...)
    for guess in itertools.product(chars, repeat=3):
        attempts += 1
        guess_str = "".join(guess)
        print(f"Attempt #{attempts}: Trying '{guess_str}'...", end='\r')
        
        if guess_str == password:
            end_time = time.time()
            print(f"\n\n✅ Password FOUND: '{guess_str}'")
            print(f"It took {attempts} attempts.")
            print(f"It took {end_time - start_time:.4f} seconds.")
            return True
            
    end_time = time.time()
    print("\n\n❌ Password NOT FOUND (it's either not 3 letters or not lowercase).")
    print(f"Attack took {end_time - start_time:.4f} seconds.")
    return False


if __name__ == "__main__":
    # The password our "hacker" is trying to guess.
    TARGET_PASSWORD = 'sun'
    
    print(f"Target password is: '{TARGET_PASSWORD}'\n")
    
    # Run the dictionary attack first.
    dictionary_attack(TARGET_PASSWORD, 'wordlist.txt')
    
    # Run the brute-force attack.
    brute_force_attack(TARGET_PASSWORD)