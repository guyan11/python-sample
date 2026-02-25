<div align="center">

# python-sample

一组可直接运行的 Python 示例脚本

</div>

---
按“基础 → 进阶”组织，适合用来快速回顾语法与常见概念（类型、条件、循环、容器、函数、切片、推导式、生成器、迭代器等）。

## 环境要求

- **Python 3.9+（推荐）**
  - `01-basics/09-dicts.py` 使用了 `person |= extra`（字典合并更新，Python 3.9+）。

## 如何运行

在仓库根目录执行（macOS / Linux）：

```bash
python3 01-basics/00-hello.py
python3 02-advance/04-generator.py
```

如果你的环境中 `python` 就是 Python 3，也可以用：

```bash
python 01-basics/00-hello.py
```

## 目录结构

```text
python-sample/
  01-basics/
  02-advance/
  README.md
```

## 示例清单（按目录）

### `01-basics/` 基础

- `00-hello.py`：最小示例，打印 `hello world`
- `01-variables-and-types.py`：常见数据类型、`type()`、简单类型转换
- `02-conditional-statements.py`：`if/elif/else`、逻辑运算、嵌套条件、三元表达式
- `03-loops.py`：`for/range`、`enumerate`、`while`、`break/continue`、嵌套循环
- `04-functions.py`：函数定义、参数与返回值、默认参数、可变参数、关键字参数、`lambda`（函数相关示例）
- `05-strings.py`：字符串常用方法（大小写/查找/替换/分割）、三种格式化（f-string/format/%）、`strip`、`startswith/endswith`、切片、多行字符串
- `06-encoding.py`：`str` 与 `bytes` 的编码/解码（UTF-8、GBK）、错误处理（`replace/ignore`）
- `07-lists.py`：列表增删改查、嵌套列表访问、空列表
- `08-tuples.py`：元组定义、单元素元组、包含可变对象的“可变元组”现象
- `09-dicts.py`：字典创建/访问/修改/删除/遍历、`get`/`setdefault`、合并更新（`|=`）
- `10-sets.py`：集合创建、去重、增删查、并/交/差/对称差等集合运算
- `11-functions.py`：函数更完整用法：文档字符串与类型标注、递归、匿名函数、高阶函数

### `02-advance/` 进阶

- `01-slice.py`：字符串/列表切片（步长、负索引、反向切片）、切片赋值；并实现 `trim(s)`（去除首尾空格）含测试
- `02-iteration.py`：迭代 list/dict/range、`enumerate`、`iter/next`；实现 `findMinAndMax(L)` 含测试
- `03-comprehension.py`：列表推导式（含条件与双层循环）、对字符串/字典的推导式、类型过滤含测试
- `04-generator.py`：生成器函数 `yield`、`next()` 手动取值、生成器表达式、无限生成器与 `break`
- `05-iterator.py`：迭代器协议 `iter/next`、模拟 `for` 循环内部逻辑、实现自定义迭代器 `CountDown`