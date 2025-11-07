import jieba

text = '小明毕业于北京大学计算机系'

word_generator = jieba.cut(text)

for word in word_generator:
    print(word)

#1、不传参默认精确模式
word_list = jieba.lcut(text)
print(word_list)

#2、全模式

word_list1 = jieba.lcut(text,cut_all=True)
print(word_list1)
