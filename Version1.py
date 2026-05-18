menu = {
    "🍃Leafy Bar": {

        "Citrus Salad": 395,
        "Caprese Salad": 395,
        "ZEEST Salad": 455
    },
    "Street of India": {
        
        "Mumbai Style Vada Pao": 395,
        "Kolkata's Jhalmuri": 395,
        "Andhra Style Cut Mirchi Bhaji": 395,
        "Madras Street Fried Idli": 395,
        "Chicken Ghee Roast": 495,
        "Lucknowi Shami Kebab": 495,
        "Konkani Style Rawa Fried Fish": 495
    },
    "Tiny Twists": {
        
        "Cold Mezze Bar": 395,
        "Zeesty Masala Fries": 295,
        "Smoked Masala Peanut": 295,
        "Spinach and Feta Sambousek": 395,
        "Crisp Lotus Root with Sweet Chilli": 495
    },
    "Something Smoky": {
        
        "Bhatti Da Kukkad": 555,
        "Gilafi Gosht Seekh Kebab": 695,
        "Dhungar Tandoori Mushroom": 495,
        "Zaituni Paneer Tikka": 495,
        "Charmula Spice Chicken Finger": 495,
        "Street Style Chilli Chicken": 555
    },
    "Dim Sum / Dumplings": {
        
        "Edamame and Green Pea Truffle Dumpling": 495,
        "Crystal Vegetable Dumpling": 555,
        "Spicy Sichuan Chicken": 495
    },
    "Pizza": {
        
        "Vegetarian Pizza": 655,
        "Non-Vegetarian Pizza": 755
    },
    "Pasta": {
        
        "Spaghetti Arrabiata": 495,
        "Penne": 495
    },
    "Power Bowls": {
        
        "Dal Makhani": 695,
        "Mumbai's Vegetable Tawa Pulao": 695,
        "Asian Greens in Black Bean Sauce": 695,
        "Nasi Goreng": 755,
        "Mediterranean Chicken Bowl": 775
    },
    "Sweet Studio": {
        
        "Panna Cotta with Berry Compote": 375,
        "Saffron and Nuts Stuffed Gulab Jamun": 295,
        "Moong Dal Halwa": 295
    }
}

cart = {}

print("✦ WELCOME TO ZEEST CAFE ✦")

# ---------- SHOW MENU ----------
def show_menu():
    print("\n------ MENU ------")
    for cat in menu:
        print("\n", cat)
        for item in menu[cat]:
            print(" ", item, "-", menu[cat][item])

# ---------- ADD ITEM (SIMPLE FLOW) ----------
def add_item():
    category = input("\nEnter category (Leafy Bar / Street of India / Tiny Twists / Something Smoky / Dim Sum / Dumplings / Pizza / Pasta / Power Bowls / Sweet Studio): ")

    if category in menu:
        print("\nItems:")
        for item in menu[category]:
            print("-", item, "Rs.", menu[category][item])

        item = input("Enter item name: ")

        if item in menu[category]:
            qty = int(input("Quantity: "))

            if item in cart:
                cart[item] += qty
            else:
                cart[item] = qty

            print("Added ✔")

        else:
            print("Invalid item ❌")

    else:
        print("Invalid category ❌")

# ---------- BILL ----------
def bill():
    print("\n🧾 BILL 🧾")

    total = 0

    for item in cart:
        qty = cart[item]

        # find price
        for cat in menu:
            if item in menu[cat]:
                price = menu[cat][item]

        cost = price * qty
        total += cost

        print(item, "x", qty, "=", cost)

    print("--------------")

    student = input("Student discount? (yes/no): ")

    if student == "yes":
        total = total - (total * 0.10)

    print("TOTAL =", total)
    print("Thank you for dining at Zeest Cafe ✦")

# ---------- MAIN ----------
while True:
    print("\n1.Show Menu  2.Add Item  3.Bill  4.Exit")

    choice = input("Choose: ")

    if choice == "1":
        show_menu()
    elif choice == "2":
        add_item()
    elif choice == "3":
        bill()
    elif choice == "4":
        break
    else:
        print("Invalid choice")