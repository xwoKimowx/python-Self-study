輸入數=input("輸入任意數字(數量>=4)已 空白 分隔 : ")
去前空白=輸入數.strip()
分割後=去前空白.split(' ')
便數字=[int(數字) for 數字 in 分割後]
絕對值=[abs(數字) for 數字 in 便數字]
排序後=sorted(絕對值, reverse=True)
甲=1
for i in range(3):
    甲*=排序後[i]
print(甲)