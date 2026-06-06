import pygame
import sys
import random
import tkinter as tk
from tkinter import messagebox

pygame.init()

螢幕=pygame.display.set_mode((900,600))
pygame.display.set_caption("打磚塊遊戲")

黑色=(0,0,0)
白色=(255,255,255)
磚塊色=(205,97,48)
粉色=(253,53,158)
綠色=(0,225,0)
黃色=(255,255,0)
藍色=(41,226,243)
紅色=(225,0,0)

球位置=[400,300]
球速度=[(random.uniform(-4,4)),3]
球半徑=10

擋板位置=[350,585]
擋板尺寸=[100,10]
擋板速度=0

磚塊行數=5
磚塊列數=10
磚塊寬度=75
磚塊高度=20
磚塊列表=[]

for 行 in range(磚塊行數):
    for 列 in range(磚塊列數):
        磚塊列表.append(pygame.Rect(列*(磚塊寬度+10)+35,行*(磚塊高度+10)+50,磚塊寬度,磚塊高度))

遊戲進行中=True
重新開始遊戲=False
打掉磚塊數=0
顯示字體=pygame.font.SysFont("Microsoft JhengHei",30)
結算字體=pygame.font.SysFont("Microsoft JhengHei",48)

def game_over_prompt():
    root=tk.Tk()
    root.withdraw()
    result=messagebox.askyesno("遊戲結束",f"你想重新開始遊戲嗎？\n打掉磚塊數: {打掉磚塊數}")
    root.destroy()
    if result:
        return True
    else:
        pygame.quit()
        sys.exit()

def reset_game():
    global 球位置,球速度,擋板位置,擋板速度,磚塊列表,打掉磚塊數,重新開始遊戲
    球位置=[400,300]
    球速度=[(random.uniform(-4,4)),3]
    擋板位置=[350,585]
    擋板速度=0
    磚塊列表=[]
    for 行 in range(磚塊行數):
        for 列 in range(磚塊列數):
            磚塊列表.append(pygame.Rect(列*(磚塊寬度+10)+35,行*(磚塊高度+10)+50,磚塊寬度,磚塊高度))
    打掉磚塊數=0
    重新開始遊戲=False

while 遊戲進行中:

    for 事件 in pygame.event.get():
        if 事件.type==pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif 事件.type==pygame.KEYDOWN:
            if 事件.key==pygame.K_LEFT:
                擋板速度=-7
            elif 事件.key==pygame.K_RIGHT:
                擋板速度=7
            elif 事件.key==pygame.K_r:
                重新開始遊戲=True
            elif 事件.key==pygame.K_q:
                pygame.quit()
                sys.exit()
        elif 事件.type==pygame.KEYUP:
            if 事件.key==pygame.K_LEFT or 事件.key==pygame.K_RIGHT:
                擋板速度=0

    if 重新開始遊戲:
        reset_game()

    擋板位置[0]+=擋板速度
    if 擋板位置[0]<0:
        擋板位置[0]=0
    elif 擋板位置[0]>900-擋板尺寸[0]:
        擋板位置[0]=900-擋板尺寸[0]

    球位置[0]+=球速度[0]
    球位置[1]+=球速度[1]

    if 球位置[0]<=球半徑 or 球位置[0]>=900-球半徑:
        球速度[0]=-球速度[0]
    if 球位置[1]<=球半徑:
        球速度[1]=-球速度[1]
    elif 球位置[1]>=600-球半徑:
        打掉磚塊數=50-len(磚塊列表)
        if game_over_prompt():
            重新開始遊戲=True
        else:
            break

    擋板框框=pygame.Rect(擋板位置[0],擋板位置[1],擋板尺寸[0],擋板尺寸[1])
    球框框=pygame.Rect(球位置[0]-球半徑,球位置[1]-球半徑,球半徑*2,球半徑*2)
    if 擋板框框.colliderect(球框框):
        球速度[1]=-球速度[1]

    for 磚塊 in 磚塊列表[:]:
        if 球框框.colliderect(磚塊):
            磚塊列表.remove(磚塊)
            球速度[1]=-球速度[1]
            打掉磚塊數+=1
            break

    螢幕.fill(藍色)

    for 磚塊 in 磚塊列表:
        pygame.draw.rect(螢幕,磚塊色,磚塊)

    pygame.draw.rect(螢幕,綠色,擋板框框)

    pygame.draw.circle(螢幕,黃色,球位置,球半徑)

    磚塊數文字=顯示字體.render(f"打掉磚塊數:{打掉磚塊數}",True,黑色)
    螢幕.blit(磚塊數文字,(螢幕.get_width()-200,0))

    pygame.display.flip()

    pygame.time.Clock().tick(60)

    if 打掉磚塊數==50:
        if game_over_prompt():
            重新開始遊戲=True
        else:
            pygame.quit()
            sys.exit()
