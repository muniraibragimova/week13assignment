import requests

def get_fruit_data(fruit_name):
    url = f"https://www.fruityvice.com/api/fruit/{fruit_name.lower()}"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return None

print("--- Fruit Nutrition Finder ---")
name_input = input("Enter fruit name (e.g., Apple, Banana): ").strip()

try:

    fruit = get_fruit_data(name_input)

    if fruit:

        name = fruit['name']
        nutritions = fruit['nutritions']
        
        info = (
            f"Fruit: {name}\n"
            f"Calories: {nutritions['calories']} kcal\n"
            f"Sugar: {nutritions['sugar']} g\n"
            f"Fat: {nutritions['fat']} g"
        )
        
        print("\n" + "*"*25)
        print(info)
        print("*"*25)

        choice = input("\nDo you want to save this to a file? (y/n): ").lower()
        if choice == 'y':
            with open(f"{name.lower()}.txt", "w") as f:
                f.write(info)
            print(f"Successfully saved as {name.lower()}.txt")
            print("*"*25)
            
    else:
        print("Sorry, that fruit was not found in our database.")

except:

    print("Could not connect to the service. Please check your internet.")