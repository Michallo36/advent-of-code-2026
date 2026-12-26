from math import isqrt
seed = list("vnjqwtdb")
pas_start = 1683
pas_len = 16
#part 1

i = 0
while len(seed)<=pas_start+pas_len:
    step = seed[i:i+i+1]
    seed = [*seed,*step[::-1]]
    i+=1
print("".join(seed[pas_start-1:pas_start-1+pas_len]))
#part two
#maybe we can directly point what character is at k-th place??

seed = list("vnjqwtdb")
pas_start = 1683+100000000000000
pas_len = 16

def char_at(seed,k):
    n = len(seed)
    while k>=n:
        s = k - n #position of char in all added chars
        delta = 1 + 8*s
        x = (isqrt(delta)-1)//2 # block that char is in
        p = s - x*(x+1)//2 #position of char in found block
        k = 2*x - p #char from seed
    return seed[k]

print("".join(char_at(seed,i) for i in range(pas_start-1,pas_start-1+pas_len)))
    
    