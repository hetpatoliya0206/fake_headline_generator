import random

subjects = [
    "Het Patoliya",
    "Virat Kohli",
    "M.S. Dhoni",
    "Tiger Shroff",
    "Vaani Kapoor",
    "Disha Patani",
    "A Group of Dogs",
    "C.M. of Gujarat"
]

actions = [
    "dancing",
    "singing",
    "eating Jhalmuri",
    "performing",
    "celebrates victory",
    "throwing stones",
    "climbing",
    "running"
]

place_or_things = [
    "at India Gate.",
    "in Stadium.",
    "on Car.",
    "at Mahatma Mandir.",
    "at Kankariya Lake.",
    "in Kishan Nagar.",
    "on GTU."
]

while True:
    sub = random.choice(subjects)
    act = random.choice(actions)
    location = random.choice(place_or_things)
    
    final_news = f"BREAKING NEWS : {sub} {act} {location}"
    
    print("\n" + final_news)
    
    user = input("\nDo You want more Breaking News ? (yes/no)").strip().lower()
    
    if user == "no":
        break
    
print("Thank You for choosing us!")
print("Have a good day...!")