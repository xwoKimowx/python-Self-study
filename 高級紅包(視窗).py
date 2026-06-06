import tkinter as tk , random 

root=tk.Tk()
root.title("紅包")
root.geometry("600x600+650+200")

共有幾張 = tk.Label(root,
                  text='共有幾張?',
                  font=('Arial',18,'bold'),
                  fg='#000'
                  )
共有幾張.grid(row=0, column=0, padx=30, pady=30, sticky='w')

共有幾人 = tk.Label(root,
                  text='共有幾人?',
                  font=('Arial',18,'bold'),
                  fg='#000'
                  )
共有幾人.grid(row=1, column=0, padx=30, pady=1, sticky='w')



有幾張 = tk.Entry(root)
有幾張.grid(row=0, column=1, padx=30, pady=1, sticky='w')


有幾人 = tk.Entry(root)
有幾人.grid(row=1, column=1, padx=30, pady=1, sticky='w')


中框 = tk.Text(root,
             width=30,
             height=20)
中框.grid(row=2, column=0, columnspan=1, padx=10, pady=10, sticky='w')




def 確定():
    while True:
        幾張 = 有幾張.get()
        幾人 = 有幾人.get()
        
        if 幾張 != "" and 幾人 != "":
            if int(幾張) < int(幾人) or int(幾張) == int(幾人): 

                不夠分 = tk.Label(root,
                        text='不夠分',
                        font=('Arial',30,'bold'),
                        fg='#FF0000'
                        )
                不夠分.grid(row=1, column=2, padx=10, pady=1, sticky='w')
            else:
                break
    return int(幾張), int(幾人)




確認 = tk.Button(root,
                text='確認',
                font=('Arial',20,'bold'),
                padx=5,
                pady=5,
                activeforeground='#f00',
                command=確定
              )
確認.grid(row=0, column=2, padx=10, pady=1, sticky='w')


a = 0


def 抽紅包():
    global 幾張, 幾人,a
    if a==0:
        幾張, 幾人 = 確定()
    if a!=(幾人-1):
        最多=幾張-幾人+1
        領到=random.randint(1,最多)
        幾張=幾張-領到
        a+=1

        中框.insert('end', "你領到" + str(領到) + '\n')
    else:
        中框.insert('end', "最後剩" + str(幾張) +"張拿走" + '\n')





紅包 = tk.Button(root,
                text='抽紅包',
                font=('Arial',20,'bold'),
                padx=5,
                pady=5,
                activeforeground='#f00',
                command=抽紅包
              )
紅包.grid(row=3, column=0, padx=10, pady=1, sticky='w')

root.mainloop()

