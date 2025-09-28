import time


# 定义装饰器
def calculate_time(func):
    def wrapper(*args, **kwargs):
        # 在原函数执行前添加功能
        start_time = time.time()

        # 执行原函数
        result = func(*args, **kwargs)

        # 在原函数执行后添加功能
        end_time = time.time()
        print(f"函数 {func.__name__} 执行时间: {end_time - start_time:.4f} 秒")

        return result

    return wrapper


# 使用装饰器
@calculate_time
def add(a, b):
    time.sleep(0.5)  # 模拟耗时操作
    return a + b


@calculate_time
def multiply(a, b):
    time.sleep(0.3)  # 模拟耗时操作
    return a * b


# 调用函数
print(add(3, 5))
print(multiply(4, 6))
