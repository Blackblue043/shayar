import json
import random
import os

DB_FILE = "poetry_db.json"

def load_data():
    """Loads the poetry collection from the JSON file."""
    if not os.path.exists(DB_FILE):
        # Default starter content
        default_data = [
            {"author": "Mirza Ghalib", "text": "Dil-e-nadaan tujhe hua kya hai,\nAakhir is dard ki dava kya hai?", "tags": ["classical", "ishq"]},
            {"author": "Aman Axar", "text": "Kuch toh majbooriyaan rahi hongi,\nYoon koi bewafa nahi hota.", "tags": ["contemporary", "life"]}
            {"author": "Faiz Ahmad Faiz", "text": "Dil na-umid to nahin nakaam hi to hai, \nLambi hai gham ki shaam magar shaam hi to hai.", "tags": ["patiencein the ice of sorrow", "hope"]}
        ]
        save_data(default_data)
        return default_data
    
    with open(DB_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    """Saves the poetry collection back to the JSON file."""
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def get_random(data):
    """Displays a random verse."""
    if not data:
        print("Your collection is empty!")
        return
    poem = random.choice(data)
    print("\n" + "="*30)
    print(f'"{poem["text"]}"')
    print(f"  — {poem['author']}")
    print("="*30 + "\n")

def add_verse(data):
    """Adds a new verse to the collection."""
    print("\n--- Add New Verse ---")
    text = input("Enter the verse/lines (use \\n for new line): ").replace("\\n", "\n")
    author = input("Enter the poet's name: ") or "Unknown"
    tags = input("Enter tags (comma separated, e.g., classical, sad): ").lower().split(",")
    tags = [t.strip() for t in tags if t.strip()]
    
    data.append({"author": author, "text": text, "tags": tags})
    save_data(data)
    print("Successfully added to your collection!")

def main():
    data = load_data()
    while True:
        print("1. Read a Random Verse")
        print("2. Add a New Verse")
        print("3. Exit")
        choice = input("Choose an option (1-3): ")
        
        if choice == "1":
            get_random(data)
        elif choice == "2":
            add_verse(data)
        elif choice == "3":
            print("Khuda hafiz! Happy reading.")
            break
        else:
            print("Invalid choice, try again.\n")

if __name__ == "__main__":
    main()
