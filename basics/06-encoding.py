# -*- coding: utf-8 -*-
s = "Hello, 世界！Python 字符串编码 demo"

print("原始 str:",s)
print("类型：",type(s))
# 按字符计数，不是字节
print("字符串（len):",len(s))

# 1) 编码：str -> bytes (UTF-8)
b_utf8 = s.encode("utf-8")
print("\nUTF-8 bytes：",b_utf8)
print("UTF-8 字节数：",len(b_utf8))

# 2) 解码：bytes -> str(UTF-8)
s_utf8 = b_utf8.decode("utf-8")
print("UTF-8 解码回 str:",s_utf8)

# 3) 编码：str -> bytes (GBK,中文常见)
b_gbk = s.encode("gbk")
print("\nGBK bytes：",b_gbk)
print("GBK 字节数：",len(b_gbk))

# 4) 解码：bytes -> str(GBK)
s_gbk = b_gbk.decode("gbk")
print("GBK 解码回 str:",s_gbk)

# 5) 演示解码用错编码 会报错，（GBK bytes 不能用 UTF-8 解码）
print("\n 用错编码解码示例：")
try:
    print(b_gbk.decode("utf-8"))
except UnicodeDecodeError as e:
    print("解码失败：",e)

# 6) 错误处理策略(replace/ignore)
print("\n 错误处理（以 “用错编码解码示例：”）")
print("replace:",b_gbk.decode("utf-8",errors = "replace"))
print("ignore:",b_gbk.decode("utf-8",errors="ignore"))