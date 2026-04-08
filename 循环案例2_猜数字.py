# 1.系统随机生成一个随机数
# 2.用户根据提示猜数字，并将所猜的数字输入系统
# 3.如果猜错，系统给出提示是猜大了，还是猜小了，然后继续输入猜的数字
# 4.如果猜对，系统自动退出，游戏结束
#
# import random
# random_number = random.randint(1,100) # 生成随机数
#
# while True:
#     num_str = input("请输入一个数字：")
#
#     if not num_str.isdigit():
#         print("请输入有效数字：")
#         continue
#     num = int(num_str)
#     if num < 1 or num > 100:
#         print("请输入1-100之前的数字：")
#         continue
#
#     if num > random_number:
#         print("数字太大！")
#
#     elif num < random_number:
#         print("数字太小！")
#
#     else:
#         print("恭喜你猜对啦！")
#         break
# print(f"随机数是{random_number}")


# ------------------练习------------------------------

# 需求1:将1-1000之间(含1000)所有的5的倍数的数字累加起来。
# total = 0
# for i in range(1, 1001):
#     if i % 5 == 0:
#         total += i
# print(total)





# 需求2:统计字符串 "akiwksjakdiklowiqaamnvbamvaxnsjdsjkaaxkjd" 字符串中有多少个a和k。
s = "akiwksjakdiklowiqaamnvbamvaxnsjdsjkaaxkjd"
total_a = 0         # 定义a的初始值
total_k = 0         # 定义k的初始值
for i in s:
    if i == "a":
        total_a += 1
    elif i =="k":
        total_k += 1
print(f"字符串a一共有{total_a}个,字符串k一共有{total_k}个")















