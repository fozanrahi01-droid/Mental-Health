import random

def get_companion_response(mood, user_input):
    """
    Generate a supportive response based on the user's mood and input.
    """
    positive_responses = [
        "I'm glad to hear you're feeling good!",
        "It's wonderful that you're in a positive space right now.",
        "Your positivity is contagious! Keep it up."
    ]
    
    neutral_responses = [
        "Thanks for sharing your thoughts with me.",
        "I'm here to listen whenever you need to talk.",
        "Would you like to share more about how you're feeling?"
    ]
    
    negative_responses = [
        "I'm sorry you're feeling this way. You're not alone.",
        "It's okay to feel this way sometimes. I'm here for you.",
        "That sounds difficult. Would you like to talk more about it?"
    ]
    
    if mood == "positive":
        return random.choice(positive_responses)
    elif mood == "negative":
        return random.choice(negative_responses)
    else:
        return random.choice(neutral_responses)