import subprocess
import re
import ast
from tkinter import Tk
from tkinter.filedialog import askopenfilename

# 隱藏主視窗
Tk().withdraw()

# 選擇圖片
image_path = askopenfilename(title="選擇圖片", filetypes=[("圖片檔案", "*.png;*.jpg;*.jpeg;*.bmp")])

if not image_path:
    print("未選擇圖片，程式結束。")
    exit()

# PaddleOCR CLI 命令
cmd = [
    "paddleocr", "ocr",
    "-i", image_path,
    "--lang", "ch"
]

# 執行 CLI
result = subprocess.run(cmd, capture_output=True, text=True)
text_output = result.stdout + "\n" + result.stderr

# 用正則抓出 rec_texts 裡的 list 字串
matches = re.findall(r"rec_texts': (\[.*?\])", text_output)

# 將抓到的字串轉成真正的 list
plates = []
for match in matches:
    try:
        texts = ast.literal_eval(match)  # 安全轉 list
        # 篩選只保留含 '-'
        for t in texts:
            if '-' in t:
                plates.append(t)
    except:
        continue

# 印出結果
if plates:
    print("辨識文字（含 '-'）：")
    for plate in plates:
        print(plate)
else:
    print("未抓到含 '-' 的文字。")
