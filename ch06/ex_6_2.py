# 练习6.2：喜欢的数1
# 使用一个字典来存储一些人喜欢的数。
# 请想出5个人的名字，并将这些名字用作字典中的键。
# 再想出每个人喜欢的一个数，并将这些数作为值存储在字典中。
# 打印每个人的名字和喜欢的数。
# 为了让这个程序更有趣，通过询问朋友确保数据是真实的。

fav_nums = {
    "Jack": 30,
    "Aiden": 98,
    "Jason": 7,
    "Ma Yun": 1688,
    "Dean": 0,
}

for name, number in fav_nums.items():
    print(f"{name}'s favorite number is {number}.")