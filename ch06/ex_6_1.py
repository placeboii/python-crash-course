# 练习6.1：人
# 使用一个字典来存储一个人的信息，包括名、姓、年龄和居住的城市。
# 该字典应包含键first_name、last_name、age和city。将存储在该字典中的每项信息都打印出来。
person = {
    "first_name": "Niki",
    "last_name": "Woo",
    "age": 23,
    "city": "London",
}
for info in person: 
    print(f"{info}: {person[info]}")

'''
Gemini: 一个小进阶技巧（更 Pythonic 的写法）
当你同时需要字典的键和值时，Python 字典提供了一个 .items() 方法，可以直接在循环里同时取出键和值:
for key, value in person.items():
    print(f"{key}: {value}")
'''