def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("错误：除数不能为0")
        return None
    except TypeError:
        print("错误：参数类型错误")
        return "参数类型错误"
    except Exception as e:
        print(f"未知错误:{e}")
        return None
    else:
        print("计算成功，无异常")
        return result
    finally:
        print("计算完成")


print("======基本异常处理======")
a = divide(10, 2)
print(f"10/2={a}")
a = divide(10, 0)
print(f"10/0={a}")

print("\n=== 捕获异常对象 ===")
try:
    raise ValueError("自定义错误信息")
except ValueError as e:
    print(f"捕获到 ValueError 异常：{e}")

print("\n === 异常链 (rasie ... from) ===")
try:
    try:
        int("abc")
    except ValueError as e:
        raise RuntimeError("运行时错误") from e
except RuntimeError as e:
    print(f"RuntimeError: {e}")
    print(f"原始异常：{e.__cause__}")

print("\n=== 自定义异常类 ===")


class ValidationErroe(Exception):
    def __init__(self, field, message):
        self.field = field
        self.message = message
        super().__init__(f"{field}:{message}")


try:
    raise ValidationErroe("username", "用户名不能为空")
except ValidationErroe as e:
    print(f"验证错误：{e}")
    print(f"字段：{e.field}，错误信息：{e.message}")

print("\n=== 异常处理最佳实践 ===")
import traceback


def read_config(path):
    try:
        with open(path, "r") as f:
            return f.read()
    except FileNotFoundError:
        print(f"文件不存在：{path}")
        return None
    except PermissionError:
        print(f"没有权限访问文件：{path}")
        return None
    except Exception:
        traceback.print_exc()
        return None


read_config("not_exist.txt")
