import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
import pyttsx3

latest_response = ""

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


def generate_plan():
    global latest_response

    try:
        city = city_var.get()
        budget = int(budget_entry.get())
        trip_time = time_var.get()
        mood = mood_var.get()
        weather = weather_var.get()
        companion = companion_var.get()

        interests = []
        if history_var.get():
            interests.append("history")
        if lake_var.get():
            interests.append("lake")
        if food_var.get():
            interests.append("food")
        if nature_var.get():
            interests.append("nature")
        if city_interest_var.get():
            interests.append("city")

        if not interests:
            interests.append("city")

        main_interest = interests[0]
        solo = "yes" if companion == "alone" else "no"

        if city in encoders["city"].classes_:
            city_encoded = encoders["city"].transform([city])[0]
        else:
            city_encoded = encoders["city"].transform(["Berlin"])[0]

        interest_encoded = encoders["interest"].transform([main_interest])[0]
        solo_encoded = encoders["solo"].transform([solo])[0]

        prediction = model.predict(
            [[city_encoded, interest_encoded, budget, solo_encoded]]
        )
        recommendation = encoders["recommendation"].inverse_transform(prediction)[0]

        extras = []
        reasoning = []

        outdoor_places = [
            "Müggelsee", "Wannsee", "Tiergarten", "Victoria Park",
            "English Garden", "Isar River", "Alster Lake",
            "Planten un Blomen", "Palmengarten", "Rheinpark",
            "Großer Garten", "Schlossgarten", "Clara-Zetkin Park",
            "Luxembourg Gardens", "Villa Borghese", "Park Guell",
            "Vondelpark", "Stadtpark", "Petrin Hill", "Uetliberg",
            "Parc du Cinquantenaire", "King's Garden"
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
            recommendation = indoor_fallbacks.get(city, "a nearby museum")
            extras.append("rain-friendly indoor alternative")
            reasoning.append(
                "Because the weather is rainy, Robbo changed the recommendation to an indoor attraction."
            )

        if "history" in interests:
            extras.append("historical attractions nearby")
        if "lake" in interests:
            extras.append("lakes and waterfront places")
        if "food" in interests:
            extras.append("affordable restaurants and cafes")
        if "nature" in interests:
            extras.append("parks and green spaces")
        if "city" in interests:
            extras.append("popular city attractions")

        if weather == "rainy":
            extras.append("indoor attractions like museums and cafes")
        elif weather == "sunny":
            extras.append("outdoor places and open-air viewpoints")
        elif weather == "cold":
            extras.append("warm cafes and indoor attractions")

        if companion == "alone":
            extras.append("safe and solo-friendly places")
        elif companion == "family":
            extras.append("family-friendly places")
        elif companion == "friends":
            extras.append("fun and social places")
        elif companion == "partner":
            extras.append("romantic walking spots and cozy cafes")

        if mood == "lonely":
            mood_message = (
                "I know travelling alone can feel lonely, "
                "but I am here with you like a friend."
            )
        elif mood == "stressed":
            mood_message = (
                "You sound stressed. I will choose something peaceful and relaxing."
            )
        elif mood == "happy":
            mood_message = (
                "You sound happy today! Let's make this trip even better."
            )
        elif mood == "excited":
            mood_message = (
                "Wow! I love your energy. Let's plan something memorable."
            )
        else:
            mood_message = "I am happy to help you plan your trip."

        if trip_time == "2 hours":
            itinerary = (
                "Quick plan: Visit the main attraction, take photos, "
                "and enjoy a nearby cafe or relaxing walk."
            )
        elif trip_time == "1 day":
            itinerary = (
                "1-day plan: Morning sightseeing, lunch or cafe break, "
                "afternoon exploring, and evening walk."
            )
        elif trip_time == "1 week":
            itinerary = (
                f"7-day {city} plan:\n"
                "Day 1: Main city attraction\n"
                "Day 2: Historical area\n"
                "Day 3: Nature or park visit\n"
                "Day 4: Museum or indoor activity\n"
                "Day 5: Food and local market area\n"
                "Day 6: Relaxed city walk\n"
                "Day 7: Flexible day based on mood and weather"
            )
        else:
            itinerary = (
                "Flexible plan based on your interest, budget, and travel style."
            )

        latest_response = (
            f"Hey friend! I'm Robbo, your Europe travel buddy created by Tania Sharma.\n\n"
            f"{mood_message}\n\n"
            f"Main Recommendation: {recommendation}\n\n"
            f"Trip Plan:\n{itinerary}\n\n"
            f"Extra Suggestions:\n- " + "\n- ".join(extras)
        )

        if reasoning:
            latest_response += "\n\nRobbo's Reasoning:\n- " + "\n- ".join(reasoning)

        result_box.delete("1.0", tk.END)
        result_box.insert(tk.END, latest_response)

    except Exception as e:
        messagebox.showerror("Error", str(e))


def speak_response():
    global latest_response

    if not latest_response:
        messagebox.showinfo("Robbo", "Please plan a trip first.")
        return

    try:
        voice_engine = pyttsx3.init()
        voice_engine.say(latest_response)
        voice_engine.runAndWait()
    except Exception as e:
        messagebox.showerror("Voice Error", str(e))


root = tk.Tk()
root.title("Robbo - Intelligent Europe Travel Planning Agent")
root.geometry("900x820")
root.configure(bg="#EAF6FF")

title = tk.Label(
    root,
    text="🤖 Robbo - Intelligent Europe Travel Planning Agent",
    font=("Arial", 21, "bold"),
    bg="#EAF6FF"
)
title.pack(pady=10)

subtitle = tk.Label(
    root,
    text="AI Agent for European Tourism | Created by Tania Sharma",
    font=("Arial", 12),
    bg="#EAF6FF"
)
subtitle.pack()

frame = tk.Frame(root, bg="#EAF6FF")
frame.pack(pady=15)

tk.Label(frame, text="City", bg="#EAF6FF").grid(row=0, column=0, sticky="w", pady=4)
city_var = tk.StringVar(value="Berlin")
ttk.Combobox(
    frame,
    textvariable=city_var,
    values=[
        "Berlin", "Schwerin", "Munich", "Hamburg", "Frankfurt",
        "Cologne", "Dresden", "Stuttgart", "Leipzig",
        "Paris", "Rome", "Barcelona", "Amsterdam", "Vienna",
        "Prague", "Zurich", "Brussels", "Copenhagen"
    ],
    width=30
).grid(row=0, column=1)

tk.Label(frame, text="Budget (€)", bg="#EAF6FF").grid(row=1, column=0, sticky="w", pady=4)
budget_entry = tk.Entry(frame, width=33)
budget_entry.insert(0, "0")
budget_entry.grid(row=1, column=1)

tk.Label(frame, text="Trip Time", bg="#EAF6FF").grid(row=2, column=0, sticky="w", pady=4)
time_var = tk.StringVar(value="1 day")
ttk.Combobox(
    frame,
    textvariable=time_var,
    values=["2 hours", "1 day", "1 week"],
    width=30
).grid(row=2, column=1)

tk.Label(frame, text="Mood", bg="#EAF6FF").grid(row=3, column=0, sticky="w", pady=4)
mood_var = tk.StringVar(value="happy")
ttk.Combobox(
    frame,
    textvariable=mood_var,
    values=["happy", "excited", "stressed", "lonely"],
    width=30
).grid(row=3, column=1)

tk.Label(frame, text="Weather", bg="#EAF6FF").grid(row=4, column=0, sticky="w", pady=4)
weather_var = tk.StringVar(value="sunny")
ttk.Combobox(
    frame,
    textvariable=weather_var,
    values=["sunny", "rainy", "cold"],
    width=30
).grid(row=4, column=1)

tk.Label(frame, text="Travelling With", bg="#EAF6FF").grid(row=5, column=0, sticky="w", pady=4)
companion_var = tk.StringVar(value="alone")
ttk.Combobox(
    frame,
    textvariable=companion_var,
    values=["alone", "family", "friends", "partner"],
    width=30
).grid(row=5, column=1)

tk.Label(root, text="Interests", font=("Arial", 13, "bold"), bg="#EAF6FF").pack(pady=5)

history_var = tk.BooleanVar()
lake_var = tk.BooleanVar()
food_var = tk.BooleanVar()
nature_var = tk.BooleanVar()
city_interest_var = tk.BooleanVar()

interest_frame = tk.Frame(root, bg="#EAF6FF")
interest_frame.pack()

tk.Checkbutton(
    interest_frame, text="History", variable=history_var, bg="#EAF6FF"
).grid(row=0, column=0, padx=5)

tk.Checkbutton(
    interest_frame, text="Lake", variable=lake_var, bg="#EAF6FF"
).grid(row=0, column=1, padx=5)

tk.Checkbutton(
    interest_frame, text="Food", variable=food_var, bg="#EAF6FF"
).grid(row=0, column=2, padx=5)

tk.Checkbutton(
    interest_frame, text="Nature", variable=nature_var, bg="#EAF6FF"
).grid(row=0, column=3, padx=5)

tk.Checkbutton(
    interest_frame, text="City", variable=city_interest_var, bg="#EAF6FF"
).grid(row=0, column=4, padx=5)

button = tk.Button(
    root,
    text="🗺️ Plan My Trip",
    command=generate_plan,
    font=("Arial", 14, "bold"),
    bg="#4DA6FF",
    fg="white"
)
button.pack(pady=10)

speak_button = tk.Button(
    root,
    text="🔊 Speak Response",
    command=speak_response,
    font=("Arial", 12, "bold"),
    bg="#8BE28B"
)
speak_button.pack(pady=5)

result_box = tk.Text(root, height=18, width=95)
result_box.pack(pady=10)

result_box.insert(
    "1.0",
    "👋 Hello! I am Robbo, your Europe travel companion.\n"
    "Select your travel preferences and click 'Plan My Trip'.\n"
    "Then click 'Speak Response' if you want Robbo to talk."
)

footer = tk.Label(
    root,
    text="Python | Pandas | Scikit-learn | Decision Tree | Text-to-Speech",
    font=("Arial", 9),
    bg="#EAF6FF"
)
footer.pack(pady=5)

root.mainloop()