# 把这段代码亲手敲到 day1/practice.py 里。
# 运行：python day1/practice.py

name = input("你叫什么名字？").strip()
hours_text = input("你今天计划学几个小时？")
hours = float(hours_text)

print(f"{name}，你今天计划学习 {hours} 小时。")
print(f"如果坚持 7 天，一共是 {hours * 7} 小时。")
