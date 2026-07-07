import math

# ---------- 运算函数 ----------
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("除数不能为0")
    return a / b

def power(a, b):
    return a ** b

def sqrt_num(a):
    if a < 0:
        raise ValueError("负数无法开平方")
    return math.sqrt(a)

# ---------- 文件操作函数 ----------
def save_history(record, file_name="calc_history.txt"):
    """追加保存单条计算记录到文件"""
    with open(file_name, "a", encoding="utf-8") as f:
        f.write(record + "\n")

def load_history(file_name="calc_history.txt"):
    """读取全部历史记录，文件不存在返回空列表"""
    try:
        with open(file_name, "r", encoding="utf-8") as f:
            return [line.strip() for line in f.readlines() if line.strip()]
    except FileNotFoundError:
        return []

# ---------- 主程序 ----------
def math_calculator():
    while True:
        print("\n===== 多功能数学计算器 =====")
        print("1. 加法运算")
        print("2. 减法运算")
        print("3. 乘法运算")
        print("4. 除法运算")
        print("5. 幂运算 (a的b次方)")
        print("6. 开平方运算")
        print("7. 查看计算历史")
        print("8. 退出计算器")
        choice = input("请输入选项(1-8): ")

        # 双数运算（加减乘除幂）
        if choice in ["1", "2", "3", "4", "5"]:
            try:
                num1 = float(input("请输入第一个数: "))
                num2 = float(input("请输入第二个数: "))
            except ValueError:
                print("❌ 输入错误：请输入有效数字")
                continue

            try:
                if choice == "1":
                    result = add(num1, num2)
                    expr = f"{num1} + {num2} = {result}"
                elif choice == "2":
                    result = subtract(num1, num2)
                    expr = f"{num1} - {num2} = {result}"
                elif choice == "3":
                    result = multiply(num1, num2)
                    expr = f"{num1} × {num2} = {result}"
                elif choice == "4":
                    result = divide(num1, num2)
                    expr = f"{num1} ÷ {num2} = {result}"
                else:
                    result = power(num1, num2)
                    expr = f"{num1} ^ {num2} = {result}"

                print(f"计算结果：{expr}")
                save_history(expr)
                print("✅ 已保存到历史记录")
            except ZeroDivisionError as e:
                print(f"❌ 计算错误：{e}")

        # 开平方
        elif choice == "6":
            try:
                num = float(input("请输入要开平方的数: "))
                result = sqrt_num(num)
                expr = f"√{num} = {result}"
                print(f"计算结果：{expr}")
                save_history(expr)
                print("✅ 已保存到历史记录")
            except ValueError as e:
                print(f"❌ 计算错误：{e}")

        # 查看历史
        elif choice == "7":
            print("\n--- 计算历史记录 ---")
            history = load_history()
            if not history:
                print("暂无历史记录")
            else:
                for idx, line in enumerate(history, 1):
                    print(f"{idx}. {line}")

        elif choice == "8":
            print("退出计算器，再见！")
            break
        else:
            print("无效选项，请重新输入")
math_calculator()