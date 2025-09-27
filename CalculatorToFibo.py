def Fibonacci(n):
    f=[1,1]
    while f[-1]<n:
        f.append(f[-1]+f[-2])
    return f[::-1]

def Calc(f,n):
    m=[]
    for i in range(len(f)-1):
        if f[i]<=n:
            n=n-f[i]
            m.append('1')
        else:
            m.append('0')
    m=''.join(m)
    m=m.lstrip('0')
    return m

a=int(input())
#print(Fibonacci(a))
print(Calc(Fibonacci(a),a))

