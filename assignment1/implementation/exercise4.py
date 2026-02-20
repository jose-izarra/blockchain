import hashlib
import time

def sha256_hash(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()

def find_pow(prefix_hex, start_with="bitcoin"):
    attempts = 0
    counter = 0

    print(f"Searching for hash starting with 0x{prefix_hex}")

    while True:
        candidate = f"{start_with}{counter}"
        hash_hex = sha256_hash(candidate)
        attempts += 1
        counter += 1

        if hash_hex.startswith(prefix_hex):
            print(f"Found after {attempts:,} attempts: {candidate}")
            print(f"Hash: {hash_hex}")
            return candidate

        if attempts % 100000 == 0:
            print(f"  {attempts:,} attempts...")

results = []

start_time = time.time()
result1 = find_pow("cafe", "bitcoin")
results.append(result1)

result2 = find_pow("faded", "bitcoin")
results.append(result2)

result3 = find_pow("decade", "bitcoin")
results.append(result3)

end_time = time.time()
print(f"Time taken: {end_time - start_time:.2f} seconds")

print("\nVerification:")
for i, result in enumerate(results, 1):
    hash_hex = sha256_hash(result)
    print(f"{i}. {result} -> {hash_hex}")

with open('submissions/exercise04.txt', 'w') as f:
    f.write(','.join(results))
