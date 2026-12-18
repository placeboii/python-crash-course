# 练习6.6：调查　在6.3.1节编写的程序favorite_languages.py中执行以下操作。
# • 创建一个应该会接受调查的人的名单，其中有些人已在字典中，而其他人不在字典中。
# • 遍历这个名单。对于已参与调查的人，打印一条消息表示感谢；对于还未参与调查的人，打印一条邀请参加调查的消息。
favorite_languages = {
    "jen": "python",
    "sarah": "c",
    "edward": "rust",
    "phil": "python",
}

persons = ["sarah", "jen", "grace", "phil", "eiden"]

for person in persons:
    if person in favorite_languages:
        print(f"Hi {person.title()}! Thank you for taking our survey!")
    else:
        print(
            f"Dear {person.title()}, we'd love your feedback! Please take our quick survey."
        )
