t=int(input())
for i in range(t):
    n=int(input())
    a=[]
    i = 1
    j = 1 
    while (i**2)<=n: 
        a.append(i**2)
        i+=1
    while (j**3)<=n:
        a.append(j**3)
        j+=1   
    b=list(set(a))
    print (len(b))