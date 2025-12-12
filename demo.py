# print("Wu Chun")   #打印名字

# i = 1              #求和
# j = 2
# print(i + j)


# n = int(input("请输入一个整数:"))  #判断奇偶
# if n % 2 == 0:                     
#     print(f"{n}是偶数")
# else:   
#     print(f"{n}是奇数")     
# 

# m = input("请输入一个字符串:")        #字符串反转
# print(m)
# print(m[1::-1])
# print(m[:1:-1])


# list1 = [1, 2, 3, 4, 5]            #列表求最大值
# print(max(list1))
# print(min(list1))
# print(sum(list1)) 


# sum_of_squares = sum(i**2 for i in range(1, 101))  #1到100的平方和
# sum_of_squares1 = 0
# for i in range(1, 10):
#     sum_of_squares1 += i**2
#     print(sum_of_squares1)
# print(sum_of_squares)



# list2 = [1, 2, 3, 4, 5]            #合并两个列表
# merged_list = list1 + list2
# print(merged_list)


# dict = {'name': 'achun', 'age': 18, 'gender': 'man'}   #字典操作
# dict['city'] = 'ZhanJiang'
# print(dict)

# dict.update({'name': 'Wuchun'})
# print(dict)

# del dict['city']
# print(dict)
# key_1 = dict.keys()
# for i in key_1:
#     print(i)
# print(dict.values())
# print(dict.get('name'))
# print(dict.get('city'))
# print(dict.get('achun'))


# str1 = input("请输入一个字符串：")          #回文字符串判断
# if str1 == str1[::-1]:
#     print(f'"{str1}"是回文字符串')
# else:
#     print(f'"{str1}"不是回文字符串')


for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{i} * {j} = {i * j}， ", end="\t")           
print()