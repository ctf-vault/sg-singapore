from hashlib import sha256
from random import getrandbits

class LFSR:
    def __init__(self, seed): # 48-bit integer
        self.taps = [2, 7, 11, 19, 26, 31, 47]
        self.state = [int(i) for i in format(seed, "048b")]

    def next(self):
        x = self.state[0]
        for i in self.taps:
            x ^= self.state[i]
        res = self.state[0]
        self.state = self.state[1:] + [x]
        return res

    def __str__(self):
        return str(self.state)
    
def encrypt(msg, secret):
    hsh = sha256(str(secret).encode()).digest()
    ct = []
    for i in range(len(msg)):
        ct.append(msg[i] ^ hsh[i % len(hsh)])
    return bytes(ct)

msg = b"LNC25{??????????????????????????????????????}"
secret = getrandbits(48)
lfsr = LFSR(secret)
for i in range(48):
    lfsr.next()
hint = [lfsr.next() for i in range(48)]
ciphertext = encrypt(msg, secret)

print("Ciphertext:", ciphertext.hex())
print("Hint:", hint)
"""
Ciphertext: 34b2d6602577030d84a268f8d11db4e12e23d4c9f9a207d5126c64b169c8fc7113cfe5064f7c02739ff343a09f
Hint: [1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1]
"""