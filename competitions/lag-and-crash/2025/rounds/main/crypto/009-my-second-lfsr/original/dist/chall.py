#!/usr/bin/python
from hashlib import sha3_512
from secret import TAPS, BLK_SZ, flag
assert sha3_512(flag).digest() == b'4=\xed\xe6\xc8\xa9msC\xed/\xc2a\x179b\xb5\xf7g\x98\xb5\xeb\xc3J\x9f`\xb4a\xa4z\x1e7`\xd6\xf0\xaa\xae!\xa7\x8e\x00\xb2\x9f\xca\xe5\xcd\x96[\xa0\xbd\x96\xc7\x9d\x04A\x9a\xee|\x8d\xe1\xdf\xae!\xfe'

class LFSR:
    def __init__(self, seed):
        self.taps = TAPS
        self.state = [int(i) for i in format(seed, f"0{BLK_SZ}b")]
        for i in range(1337):
            self.next()

    def next(self):
        x = self.state[0]
        for i in self.taps:
            x ^= self.state[i]
        res = self.state[0]
        self.state = self.state[1:] + [x]
        return res
    
    def rand(self):
        res = int(''.join(str(i) for i in self.state), 2)
        for i in range(BLK_SZ):
            self.next()
        return res

    def encrypt(self, msg):
        msg_sz = BLK_SZ // 8
        ciphertext = b""
        for i in range(0, len(msg), msg_sz):
            pt = int.from_bytes(msg[i:i+msg_sz], "big")
            xk = self.rand() ^ (1 << BLK_SZ) - 1
            ciphertext += (pt ^ xk).to_bytes(8, "big")
        return ciphertext.hex()


def main():
    while True:
        s = int(input("What's your favourite number?\n>> ")) % 2**BLK_SZ
        if not s:
            print("Goodbye!")
            break
        print("Ooo okay! My favourite hexstring is", LFSR(s).encrypt(flag))


if __name__ == "__main__":
    main()