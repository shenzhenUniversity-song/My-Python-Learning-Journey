temps = [] 
n = int(input("请输入学生人数："))
for i in range(n):
    t = float(input("请输入第" + str(i + 1) + "位同学的体温："))
    temps.append(t)
total = 0
for x in temps:
    total = total + x
avg = total / len(temps)
max_temp = max(temps)
min_temp = min(temps)
fever = 0
normal = 0
for x in temps:
    if x > 37.3:
        fever = fever + 1
    else:
        normal = normal + 1
print("平均体温：", avg)
print("最高体温：", max_temp)
print("最低体温：", min_temp)
print("正常人数：", normal)
print("发烧人数：", fever)
