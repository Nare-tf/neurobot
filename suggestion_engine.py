import random

class SuggestionEngine:
    def __init__(self):
        self.suggestions = {
            'stressed': {
                'general': [
                    "try this: breathe in for 4, hold for 4, out for 6. sounds basic but it literally rewires your stress response",
                    "sometimes just a quick 5 min walk helps reset everything. even just around your room counts",
                    "do the 5-4-3-2-1 thing: 5 things you see, 4 you touch, 3 you hear, 2 you smell, 1 you taste",
                    "break whatever's stressing you into like 3 smaller steps. just tackle the first one today"
                ],
                'work': [
                    "work stress hits different. can you delegate anything or get an extension?",
                    "try the pomodoro thing: 25 min work, 5 min break. actually works",
                    "remember: done is better than perfect, especially with deadlines"
                ]
            },
            'tired': {
                'general': [
                    "real talk - when did you last drink water? sometimes 'tired' is just dehydrated",
                    "power nap for 15-20 min max. set that alarm or you'll wake up more dead",
                    "sounds weird but light movement actually gives you energy. try some stretches",
                    "how's your actual sleep quality? getting hours ≠ getting rest"
                ]
            },
            'anxious': {
                'general': [
                    "anxiety is usually about stuff we can't control. what's one thing you CAN control rn?",
                    "try this: tense each muscle for 5 seconds then let it go. works surprisingly well",
                    "ground yourself: press your feet into the floor and actually feel it",
                    "reminder: thoughts aren't facts. what evidence supports your worry vs challenges it?"
                ]
            },
            'focused': [
                "yo you're dialed in rn! perfect time for your hardest task",
                "ride this wave - protect the next hour or two for deep work",
                "this is good energy, tackle that thing you've been avoiding",
                "you're sharp af right now. what's the most important thing you can do?"
            ],
            'bored': [
                "boredom is just creativity waiting to happen. what have you always wanted to try?",
                "switch it up completely - do something creative, physical, or social",
                "maybe you need a challenge? what's slightly outside your comfort zone?",
                "use this dead time to start a small habit. what could you do for 5 min daily?"
            ],
            'sad': [
                "it's totally fine to feel sad. emotions are data - what might yours be saying?",
                "sometimes we gotta sit with sadness before we can move through it. that's normal",
                "small self-care hits different: warm drink, good music, text someone who cares",
                "sadness passes easier when you don't fight it. can you be gentle with yourself rn?"
            ]
        }
        
        self.follow_ups = {
            'stressed': "wanna try one of these rn?",
            'tired': "how's your sleep been lately btw?",
            'anxious': "what's the main thing bugging you?",
            'focused': "what's your top priority rn?",
            'bored': "what sounds good - creative stuff, moving around, or mental challenges?",
            'sad': "wanna talk about what's going on?"
        }
    
    def get_response(self, mood, context=None):
        if mood not in self.suggestions:
            return "I'm here to listen fr. tell me more about what's going on"
        
        # Check for context-specific suggestions
        if isinstance(self.suggestions[mood], dict):
            if context and context[0] in self.suggestions[mood]:
                suggestions = self.suggestions[mood][context[0]]
            else:
                suggestions = self.suggestions[mood]['general']
        else:
            suggestions = self.suggestions[mood]
        
        suggestion = random.choice(suggestions)
        follow_up = self.follow_ups.get(mood, "how's that sound?")
        
        return f"{suggestion}\n\n{follow_up}"
    
    def get_personalized_suggestion(self, mood):
        # More personalized responses for explicit mood checks
        responses = {
            'stressed': "I can tell you're dealing with pressure rn. let's bring that stress down a bit",
            'tired': "your energy's running low fr. let's see what we can do to help you recharge",
            'anxious': "anxiety is rough ngl. I'm here to help you find some calm",
            'focused': "love that focused energy! let's make sure you use it right",
            'bored': "boredom can actually be good for new ideas. let's explore that",
            'good': "that's what I like to hear! wanna build on that momentum?",
            'down': "I hear you. those low moments suck but they pass. let's work through this"
        }
        
        return responses.get(mood, "thanks for sharing that. how can I help?")
