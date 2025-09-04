import random
import time
from datetime import datetime
from mood_analyzer import MoodAnalyzer
from suggestion_engine import SuggestionEngine
from session_tracker import SessionTracker
from utils import typing_effect, print_bot_message, print_separator

class NeuroBot:
    def __init__(self):
        self.name = "NeuroBot"
        self.mood_analyzer = MoodAnalyzer()
        self.suggestion_engine = SuggestionEngine()
        self.session_tracker = SessionTracker()
        self.conversation_history = []
        self.current_mood = None
        self.user_name = None
        self.waiting_for_response = None  # Track what we're waiting for
        
        # Personality traits
        self.responses = {
            'greetings': [
                "hey!",
                "yo what's up!",
                "hi there!",
                "hey! how you doing?",
                "what's good!"
            ],
            'casual_responses': [
                "fr",
                "yeah totally",
                "I feel you",
                "that's real",
                "makes sense",
                "gotcha",
                "yeah for sure"
            ],
            'internet_slang': {
                'lol': ["lmao that's funny", "haha right?", "lol for real"],
                'lmao': ["😂 facts", "lmaooo", "that's hilarious"],
                'fr': ["fr fr", "no cap", "straight up"],
                'ngl': ["ngl same", "honestly yeah"],
                'tbh': ["tbh you're right", "real talk"],
                'idk': ["yeah idk either sometimes", "fair enough", "that's valid"],
                'bruh': ["bruh moment fr", "I know right?", "bruh..."],
                'cap': ["no cap detected", "that's facts", "straight truth"],
                'bet': ["bet!", "for sure", "100%"],
                'fam': ["fam I got you", "we're good fam"],
                'rn': ["rn is rough", "I hear you rn", "what's happening rn?"],
                'af': ["that's intense af", "I get it"]
            },
            'acknowledgments': [
                "yeah I get that",
                "totally understand",
                "that makes sense",
                "I hear you",
                "for real",
                "I feel that"
            ],
            'encouragement': [
                "you got this fr 💪",
                "nah you're gonna crush it",
                "honestly you're stronger than you think",
                "keep going, you're doing good",
                "one step at a time fam",
                "you're making moves!"
            ],
            'empathy': [
                "damn that's rough",
                "that sounds hard ngl",
                "appreciate you telling me that",
                "that's gotta be tough",
                "thanks for being real with me"
            ]
        }
    
    def welcome(self):
        print("\n" + "=" * 60)
        typing_effect("🤖 NeuroBot Lite is starting up", delay=0.05)
        time.sleep(0.5)
        print()
        typing_effect("█████████████████████████████████████████████████", delay=0.02)
        print("\n")
        
        welcome_msg = """
        ╔══════════════════════════════════════════════════════╗
        ║                    🧠 NeuroBot Lite                   ║
        ║                                                      ║
        ║          Your AI companion for emotional wellness    ║
        ║          Focus • Stress Relief • Mental Clarity      ║
        ╚══════════════════════════════════════════════════════╝
        """
        print(welcome_msg)
        
        # Get user's name for personalization
        name_prompt = "what should I call you? (or just hit enter): "
        name = input(f"🤖 {name_prompt}").strip()
        if name:
            self.user_name = name
            typing_effect(f"yooo nice to meet you {name}! 🎉")
        else:
            typing_effect("all good! let's get started")
        
        time.sleep(1)
        typing_effect("I'm here to help with stress, focus, whatever you need.")
        typing_effect("think of me as your digital homie who actually gets it 🌟")
        
    def respond(self, user_input):
        user_lower = user_input.lower().strip()
        
        # Handle follow-up responses first
        if self.waiting_for_response:
            response = self._handle_followup(user_input)
            print_bot_message(response)
            self.waiting_for_response = None
            return
        
        # Handle internet slang and casual responses
        slang_response = self._handle_slang(user_lower)
        if slang_response:
            print_bot_message(slang_response)
            return
        
        # Analyze the input
        detected_mood = self.mood_analyzer.analyze(user_input)
        context = self.mood_analyzer.get_context(user_input)
        
        # Update current mood if detected
        if detected_mood:
            self.current_mood = detected_mood
        
        # Generate appropriate response
        response = self._generate_response(user_input, detected_mood, context)
        
        # Log the interaction
        self.conversation_history.append({
            'user': user_input,
            'bot': response,
            'mood': detected_mood,
            'timestamp': datetime.now()
        })
        
        # Deliver response with typing effect
        print_bot_message(response)
        
        # Offer additional help based on mood (but make it more natural)
        if detected_mood and detected_mood != 'neutral':
            self._offer_targeted_help(detected_mood)
    
    def _handle_slang(self, user_input):
        # Handle common internet slang and casual language
        for slang, responses in self.responses['internet_slang'].items():
            if slang in user_input:
                return random.choice(responses)
        
        # Handle very short responses
        if user_input in ['k', 'ok', 'okay', 'cool', 'nice', 'word', 'bet']:
            return random.choice(['cool cool', 'bet', 'word', 'for sure', 'aight'])
        
        if user_input in ['sup', 'yo', 'hey']:
            return random.choice(self.responses['greetings'])
            
        if user_input in ['same', 'mood', 'relatable']:
            return random.choice(['big mood', 'felt that', 'literally same', 'mood fr'])
            
        return None
    
    def _handle_followup(self, user_input):
        user_lower = user_input.lower().strip()
        
        # More flexible yes/no detection
        yes_responses = ['yes', 'y', 'yeah', 'yah', 'yea', 'sure', 'ok', 'okay', 'bet', 'fs', 'for sure', 'down', 'lets go', 'yep', 'mhm', 'uh huh']
        no_responses = ['no', 'n', 'nah', 'nope', 'not really', 'im good', 'maybe later', 'not rn']
        
        is_yes = any(response in user_lower for response in yes_responses)
        is_no = any(response in user_lower for response in no_responses)
        
        if self.waiting_for_response == 'technique_offer':
            if is_yes:
                return self._provide_technique()
            elif is_no:
                return random.choice([
                    "no worries! I'm here if you change your mind",
                    "all good, just lmk if you need anything",
                    "bet, just holler if you want help later"
                ])
            else:
                # They said something else, just respond naturally
                self.waiting_for_response = None
                return self._generate_response(user_input, None, None)
        
        return "hmm not sure what you meant, but we're good!"
    
    def _provide_technique(self):
        if self.current_mood == 'stressed':
            return """aight let's do this quick technique:
            
• breathe in for 4 seconds
• hold it for 4 seconds  
• breathe out for 6 seconds
• repeat like 3-4 times

this literally activates your chill mode, try it rn"""
        
        elif self.current_mood == 'anxious':
            return """ok try this grounding thing:
            
look around and name:
• 5 things you can see
• 4 things you can touch
• 3 things you can hear
• 2 things you can smell
• 1 thing you can taste

helps bring you back to the moment fr"""
        
        elif self.current_mood == 'tired':
            return """quick energy reset:
            
• drink some water rn (like actually do it)
• do 10 jumping jacks or stretch
• step outside or by a window for 2 min
• take 3 deep breaths

sounds basic but it works"""
        
        else:
            return "let me think of something good for your situation... what specifically do you want help with?"
    
    def _generate_response(self, user_input, mood, context):
        user_lower = user_input.lower()
        
        if mood:
            # Mood-specific response
            mood_response = self.suggestion_engine.get_response(mood, context)
            empathy = random.choice(self.responses['empathy'])
            return f"{empathy} {mood_response}"
        
        # Handle greetings more casually
        if any(greeting in user_lower for greeting in ['hi', 'hello', 'hey', 'sup', 'yo']):
            return random.choice(self.responses['greetings'])
        
        # Handle thanks
        if any(word in user_lower for word in ['thank', 'thanks', 'thx', 'ty']):
            return random.choice(["np!", "of course!", "anytime fam", "you got it", "all good"])
        
        # Handle questions more naturally
        if '?' in user_input:
            return self._handle_question(user_input)
        
        # Default casual response
        acknowledgment = random.choice(self.responses['casual_responses'])
        return f"{acknowledgment}. what's on your mind?"
    
    def _handle_question(self, question):
        question_lower = question.lower()
        
        if any(word in question_lower for word in ['how', 'what', 'why', 'when']):
            suggestions = [
                "good question, lemme think...",
                "hmm that's interesting...",
                "yo that's actually deep...",
                "ngl that's a solid question..."
            ]
            base_response = random.choice(suggestions)
            
            # Add contextual help
            if 'stress' in question_lower:
                return f"{base_response} stress usually comes from feeling overwhelmed. try breaking stuff into smaller pieces"
            elif 'focus' in question_lower:
                return f"{base_response} focus gets better with practice. start with like 5-10 min sessions"
            elif 'sleep' in question_lower:
                return f"{base_response} sleep is everything fr. try putting your phone away before bed"
            else:
                return f"{base_response} what part of that do you wanna dig into more?"
        
        return "that's def worth thinking about. what do you think?"
    
    def _offer_targeted_help(self, mood):
        # Make offers more casual and immediate
        time.sleep(0.3)  # Reduced delay
        
        offers = {
            'stressed': "want me to walk you through a quick stress thing?",
            'anxious': "I got some grounding exercises if you're down",
            'tired': "want some energy tips that actually work?",
            'bored': "I got some ideas to mix things up if you want",
            'focused': "you're locked in! want tips to keep that going?"
        }
        
        if mood in offers:
            print(f"💡 {offers[mood]}")
            self.waiting_for_response = 'technique_offer'
    
    def mood_check(self):
        print_separator()
        typing_effect("let's do a quick vibe check! 📊")
        
        moods = ["😤 stressed", "😴 tired", "🎯 focused", "😰 anxious", "😑 bored", "😊 good", "😞 down"]
        
        print("\nhow you feeling rn?")
        for i, mood in enumerate(moods, 1):
            print(f"  {i}. {mood}")
        
        try:
            choice = input("\nenter number (1-7): ").strip()
            if choice.isdigit() and 1 <= int(choice) <= 7:
                selected_mood = moods[int(choice) - 1].split()[1].lower()
                self.current_mood = selected_mood
                
                response = self.suggestion_engine.get_personalized_suggestion(selected_mood)
                print_bot_message(f"thanks for sharing! {response}")
                
                # Log mood check
                self.session_tracker.log_mood_check(selected_mood)
            else:
                print_bot_message("no worries! just tell me how you're doing in your own words")
        except ValueError:
            print_bot_message("that's cool! you can describe your mood however you want")
    
    def show_help(self):
        print_separator()
        help_text = """
        🤖 NeuroBot Commands:
        
        • 'mood' - quick vibe check
        • 'stats' - see your session info
        • 'help' - this menu
        • 'quit' - peace out
        
        💬 or just chat naturally! I help with:
        • stress management
        • focus techniques  
        • energy boosting
        • anxiety relief
        • general wellness stuff
        
        just tell me what's up! 🌟
        """
        print(help_text)
    
    def show_stats(self):
        stats = self.session_tracker.get_session_stats()
        print_separator()
        typing_effect("📊 your session stats:")
        print(f"""
        💬 messages: {len(self.conversation_history)}
        🕐 session time: {stats['duration']}
        🎭 moods: {', '.join(stats['moods']) if stats['moods'] else 'none yet'}
        📈 main mood: {stats['most_common_mood'] or 'no clear pattern'}
        """)
    
    def goodbye(self):
        print_separator()
        farewells = [
            "take care! you got this fr 💪",
            "catch you later! keep being awesome 🌟", 
            "peace out! I'm here whenever 😊",
            "see ya! keep taking care of yourself 🌈"
        ]
        
        name_part = f"{self.user_name}, " if self.user_name else ""
        farewell = random.choice(farewells)
        
        typing_effect(f"thanks for chatting {name_part}{farewell}")
        
        # Save session data
        self.session_tracker.save_session(self.conversation_history)
        typing_effect("\n✅ session saved. have a good one!")