import pygame
import sys

pygame.init()

網格寬度,網格高度 = 10,20  
格子大小 = 30  
視窗寬度 = 網格寬度 * 格子大小
視窗高度 = 網格高度 * 格子大小

灰色 = (128,128,128)  
白色 = (255,255,255)  

螢幕 = pygame.display.set_mode((視窗寬度+150,視窗高度))

def 畫網格():
    for i in range(0,視窗寬度,格子大小):
        for j in range(0,視窗高度,格子大小):
            方格 = pygame.Rect(i,j,格子大小,格子大小)
            pygame.draw.rect(螢幕,白色,方格,1) 

def 主程序():
    while True:
        for 事件 in pygame.event.get():
            if 事件.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        螢幕.fill(灰色)
        畫網格()

        pygame.display.flip()

if __name__ == "__main__":
    主程序()