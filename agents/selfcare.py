import random
# This is a dummy comment to force file re-save.

def get_self_care_recommendations(mood):
    """
    Provide self-care recommendations based on the user's mood.
    """
    positive_activities = [
        "Keep up the good vibes! Consider journaling about what's making you happy.",
        "Share your positive energy with others - reach out to a friend.",
        "Try a creative activity to express your current mood."
    ]
    
    neutral_activities = [
        "Take a mindful walk and observe your surroundings.",
        "Practice deep breathing exercises for 5 minutes.",
        "Write down three things you're grateful for today."
    ]
    
    negative_activities = [
        "Try a grounding exercise: name 5 things you can see, 4 you can touch, etc.",
        "Consider calling a friend or family member for support.",
        "Gentle physical activity like stretching might help shift your mood."
    ]
    
    if mood == "positive":
        return random.choice(positive_activities)
    elif mood == "negative":
        return random.choice(negative_activities)
    else:
        return random.choice(neutral_activities)