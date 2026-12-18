favorite_languages = {
    "jen": "python",
    "sarah": "c",
    "edward": "rust",
    "phil": "python",
}


for language in set(favorite_languages.values()):
    print(f"{language.title()} has been mentioned!")