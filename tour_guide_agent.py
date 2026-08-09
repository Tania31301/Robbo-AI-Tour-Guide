import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
import pyttsx3

engine = pyttsx3.init()

data = pd.read_csv("travel_data.csv")

encoders = {}
for col in ["city", "interest", "solo", "recommendation"]:
    le = LabelEncoder()
    data[col] = le.fit_transform(data[col])
    encoders[col] = le

X = data[["city", "interest", "budget", "solo"]]
y = data["recommendation"]

model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

supported_cities = sorted(data["city"].unique())

print("🤖 Hey! I am Robbo, your Europe travel companion!")
print("Created by Tania Sharma.")
print("I help users plan trips across European cities using mood, budget, weather, and interests.")
print("------------------------------------------------")

intro = (
    "Hello! I am Robbo, your Europe travel companion, created by Tania Sharma. "
    "I am excited to help you plan your journey today."
)

engine.say(intro)
engine.runAndWait()

engine.say("First, tell me which European city you want to explore.")
engine.runAndWait()
city = input("Which European city do you want to explore? ").strip().title()

if city not in supported_cities:
    print("\n⚠️ This city is not in my current Europe dataset.")
    print("I will use Berlin as a fallback prototype city.\n")
    city_for_model = "Berlin"
else:
    city_for_model = city

engine.say("Now tell me your budget in euros.")
engine.runAndWait()
budget = int(input("What is your budget (€)? "))

engine.say("How much time do you have for your trip?")
engine.runAndWait()
trip_time = input("How much time do you have? (2 hours/1 day/1 week): ").strip().lower()

engine.say("How are you feeling today?")
engine.runAndWait()
mood = input("How are you feeling today? (happy/excited/stressed/lonely): ").strip().lower()

engine.say("What is the weather like today?")
engine.runAndWait()
weather = input("What is the weather? (sunny/rainy/cold): ").strip().lower()

engine.say("Who are you travelling with?")
engine.runAndWait()
companion = input("Who are you travelling with? (alone/family/friends/partner): ").strip().lower()

engine.say("Now tell me your interests. For example, history, lake, nature, food, or city.")
engine.runAndWait()
interests = input("What are your interests? Example: history,lake,food: ").lower()

interest_list = [x.strip() for x in interests.split(",")]
interest = interest_list[0]

solo = "yes" if companion == "alone" else "no"

city_encoded = encoders["city"].transform([city_for_model])[0]
interest_encoded = encoders["interest"].transform([interest])[0]
solo_encoded = encoders["solo"].transform([solo])[0]

prediction = model.predict([[city_encoded, interest_encoded, budget, solo_encoded]])
recommendation = encoders["recommendation"].inverse_transform(prediction)[0]

extras = []
reasoning = []

outdoor_places = [
    "Müggelsee", "Wannsee", "Tiergarten", "Victoria Park",
    "English Garden", "Isar River", "Alster Lake", "Planten un Blomen",
    "Palmengarten", "Rheinpark", "Großer Garten", "Schlossgarten",
    "Clara-Zetkin Park", "Luxembourg Gardens", "Villa Borghese",
    "Park Guell", "Vondelpark", "Stadtpark", "Petrin Hill",
    "Uetliberg", "Parc du Cinquantenaire", "King's Garden"
]

indoor_fallbacks = {
    "Berlin": "Museum Island",
    "Schwerin": "Schwerin Castle",
    "Munich": "Deutsches Museum",
    "Hamburg": "Miniatur Wunderland",
    "Frankfurt": "Goethe House",
    "Cologne": "Roman-Germanic Museum",
    "Dresden": "Zwinger Palace",
    "Stuttgart": "Mercedes-Benz Museum",
    "Leipzig": "Monument to the Battle of the Nations",
    "Paris": "Louvre Museum",
    "Rome": "Colosseum",
    "Barcelona": "Sagrada Familia",
    "Amsterdam": "Rijksmuseum",
    "Vienna": "Schonbrunn Palace",
    "Prague": "Prague Castle",
    "Zurich": "Swiss National Museum",
    "Brussels": "Atomium",
    "Copenhagen": "National Museum of Denmark"
}

if weather == "rainy" and recommendation in outdoor_places:
    recommendation = indoor_fallbacks.get(city_for_model, "a nearby museum")
    extras.append("rain-friendly indoor alternative")
    reasoning.append("Because the weather is rainy, Robbo changed the recommendation to an indoor attraction.")

if "history" in interest_list:
    extras.append("historical attractions nearby")
if "lake" in interest_list:
    extras.append("lakes and waterfront places")
if "food" in interest_list:
    extras.append("affordable restaurants and cafes")
if "nature" in interest_list:
    extras.append("parks and green spaces")
if "city" in interest_list:
    extras.append("popular city attractions")

if weather == "rainy":
    extras.append("indoor attractions like museums and cafes")
elif weather == "sunny":
    extras.append("outdoor places, parks, and open-air viewpoints")
elif weather == "cold":
    extras.append("warm cafes and indoor attractions")

if companion == "family":
    extras.append("family-friendly places")
elif companion == "friends":
    extras.append("fun and social places")
elif companion == "partner":
    extras.append("romantic walking spots and cozy cafes")
elif companion == "alone":
    extras.append("safe and solo-friendly places")

if mood == "lonely":
    mood_message = "I know travelling alone can feel lonely, but I am here with you like a friend."
elif mood == "stressed":
    mood_message = "You sound stressed. I will choose something peaceful and relaxing."
elif mood == "happy":
    mood_message = "You sound happy today! Let's make this trip even better."
elif mood == "excited":
    mood_message = "Wow! I love your energy. Let's plan something memorable."
else:
    mood_message = "I am happy to help you plan your trip."

if trip_time in ["2 hours", "2hours"]:
    itinerary = "Quick plan: Visit the main attraction, take photos, and enjoy a nearby cafe or relaxing walk."
elif trip_time in ["1 day", "1day"]:
    itinerary = "1-day plan: Morning sightseeing, lunch or cafe break, afternoon exploring, and evening walk."
elif trip_time in ["1 week", "1week"]:
    itinerary = (
        f"7-day {city_for_model} plan:\n"
        "Day 1: Main city attraction\n"
        "Day 2: Historical area\n"
        "Day 3: Nature or park visit\n"
        "Day 4: Museum or indoor activity\n"
        "Day 5: Food and local market area\n"
        "Day 6: Relaxed city walk\n"
        "Day 7: Flexible day based on mood and weather"
    )
else:
    itinerary = "Flexible plan based on your interest, budget, and travel style."

print("\n🤖 Main Recommendation:")
print(recommendation)

print("\n🗺️ Trip Plan:")
print(itinerary)

print("\n✨ Extra Suggestions:")
for item in extras:
    print("-", item)

if reasoning:
    print("\n🧠 Robbo's Reasoning:")
    for item in reasoning:
        print("-", item)

response = (
    f"Hey friend! I'm Robbo, your Europe travel buddy created by Tania Sharma. "
    f"{mood_message} "
    f"I've prepared a trip plan for your visit to {city_for_model}. "
    f"Your budget is {budget} euros. "
    f"You have {trip_time} for your trip. "
    f"The weather is {weather}. "
    f"You are travelling with {companion}. "
    f"Your interests are {', '.join(interest_list)}. "
    f"I recommend {recommendation}. "
)

if extras:
    response += "I also suggest " + ", ".join(extras) + ". "

if reasoning:
    response += " ".join(reasoning) + " "

response += itinerary + " "

if budget == 0:
    response += "Since your budget is zero euros, I will prioritize free places. "

if companion == "alone":
    response += "Since you are travelling alone, I will choose comfortable and solo-friendly places. "

response += (
    "Based on your preferences, I believe this recommendation matches your travel style well. "
    "Thank you for spending time with me today. "
    "I hope your journey becomes a beautiful memory."
)

print("\n💬 Robbo says:")
print(response)

print("\n🤖 Voice Assistant Activated...")
engine.say(response)
engine.runAndWait()