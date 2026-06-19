# Store known users' names
known_users = {}

def get_bot_response(user_input):
    user_input = user_input.strip().lower()

   
    if user_input in ["hi", "hello", "hey", "hii"]:
        known_users.clear()
        return "Hello! 👋 Welcome to SmartShop. Please tell me your name?"

   
    if "name" not in known_users:
        if "my name is" in user_input:
            name = user_input.replace("my name is", "").strip().title()
            known_users["name"] = name
            return f"{name}, nice to meet you! 😊 How can I help you today?\n1. Store Timings\n2. Offers\n3. Return Policy\n4. Product Availability\n5. Delivery Info"
        elif "i am" in user_input:
            name = user_input.replace("i am", "").strip().title()
            known_users["name"] = name
            return f"{name}, nice to meet you! 😊 How can I help you today?\n1. Store Timings\n2. Offers\n3. Return Policy\n4. Product Availability\n5. Delivery Info"
        elif len(user_input.split()) <= 3:
            name = user_input.title()
            known_users["name"] = name
            return f"{name}, nice to meet you! 😊 How can I help you today?\n1. Store Timings\n2. Offers\n3. Return Policy\n4. Product Availability\n5. Delivery Info"
        else:
            return "Please tell me your name. (Example: 'My name is Rakesh')"


    if user_input in ["1", "store timings", "dukan na samay"]:
        return "🕒 Our store is open daily from 9 AM to 9 PM."
    elif user_input in ["2", "offers", "offers"]:
        return "🎉 Currently we have 20% off on electronics and 10% cashback on fashion."
    elif user_input in ["3", "return policy", "return policy"]:
        return "🔄 You can return the product within 7 days with the receipt."
    elif user_input in ["4", "product availability", "product availability"]:
        return "📦 Please mention the product name so we can check its availability."
    elif user_input in ["5", "delivery info", "delivery information"]:
        return "🚚 Free delivery on orders above ₹499. Standard delivery time is 3-5 days."

    
    return "❓Sorry, I didn't understand that. Please choose an option from 1 to 5 or ask clearly."
