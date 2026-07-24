word_list = []

def show_menu():
    print("\nWhat would you like to do?")
    print("1. Add a word")
    print("2. Show word list")
    print("3. Delete a word")
    print("4. Search for a word")
    print("5. Show total words")
    print("6. Save list to file")
    print("7. Exit")

while True:
    show_menu()
    choice = input("Enter your choice (1-7): ").strip()

    if choice == "1":
        word = input("Enter a word to add: ").strip()
        if word == "":
            print("❌ You entered nothing.")
        elif word in word_list:
            print("⚠️ Word already in list.")
        else:
            word_list.append(word)
            print(f"✅ '{word}' added.")

    elif choice == "2":
        if not word_list:
            print("📭 List is empty.")
        else:
            print("📄 Your word list:")
            for i, word in enumerate(word_list, 1):
                print(f"{i}. {word}")

    elif choice == "3":
        word = input("Enter the word to delete: ").strip()
        if word in word_list:
            word_list.remove(word)
            print(f"🗑 '{word}' removed.")
        else:
            print("❌ Word not found.")

    elif choice == "4":
        word = input("Enter word to search: ").strip()
        if word in word_list:
            print(f"🔍 Yes! '{word}' is in the list.")
        else:
            print("❌ Not found.")

    elif choice == "5":
        print(f"🧠 Total words in list: {len(word_list)}")

    elif choice == "6":
        with open("words.txt", "w") as f:
            for word in word_list:
                f.write(word + "\n")
        print("💾 List saved to 'words.txt'.")

    elif choice == "7":
        print("👋 Goodbye!")
        break

    else:
        print("❌ Invalid choice. Enter a number from 1 to 7.")

