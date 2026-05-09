import json
import re


# 1. LOAD DATA FROM JSON FILE

with open("cafe_data.json") as f:
    data = json.load(f)


# 2. RESEARCH AGENT CLASS

class ResearchAgent:
    def __init__(self, data):
        self.data = data

    def get_drinks(self):
        return list(self.data['menu'].keys())

    def find_drink_key(self, drink_name):
        for key in self.data['menu']:
            if key.lower() == drink_name.lower():
                return key
        return None

    def get_ingredients(self, drink_name):
        key = self.find_drink_key(drink_name)
        if key:
            return self.data['menu'][key].get("ingredients")
        return None

    def get_calories(self, drink_name):
        key = self.find_drink_key(drink_name)
        if key:
            return self.data['menu'][key].get("calories")
        return None

    def get_price(self, drink_name):
        key = self.find_drink_key(drink_name)
        if key:
            return self.data['menu'][key].get("price")
        return None

    def get_opening_hours(self):
        return self.data.get("opening_hours")


# 3. CHATBOT AGENT CLASS

class ChatBotAgent:
    def __init__(self, research_agent):
        self.research = research_agent

    def greet_user(self):
        print("👋 Hello! Welcome to SmartCafe ☕")
        print("I'm your SmartCafe Assistant. You can ask about:\n")
        print("1. Menu")
        print("2. Drinks")
        print("3. Ingredients in a drink")
        print("4. Calories in a drink")
        print("5. Price of a drink")
        print("6. Opening hours")
        print("7. Exit\n")
        print("Type the number or ask directly (e.g. 'calories in mocha')")
        print("-" * 50)

    def process_input(self, user_input):
        user_input = user_input.strip().lower()

        if user_input in ["1", "menu", "2", "drinks"]:
            drinks = self.research.get_drinks()
            return "Our available drinks are: " + ", ".join(drinks)

        elif user_input in ["3"]:
            print ("You want to know the ingredients of a drink!")
            drink_name = input("Please enter the drink name: ").strip()
            ingredients = self.research.get_ingredients(drink_name)
            if ingredients:
                return f"The ingredients in {drink_name.title()} are: {', '.join(ingredients)}"
            else:
                return "Sorry, I couldn't find that drink."

        elif user_input.startswith("ingredients in "):
            drink_name = user_input.replace("ingredients in ", "").strip()
            ingredients = self.research.get_ingredients(drink_name)
            if ingredients:
                return f"The ingredients in {drink_name.title()} are: {', '.join(ingredients)}"
            else:
                return "Sorry, I couldn't find that drink."

        elif user_input in ["4"]:
            print("You want to get the calories in a drink!")
            drink_name = input("Please enter the drink name: ").strip()
            calories = self.research.get_calories(drink_name)
            if calories:
                return f"{drink_name.title()} contains {calories} calories."
            else:
                return "Sorry, I couldn't find calorie information for that drink."

        elif user_input.startswith("calories in "):
            drink_name = user_input.replace("calories in ", "").strip()
            calories = self.research.get_calories(drink_name)
            if calories:
                return f"{drink_name.title()} contains {calories} calories."
            else:
                return "Sorry, I couldn't find calorie information for that drink."

        elif user_input in ["5"]:
            print ("You want to get the price:")
            drink_name = input("Please enter the drink name: ").strip()
            price = self.research.get_price(drink_name)
            if price:
                return f"The price of {drink_name.title()} is {price} AED."
            else:
                return "Sorry, I couldn't find the price for that drink."

        elif user_input.startswith("price of "):
            drink_name = user_input.replace("price of ", "").strip()
            price = self.research.get_price(drink_name)
            if price:
                return f"The price of {drink_name.title()} is {price} AED."
            else:
                return "Sorry, I couldn't find the price for that drink."

        elif user_input in ["6", "opening hours", "hours"]:
            hours = self.research.get_opening_hours()
            if hours:
                return "\n Our opening hours:\n" + "\n".join(f"{day}: {time}" for day, time in hours.items())
            else:
                return "Opening hours not available."

        elif user_input in ["7", "exit", "quit"]:
            return "exit"

        else:
            return "I didn't understand that. Try a number (1–7) or say things like 'ingredients in mocha'."

    def run(self):
        self.greet_user()
        while True:
            user_input = input("You: ")
            response = self.process_input(user_input)
            if response == "exit":
                print("👋 Thank you for visiting SmartCafe! Have a great day!")
                break
            else:
                print(response)


# 4. MAIN PROGRAM

if __name__ == "__main__":
    research_agent = ResearchAgent(data)
    chatbot = ChatBotAgent(research_agent)
    chatbot.run()
