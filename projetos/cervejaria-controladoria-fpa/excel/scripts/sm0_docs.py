import random
def cnpj_dv(base12):
    w1=[5,4,3,2,9,8,7,6,5,4,3,2]; w2=[6]+w1
    s=sum(int(d)*w for d,w in zip(base12,w1)); r=s%11; d1=0 if r<2 else 11-r
    b=base12+str(d1); s=sum(int(d)*w for d,w in zip(b,w2)); r=s%11; d2=0 if r<2 else 11-r
    return base12+str(d1)+str(d2)
def ie_sp(base8, seq3):
    w=[1,3,4,5,6,7,8,10]; d1=sum(int(a)*b for a,b in zip(base8,w))%11%10
    s=base8+str(d1)+seq3; w2=[3,2,10,9,8,7,6,5,4,3,2]; d2=sum(int(a)*b for a,b in zip(s,w2))%11%10
    return s+str(d2)
random.seed(42)
r1=str(random.randint(10**7,10**8-1)); r2=str(random.randint(10**7,10**8-1))


