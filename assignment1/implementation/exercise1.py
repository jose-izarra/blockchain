import sys
sys.path.insert(0, 'functions')
from hash0 import xor32_hash

string1 = "joseizar"

s2_chars = list(string1)
s2_chars[0] = chr(ord(s2_chars[0]) ^ 0x01)
s2_chars[4] = chr(ord(s2_chars[4]) ^ 0x01)
string2 = ''.join(s2_chars)

hash1 = xor32_hash(string1)
hash2 = xor32_hash(string2)

print(f"String 1: {string1}")
print(f"String 2: {string2}")
print(f"Hash 1:   {hash1}")
print(f"Hash 2:   {hash2}")

with open('submissions/exercise01.txt', 'w') as f:
    f.write(f"{string1},{string2}")
