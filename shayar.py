import json
import random
import os

DB_FILE = "poetry_db.json"

def load_data():
    if not os.path.exists(DB_FILE):
        default_data = [
            {"author": "Mirza Ghalib", "text": "Dil-e-nadaan tujhe hua kya hai,\nAakhir is dard ki dava kya hai?", "tags": ["classical", "ishq"]},
            {"author": "Aman Axar", "text": "Kuch toh majbooriyaan rahi hongi,\nYoon koi bewafa nahi hota.", "tags": ["contemporary", "life"]},
            {"author": "Faiz Ahmad Faiz", "text": "Dil na-umid to nahin nakaam hi to hai,\nLambi hai gham ki shaam magar shaam hi to hai.", "tags": ["patience", "hope"]}
        ]
        save_data(default_data)
        return default_data

    with open(DB_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def get_random(data, order_pool):
    if not data:
        print("Your collection is empty!")
        return

    if not hasattr(get_random, "last_index"):
        get_random.last_index = None

    if not order_pool:
        new_cycle = list(range(len(data)))
        random.shuffle(new_cycle)
        
        if len(data) > 1 and new_cycle[0] == get_random.last_index:
            new_cycle[0], new_cycle[-1] = new_cycle[-1], new_cycle[0]
            
        order_pool.extend(new_cycle)

    chosen_index = order_pool.pop(0)
    
    if chosen_index >= len(data):
        chosen_index = 0

    get_random.last_index = chosen_index
    poem = data[chosen_index]

    print("\n" + "="*30)
    print(f'"{poem["text"]}"')
    print(f"  — {poem['author']}")
    print("="*30 + "\n")

def add_verse(data, order_pool):
    print("\n--- Add New Verse ---")
    text = input("Enter the verse/lines (use \\n for new line): ").replace("\\n", "\n")
    author = input("Enter the poet's name: ") or "Unknown"
    tags = input("Enter tags (comma separated, e.g., classical, sad): ").lower().split(",")
    tags = [t.strip() for t in tags if t.strip()]

    new_poem = {"author": author, "text": text, "tags": tags}
    data.append(new_poem)
    order_pool.append(len(data) - 1)

    save_data(data)
    print("Successfully added to your collection!")

def main():
    data = load_data()
    order_pool = [] 
    
    while True:
        print("1. Read a Random Verse")
        print("2. Add a New Verse")
        print("3. Exit")
        choice = input("Choose an option (1-3): ")

        if choice == "1":
            get_random(data, order_pool)
        elif choice == "2":
            add_verse(data, order_pool)
        elif choice == "3":
            print("Khuda hafiz! Happy reading.")
            break
        else:
            print("Invalid choice, try again.\n")

if __name__ == "__main__":
    main()

