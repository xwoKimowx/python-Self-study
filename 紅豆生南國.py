a="紅豆生南國，春來發幾枝？願君多採擷，此物最相思。"
b="春眠不覺曉，處處聞啼鳥。夜來風雨聲，花落知多少。"
a=set(a)
b=set(b)
c=a.intersection(b)
c.discard('，')
c.discard('。')
print(c)