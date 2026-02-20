import sys
import random
import string
import time
sys.path.insert(0, 'functions')
from hash1 import simple_hash

def generate_random_string(length=8):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

random.seed(42)

seen_hashes = {}
attempts = 0

start_time = time.time()
while True:
    candidate = generate_random_string()
    hash_val = simple_hash(candidate)
    attempts += 1

    if hash_val in seen_hashes:
        string1 = seen_hashes[hash_val]
        string2 = candidate

        print(f"Collision found after {attempts:,} attempts")
        print(f"String 1: {string1}")
        print(f"String 2: {string2}")
        print(f"Hash:     {hash_val}")

        with open('submissions/exercise03.txt', 'w') as f:
            f.write(f"{string1},{string2}")

        break

    seen_hashes[hash_val] = candidate

    if attempts % 10000 == 0:
        print(f"Attempts: {attempts:,}")

end_time = time.time()
print(f"Time taken: {end_time - start_time:.2f} seconds")
