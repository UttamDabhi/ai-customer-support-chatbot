




# Store known users' names
known_users = {}

MENU = """
How can I help you today?

1. Store Timings
2. Offers
3. Return Policy
4. Product Availability
5. Delivery Info
6. Contact Number
7. Store Location
8. Exit Chat
"""


def get_bot_response(user_input):

    user_input = user_input.strip().lower()

    # Greeting

    if user_input in ["hi", "hello", "hey", "hii"]:

        known_users.clear()

        return "Hello! 👋 Welcome to SmartShop.\nPlease tell me your name."

    # Name Collection

    if "name" not in known_users:

        if "my name is" in user_input:

            name = user_input.replace(
                "my name is",
                ""
            ).strip().title()

            known_users["name"] = name

            return f"{name}, nice to meet you! 😊\n{MENU}"

        elif "i am" in user_input:

            name = user_input.replace(
                "i am",
                ""
            ).strip().title()

            known_users["name"] = name

            return f"{name}, nice to meet you! 😊\n{MENU}"

        elif len(user_input.split()) <= 3:

            name = user_input.title()

            known_users["name"] = name

            return f"{name}, nice to meet you! 😊\n{MENU}"

        else:

            return (
                "Please tell me your name.\n"
                "Example: My name is Uttam"
            )

    # Store Timings

    if user_input in [
        "1",
        "store timings",
        "timings",
        "dukan na samay"
    ]:

        return (
            "🕒 Our store is open daily "
            "from 9:00 AM to 9:00 PM."
        )

    # Offers

    elif user_input in [
        "2",
        "offers",
        "offer"
    ]:

        return (
            "🎉 Current Offers:\n"
            "• 20% OFF on Electronics\n"
            "• 10% Cashback on Fashion"
        )

    # Return Policy

    elif user_input in [
        "3",
        "return policy",
        "return"
    ]:

        return (
            "🔄 Products can be returned "
            "within 7 days with receipt."
        )

    # Product Availability

    elif user_input in [
        "4",
        "product availability",
        "availability"
    ]:

        return (
            "📦 Please tell me the "
            "product name to check availability."
        )

    # Delivery Info

    elif user_input in [
        "5",
        "delivery info",
        "delivery information"
    ]:

        return (
            "🚚 Free delivery above ₹499.\n"
            "Delivery time: 3-5 business days."
        )

    # Contact Number

    elif user_input in [
        "6",
        "contact",
        "contact number",
        "phone",
        "mobile"
    ]:

        return (
            "📞 Contact Us:\n"
            "+91 9978095704"
        )

    # Location

    elif user_input in [
        "7",
        "location",
        "address",
        "store location"
    ]:

        return (
            "📍 Our store is located at:\n"
            "Ahmedabad, Gujarat, India"
        )

    # Exit Chat

    elif user_input in [
        "8",
        "bye",
        "goodbye",
        "exit",
        "quit"
    ]:

        return (
            f"👋 Thank you for visiting "
            f"SmartShop, {known_users['name']}!\n"
            f"Have a great day."
        )

    # Fallback

    return (
        "❓ Sorry, I didn't understand that.\n"
        "Please choose an option from 1 to 8."
    )