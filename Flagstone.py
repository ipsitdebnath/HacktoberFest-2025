n,m,a=map(int,input().split())

q=n%a
w=m%a
if q==0:
    e = n//a
if q!=0:
    e=(n//a)+1

if w==0:
    y=m//a
if w!=0:
    y=(m//a)+1

print(e*y)
