def Fibonacci(s):
    if len(s)==1:
        return [int(s)]
    else:
        f=[1,1]
        for i in range(2,len(s)+1):
            f.append(f[i-1]+f[i-2])
        return f[1::][::-1]

def Calc(s,l):
    n=0
    for i,st in enumerate(s):
        n+=int(st)*l[i]
    return n

a=str(input())
print(Calc(a,Fibonacci(a)))
