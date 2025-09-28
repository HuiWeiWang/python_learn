# Python：列表推导、装饰器、`__call__`、上下文管理器
# 1、列表推导
#[表达式 for 变量 in 可迭代对象 if 条件]

#示例 1：基础用法（平方列表）
# list = [i**2 for i in range(5)]
# print(list)

#示例 2：带条件过滤（偶数的平方）
# list = [i**2 for i in range(10) if i % 2 == 0]
# print(list)

#示例 3：字符串处理（提取大写字母）
# text = "Hello World"
# list = [char for char in text if char.isupper()]
# print(list)

#示例 4：嵌套循环（笛卡尔积）
# pair = [(x,y) for x in [1,2,3] for y in ['a','b','c']]
# print(pair)

# cal = [x*y for x in [1,2,3] for y in ['a','b','c']]
# print(cal)

# 示例 5：处理字符串列表（去空格 + 转小写）
# words = ["  Apple ", "Banana", "  Cherry  "]
# clean = [word.strip().lower() for word in words]
# print(clean)

# 示例 6：替代 map() 和 filter()
# 使用 map 和 filter
# numbers = [1, 2, 3, 4, 5]
# fil = list(map(lambda y : y*2, filter(lambda x : x % 2 == 0,numbers)))
# print(fil)
# dob = [x*2 for x in numbers if x % 2 == 0]
# print(dob)

# 生成式表达式
# gen = (x**2 for x in range(1000000))  # 惰性计算，节省内存
# print(next(gen))
# print(next(gen))
# print(next(gen))

# 生成 [1, 3, 5, 7, 9]（奇数）

# res = [x for x in range(10) if x % 2 != 0]
# print(res)

#从 ['cat', 'dog', 'bird'] 提取长度大于3的单词
# list = ['cat', 'dog', 'bird']
# list1 = [x for x in list if len(x) > 3]
# print(list1)

#将 [['a', 'b'], ['c', 'd']] 展平为 ['a', 'b', 'c', 'd']
# res = [item for sublist in [['a', 'b'], ['c', 'd']] for item in sublist]
# print(res)