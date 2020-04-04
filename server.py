import os
from Crypto.Util.number import bytes_to_long
import random


def encode(m):
    return '{:0{}x}'.format(m, nbytes)


def decode(m):
    return '{:0{}b}'.format(int(m, 16), nbits)[-nbits:]

flag = b'_#__CTF-BR{_to0_m4ny_Info_LeakS_4_A_0n3_t1M3_p4d_}__'
nbits = 8*len(flag)
nbytes = len(flag)
num_shots = 16
expanded_flag = decode(encode(bytes_to_long(flag)))

nbits = 2
nbytes = 1
flag = b'\x02'
expanded_flag = decode(encode(bytes_to_long(flag)))

# In each connection
key = decode(encode(bytes_to_long(os.urandom(nbytes))))

for _ in range(2):
    pwd = input('passwd:\n')
    expanded_pwd = decode(pwd)
    res = set()
    for _ in range(num_shots):
        shot = ''
        for k, p, f in zip(key, expanded_pwd, expanded_flag):
            if k==p:
                # noise ?
                shot += f
            else:
                shot += '1' if random.randint(0, 1) else '0'
        res.add(shot[::-1]) # bit zero fica na direita

    res = [encode(int(s,2)) for s in res]
    print(', '.join(res))

