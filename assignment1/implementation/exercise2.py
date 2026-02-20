import sys
sys.path.insert(0, 'functions')
from hash0 import xor32_hash

target = "17121503" # "joseizar" hash
target_int = int(target, 16)

byte0 = (target_int >> 0) & 0xFF
byte1 = (target_int >> 8) & 0xFF
byte2 = (target_int >> 16) & 0xFF
byte3 = (target_int >> 24) & 0xFF

first_half = "test"
s = [ord(c) for c in first_half]

s4 = s[0] ^ byte0
s5 = s[1] ^ byte1
s6 = s[2] ^ byte2
s7 = s[3] ^ byte3

second_half = chr(s4) + chr(s5) + chr(s6) + chr(s7)
result = first_half + second_half

computed = xor32_hash(result)

print(f"Target hash: {target}")
print(f"Found string: '{result}'")
print(f"Computed hash: {computed}")
print(f"Match: {computed == target}")

with open('submissions/exercise02.txt', 'w') as f:
    f.write(result)
