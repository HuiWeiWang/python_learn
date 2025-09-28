#生成器
#1、两种生成方式

# 语法：(表达式 for 变量 in 可迭代对象 if 条件)
# gen = (x**2 for x in range(5))
# print(gen)  # <generator object <genexpr> at 0x...>

# 使用 next() 获取值
# print(next(gen))  # 0
# print(next(gen))  # 1
# print(next(gen))  # 4

# 或用 for 循环遍历
# for value in gen:
#     print(value)  # 9, 16（前面已取走0,1,4）

#2、生成器函数
# def my_generator():
#     yield 1
#     yield 2
#     yield "Hello"
#     yield [3, 4]
#
# gen = my_generator()
# print(next(gen))  # 1
# print(next(gen))  # 2
# for item in gen:
#     print(item)   # Hello, [3, 4]

#生成器的核心特性

# 1. 惰性求值（Lazy Evaluation）
# 只在需要时计算下一个值，节省内存。

# import time
#
# def slow_generator():
#     for i in range(3):
#         time.sleep(2)
#         yield f"Item {i}"
#
# gen = slow_generator()
# print("Generator created")  # 立即打印
# print(next(gen))  # 等待1秒后输出 "Item 0"
# print(next(gen))  # 再等1秒输出 "Item 1"

# 2. 状态保持
# 生成器会记住上次执行的位置和局部变量。

# def counter():
#     count = 0
#     while True:
#         yield count
#         count += 1  # 下次从这里继续
#
# c = counter()
# print(next(c))  # 0
# print(next(c))  # 1
# print(next(c))  # 2

# 3. 无限序列
# 可以生成无限数据流（如斐波那契数列）：

# def fibonacci():
#     a, b = 0, 1
#     while True:
#         yield a
#         a, b = b, a + b
#
# fib = fibonacci()
# for _ in range(10):
#     print(next(fib), end=' ')  # 0 1 1 2 3 5 8 13 21 34


#  实际应用场景
# 1. 处理大文件（逐行读取）

# def read_large_file(filename):
#     with open(filename, 'r') as f:
#         for line in f:
#             yield line.strip()
#
# # 每次只加载一行，内存友好
# for line in read_large_file('huge_log.txt'):
#     if 'ERROR' in line:
#         print(line)

#2. 数据管道（Pipeline）

# def numbers():
#     for i in range(1000):
#         yield i
#
# def even_filter(gen):
#     for x in gen:
#         if x % 2 == 0:
#             yield x
#
# def square_mapper(gen):
#     for x in gen:
#         yield x ** 2
#
# # 构建数据流
# pipeline = square_mapper(even_filter(numbers()))
# for result in pipeline:
#     print(result)
#     if result > 100:
#         break  # 可以随时中断

