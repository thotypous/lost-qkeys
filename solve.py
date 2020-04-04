from Crypto.Util.number import long_to_bytes, bytes_to_long

def encode(m):
    return '{:0{}x}'.format(m, nbytes)

def decode(m):
    return '{:0{}b}'.format(int(m, 16), nbits)[-nbits:]

#send(0)
#res = read()
res = input('res = ')
res = res.split(', ')

nbytes = (max([len(e) for e in res])-1)//2 + 1
nbits = nbytes*8
print(nbytes, nbits)

r = ['{:0{}b}'.format(int(s, 16), nbits) for s in res]

out = ['0']*len(r[0])
for entry in r[1:]:
    for i,(a,b) in enumerate(zip(r[0],entry)):
        if a!=b:
            out[i] = '1'

new_key = encode(int(''.join(out)[::-1],2))
print('new_key\n\n')
print(new_key)
#send(new_key)
#flag = read()
flag = input('flag = ')
print(decode(flag))
print(int(decode(flag),2))
print(flag)
print(long_to_bytes(int(decode(flag)[::-1],2)))
