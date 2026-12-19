from Crypto.Util.number import getPrime, bytes_to_long, long_to_bytes
from secret import FLAG
import os, random
from hashlib import sha256
from base64 import b64encode

FLAG = bytes_to_long(FLAG.encode('utf-8'))
shares = 300
modulus = getPrime(512)
coeffs = [FLAG] + [bytes_to_long(os.urandom(shares)) for _ in range(shares-1)]

p = getPrime(256)
q = getPrime(256)
N = p*q
d = pow(0x10001, -1, (p-1)*(q-1))

def f(x):
    z = 0
    assert x != 0
    for i in range(shares):
        z += (coeffs[i] * (x-1)**i) % modulus
    return z % modulus

def uuid(x):
    assert 1 < int(x, 16) < N
    return pow(d, int(x, 16), N)

print(f'{N = }')
for i in range(3):
    try:
        opt = input('(1) get your share, or (2) get a random person\'s uuid...> ')
        if opt=='1':
            user_inp = input('insert your uuid > ')
            val = f(uuid(user_inp))
            print(f'{val = }')
            exit()
        elif opt=='2':
            username = sha256(os.urandom(32)).hexdigest()
            calculated_uuid = uuid(username)
            print(f'{calculated_uuid = }')
            print(f'{username = }')
    except Exception as e:
        print(e)
        exit()