a,b,c = map(int,input("輸入三個數值:").split())
if a != 0: a=1
if b != 0: b=1
d=0
if (a and b) == c:
    print("AND")
    d+=1
if (a or b) == c:
    print("OR")
    d+=1
if (a ^ b) == c:
    print("XOR")
    d+=1
if d == 0:
    print("IMPOSSIBLE")