# 练习6.5：河流　创建一个字典，在其中存储三条河流及其流经的国家。例如，一个键值对可能是'nile': 'egypt'。
# • 使用循环为每条河流打印一条消息，如下所示。The Nile runs through Egypt.
# • 使用循环将该字典中每条河流的名字打印出来。
# • 使用循环将该字典包含的每个国家的名字打印出来。

rivers = {"nile": "egypt", "yangtze": "china", "amazon": "peru"}

for river, country in rivers.items():
    print(f"The {river.title()} runs through {country.title()}.")

# Python 字典的键本身就保证唯一，不可能出现重复的键
for river in rivers.keys():
    print(river.title())

# set()去重
for country in set(rivers.values()):
    print(country.title())
