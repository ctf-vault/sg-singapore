from os import urandom
from Crypto.Cipher import AES
from Crypto.Hash import SHA256
from Crypto.Util.Padding import pad
from Crypto.Util.number import isPrime
from sage.all import *

proof.all = False

def get_point(E):
    a = int(input(">> "))
    b = int(input(">> "))
    c = int(input(">> "))
    d = int(input(">> "))
    return E(a * i + b, c * i + d)

FLAG = b"LNC25{?????????????????????????????????}"
print("[Alice] Hold on a sec, generating our values...")

ea, eb = 253, 1
ec = ea // 2 + 8
while not isPrime(2**ea * 3**eb - 1):
    eb += 1

p = 2**ea * 3**eb - 1
F = GF(p**2, modulus=[1,0,1], names='i')
(i,) = F.gens()

E0 = EllipticCurve(F, [0, 1])
P2, Q2 = E0.torsion_basis(2**ea)
P3, Q3 = E0.torsion_basis(3**eb)
print(f"[P2] {tuple(P2)[:2]}")
print(f"[Q2] {tuple(Q2)[:2]}")
print(f"[P3] {tuple(P3)[:2]}")
print(f"[Q3] {tuple(Q3)[:2]}")

def alice_keygen():
    m, n = randint(2, 2**ec) * 2 + 1, randint(2, 2**ec) * 2
    A_s =  m * P2 + n * Q2
    phiA = E0.isogeny(A_s, algorithm="factored")
    EA = phiA.codomain()
    A_P3 = phiA(P3)
    A_Q3 = phiA(Q3)
    return (m, n, phiA), (EA, A_P3, A_Q3)

def alice_shared_key(priv, EB, B_P2, B_Q2):
    m, n = priv[:2]
    R = m * B_P2 + n * B_Q2
    phi = EB.isogeny(R, algorithm="factored")
    return phi.codomain().j_invariant()

def encrypt_msg(secret, msg):
    key = SHA256.new(data=str(secret).encode()).digest()[:128]
    iv = urandom(16)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    ct = cipher.encrypt(pad(msg, 16))
    return iv.hex(), ct.hex()

priv, pub = alice_keygen()
EA, A_P3, A_Q3 = pub
flag_enc = encrypt_msg(priv[0] + priv[1], FLAG) 
print("[Alice] Okay! My key generation is done! Sending my public values over!")
print(f"[EA] {EA.ainvs()[3:]}")
print(f"[A_P3] {tuple(A_P3)[:2]}")
print(f"[A_Q3] {tuple(A_Q3)[:2]}")
print(f"[enc] {flag_enc}")
print("[Alice] Now let me teach you how to do SIDH!")

while True:
    print("[Alice] Let me generate the parameters for you.")
    b = randint(1, 3**eb-1)
    B_s = P3 + b * Q3
    phiB = E0.isogeny(B_s, algorithm="factored")
    EB = phiB.codomain()
    print(f"[Alice] Here's your curve, {EB.ainvs()[3:]}")
    print("[Alice] Now send me P2 and Q2 in EB!")
    B_P2 = get_point(EB)
    B_Q2 = get_point(EB)
    shared = alice_shared_key(priv, EB, B_P2, B_Q2)
    test_ct = encrypt_msg(shared, b"testing123")
    print(f"[enc] {test_ct}")
    print("[Alice] Compute your shared key, and decrypt the above!")
    
    print("[Alice] Would you like to try again?")
    s = str(input(">> "))
    if s == "n":
        break