NMK=list(map(int,input("輸入NMK:").split()))
N , M , K = NMK[0] , NMK[1] , NMK[2]
N人串列 = []
for i in range(N): N人串列.append(i+1)
for k in range (K-1):
    for j in range(M):
        N人串列.append(N人串列[0])
        del N人串列[0]
    del N人串列[-1]
print(N人串列[0])