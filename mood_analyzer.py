import re
from collections import Counter

class MoodAnalyzer:
    def __init__(self):
        self.mood_keywords = {
            'stressed': ['stress', 'stressed', 'overwhelmed', 'pressure', 'deadline', 'anxious', 'worried', 'panic'],
            'tired': ['tired', 'exhausted', 'sleepy', 'fatigue', 'drained', 'worn out', 'energy'],
            'focused': ['focused', 'concentrate', 'productive', 'flow', 'zone', 'clear', 'sharp'],
            'anxious': ['nervous', 'worried', 'scared', 'fear', 'anxiety', 'panic', 'restless'],
            'bored': ['bored', 'boring', 'unmotivated', 'stuck', 'monotonous', 'dull'],
            'sad': ['sad', 'down', 'depressed', 'low', 'upset', 'disappointed', 'hurt'],
            'happy': ['happy', 'good', 'great', 'awesome', 'excited', 'joy', 'pleased']
        }
    
    def analyze(self, text):
        text_lower = text.lower()
        mood_scores = {}
        
        for mood, keywords in self.mood_keywords.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            if score > 0:
                mood_scores[mood] = score
        
        if mood_scores:
            return max(mood_scores, key=mood_scores.get)
        return None
    
    def get_context(self, text):
        # Extract context clues for better responses
        contexts = []
        
        if any(word in text.lower() for word in ['work', 'job', 'boss', 'colleague']):
            contexts.append('work')
        if any(word in text.lower() for word in ['school', 'study', 'exam', 'homework']):
            contexts.append('academic')
        if any(word in text.lower() for word in ['relationship', 'friend', 'family']):
            contexts.append('social')
        if any(word in text.lower() for word in ['health', 'sick', 'doctor']):
            contexts.append('health')
            
        return contexts