#MODULES
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk, ImageSequence
import os
import sys
import subprocess
import customtkinter as ctk
from groq import Groq
import mysql.connector


#FILE HANDLING
try:
    f = open("project.txt","w")
    f.write("=========================================\n")
    f.write("       YOUR  ADVENTURE ITINERARY   \n")
    f.write("=========================================\n")
    f.write("Thank you for choosing our travel app!\n")
    f.write("We hope you have an amazing journey!\n\n")
    f.close()
except:
    print("Error")


#MYSQL
conn = mysql.connector.connect(
    user="your username",
    password="your password",
    database="12b",
    unix_socket="/tmp/mysql.sock"
)

if conn.is_connected():
    print("Connection successful")

cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS project(`S.no` INT(4) AUTO_INCREMENT PRIMARY KEY, Country VARCHAR(25), City VARCHAR(25))")


#DEFINE
count = 0
ctk.set_appearance_mode("Light")
country_buttons = []
city_buttons = []
btn = []
label2 = None
label3 = None   
country_label = None
city_label = None
ai_title_label = None
mood_entry = None
submit_btn = None
ai_response_label = None
ai_photo_references = []
home_btn = []
l = None
spot_buttons = []
spots_title_label= None
updated_ui_text = None
cities_header_label = None
current_row_id = None
ai_city_spots_label = None
bg_canvas = None
btn_frame = None



country_spots = {
    "Italy": [
        {"name": "Colosseum", "image": "colosseum.jpeg"},
        {"name": "Trevi Fountain", "image": "trevi.jpeg"},
        {"name": "Leaning Tower of Pisa", "image": "leaning_tower.jpg"}
    ],
    "UAE": [
        {"name": "Burj Khalifa", "image": "burj_khalifa.jpeg"},
        {"name": "Sheikh Zayed Mosque", "image": "grand_mosque.jpg"},
        {"name": "Museum of the Future", "image": "future_museum.jpeg"}
    ],
    "Switzerland": [
        {"name": "The Matterhorn", "image": "matterhorn.jpeg"},
        {"name": "Lake Geneva", "image": "lake_geneva.jpeg"},
        {"name": "Interlaken", "image": "interlaken.jpeg"}
    ],
    "South Korea": [
        {"name": "Gyeongbokgung Palace", "image": "gyeongbokgung.jpeg"},
        {"name": "N Seoul Tower", "image": "seoul_tower.jpeg"},
        {"name": "Haeundae Beach", "image": "haeundae.jpeg"}
    ],
    "Japan": [
        {"name": "Mount Fuji", "image": "mt_fuji.jpeg"},
        {"name": "Fushimi Inari Shrine", "image": "inari_shrine.jpeg"},
        {"name": "Kinkaku-ji", "image": "golden_pavilion.jpeg"}
    ],
    "Thailand": [
        {"name": "Grand Palace", "image": "grand_palace.jpeg"},
        {"name": "Phi Phi Islands", "image": "phi_phi.jpeg"},
        {"name": "Wat Doi Suthep", "image": "doi_suthep.jpeg"}
    ],
    "China": [
        {"name": "Great Wall of China", "image": "great_wall.jpeg"},
        {"name": "The Forbidden City", "image": "forbidden_city.jpeg"},
        {"name": "The Terracotta Army", "image": "terracotta_army.jpeg"}
    ],
    "India": [
        {"name": "Taj Mahal", "image": "taj_mahal.jpeg"},
        {"name": "Gateway of India", "image": "gateway_india.jpeg"},
        {"name": "Hawa Mahal", "image": "hawa_mahal.jpeg"}
    ],
    "Africa": [
        {"name": "Table Mountain", "image": "table_mountain.jpeg"},
        {"name": "Pyramids of Giza", "image": "pyramids.jpeg"},
        {"name": "Maasai Mara", "image": "maasai_mara.jpeg"}
    ],
    "Maldives": [
        {"name": "Vaadhoo Sea of Stars", "image": "sea_of_stars.jpeg"},
        {"name": "Banana Reef", "image": "banana_reef.jpeg"},
        {"name": "Malé Friday Mosque", "image": "male_mosque.jpeg"}
    ],
    "Georgia": [
        {"name": "Narikala Fortress", "image": "narikala.jpeg"},
        {"name": "Gergeti Trinity Church", "image": "gergeti_church.jpeg"},
        {"name": "Uplistsikhe Cave Town", "image": "uplistsikhe.jpeg"}
    ],
    "Spain": [
        {"name": "Sagrada Família", "image": "sagrada_familia.jpeg"},
        {"name": "The Alhambra", "image": "alhambra.jpeg"},
        {"name": "Plaza de España", "image": "plaza_espana.jpeg"}
    ],
    "Greece": [
        {"name": "The Acropolis", "image": "acropolis.jpeg"},
        {"name": "Santorini Caldera", "image": "santorini_caldera.jpeg"},
        {"name": "Meteora Monasteries", "image": "meteora.jpeg"}
    ],
    "Indonesia": [
        {"name": "Ubud Monkey Forest", "image": "monkey_forest.jpeg"},
        {"name": "Tanah Lot Temple", "image": "tanah_lot.jpeg"},
        {"name": "Borobudur Temple", "image": "borobudur.jpeg"}
    ],
    "Vietnam": [
        {"name": "Ha Long Bay", "image": "ha_long_bay.jpeg"},
        {"name": "Hội An Ancient Town", "image": "hoi_an_town.jpeg"},
        {"name": "Cu Chi Tunnels", "image": "cu_chi_tunnels.jpeg"}
    ],
    "France": [
        {"name": "Eiffel Tower", "image": "eiffel_tower.jpeg"},
        {"name": "Louvre Museum", "image": "louvre.jpeg"},
        {"name": "Palace of Versailles", "image": "versailles.jpeg"}
    ],
    "Germany": [
        {"name": "Neuschwanstein Castle", "image": "neuschwanstein.jpeg"},
        {"name": "Brandenburg Gate", "image": "brandenburg_gate.jpeg"},
        {"name": "Cologne Cathedral", "image": "cologne_cathedral.jpeg"}
    ],
    "USA": [
        {"name": "Statue of Liberty", "image": "statue_of_liberty.jpeg"},
        {"name": "Grand Canyon", "image": "grand_canyon.jpeg"},
        {"name": "Times Square", "image": "times_square.jpeg"}
    ],
    "Sweden": [
        {"name": "Gamla Stan", "image": "gamla_stan.jpeg"},
        {"name": "Vasa Museum", "image": "vasa_museum.jpeg"},
        {"name": "Icehotel Jukkasjärvi", "image": "icehotel.jpeg"}
    ],
    "Canada": [
        {"name": "Niagara Falls", "image": "niagara_falls.jpeg"},
        {"name": "Banff National Park", "image": "banff_park.jpeg"},
        {"name": "CN Tower", "image": "cn_tower.jpeg"}
    ],
    "Singapore": [
        {"name": "Gardens by the Bay", "image": "gardens_by_the_bay.jpeg"},
        {"name": "Marina Bay Sands", "image": "marina_bay_sands.jpeg"},
        {"name": "Universal Studios", "image": "universal_studios.jpeg"}
    ],
    "Iceland": [
        {"name": "The Blue Lagoon", "image": "blue_lagoon.jpeg"},
        {"name": "Gullfoss Waterfall", "image": "gullfoss.jpeg"},
        {"name": "Reynisfjara Black Beach", "image": "black_beach.jpeg"}
    ],
    "Peru": [
        {"name": "Machu Picchu", "image": "machu_picchu.jpeg"},
        {"name": "Huacachina Oasis", "image": "huacachina.jpeg"},
        {"name": "Rainbow Mountain", "image": "rainbow_mountain.jpeg"}
    ],
    "Norway": [
        {"name": "Geirangerfjord", "image": "geirangerfjord.jpeg"},
        {"name": "Lofoten Islands", "image": "lofoten.jpeg"},
        {"name": "The Northern Lights", "image": "northern_lights.jpeg"}
    ]
}

 #---------------------------------------------------------------------------------------------------AI-------------------------------------------------------------------------------------------------------------------   
#FACTS ABT THE IMAGES:
def explore_spot_details(spot_name, country_name):
    global spot_buttons, spots_title_label

    for btn_item in spot_buttons:
        btn_item.destroy()
    spot_buttons.clear()

    spots_title_label.configure(text=f"🤖 Fetching insights about {spot_name}...", font=('Georgia', 18, 'italic'))
    root.update()

    prompt = f"""
    Give me exactly 3 bullet-point facts ONLY about {spot_name} in {country_name}.
    
    STRICT RULES:
    1. Do NOT mention, suggest, or list any other countries or locations.
    2. Focus ONLY on facts about {spot_name}.
    3. Format every fact as a bullet point starting with '•'.
    4. Keep it brief and engaging.
    """
    try:
        facts_text = get_ai_recommendation(f"Give me exactly one single, fascinating, short sentence about the history of {spot_name} in {country_name}. Do not include introductory text, headers, or bullet points. Keep it under 25 words.")
    except:
        facts_text = "• An iconic landmark!\n• Rich in history.\n• Loved by travelers worldwide!"

    updated_ui_text = f"✨ Facts About {spot_name}:\n\n{facts_text}\n\n👉 Would you like to visit any other cities in {country_name}?"
    spots_title_label.configure(text=updated_ui_text, font=('Arial', 25, 'bold'), justify="left", wraplength=900)
    spots_title_label.pack(anchor="w", padx=30, pady=10)





#AI IMPORTING
groq_client = Groq(api_key="your API key")

def run_ai_search():
    global mood_entry, ai_response_label, current_page_frame, ai_photo_references
    
    user_text = mood_entry.get()
    if not user_text.strip():
        ai_response_label.config(text="Please type something about your vibe first!")
        return
        
    ai_response_label.config(text="🤖 Consulting our global travel crystal ball...")
    
    for widget in current_page_frame.winfo_children():
        if isinstance(widget, tk.Frame) and getattr(widget, 'is_image_container', False):
            widget.destroy()
            
    ai_photo_references.clear()  
    root.update()
    

    ai_result = get_ai_recommendation(user_text)
    ai_response_label.config(text=ai_result)
    
    img_container_frame = tk.Frame(current_page_frame, bg="lightpink")
    img_container_frame.is_image_container = True
    img_container_frame.pack(pady=10)
    

    for country in country_guidebook.keys():
        if country.lower() in ai_result.lower():
            try:
                img_path = os.path.join(current_folder, "static", f"{country}.jpeg")
                
                pil_img = Image.open(img_path)
                ctk_country_img = ctk.CTkImage(light_image=pil_img, size=(200, 130))
                ai_photo_references.append(ctk_country_img)
                
                #CREATE THE IMAGE AS A BUTTON!
                single_btn = ctk.CTkButton(
                    master=img_container_frame,
                    text=f"Explore {country}",
                    text_color="#4a2c40",
                    image=ctk_country_img,
                    compound="top",
                    fg_color="transparent",     
                    hover_color="#e0b3c5",      
                    command=lambda c=country: explore_country(c)
                )
                single_btn.pack(side="left", padx=10) 
                
            except Exception as e:
                print(f"Could not load image button for {country}: {e}")

def get_ai_recommendation(user_mood_input):
    available_countries = list(country_guidebook.keys())
    
    prompt = f"""
    You are a friendly, enthusiastic AI Travel Assistant for our app. 
    The user is telling you their current mood or travel goals: "{user_mood_input}"
    
    Based ONLY on their mood, pick the top 5 best matches from this list of available destinations: {available_countries}.
    
    Write a short, exciting response (2-3 sentences max) explaining why those choices perfectly match their vibe today!
    """
    
    try:
        completion = groq_client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"Oops! Groq couldn't connect: {e}"
#------------------------------------------------------------------------------------------------AI SUGGEST COUNTRIES----------------------------------------------------------------------------------------
#AI OPENING IN SCREEN
current_page_frame = None

def open_ai_planner():
    global current_page_frame, mood_entry, ai_response_label, menu_is_open
    
    label1.pack_forget()
    button.pack_forget()
    gif_label.pack_forget()
    
    if current_page_frame and current_page_frame.winfo_exists():
        current_page_frame.destroy()
    if label2 is not None:
        label2.pack_forget()
    if label3 is not None:
        label3.pack_forget()
    if country_label is not None:
        country_label.pack_forget()
    for btn in country_buttons:
        btn.pack_forget()
    for btn in city_buttons:
        btn.pack_forget()
    if city_label is not None:
        city_label.pack_forget()
    if home_btn != []:
        home_btn.pack_forget()
    if l is not None:
        l.pack_forget()
    if spots_title_label is not None:
        spots_title_label.pack_forget()

    if current_page_frame:
        current_page_frame.destroy()
        
    if menu_is_open:
        toggle_sidebar()

    if 'grid_container' in globals() and grid_container.winfo_exists():
            grid_container.destroy()

    current_page_frame = ctk.CTkFrame(master=root, fg_color="lightpink")
    current_page_frame.pack(fill="both", expand=True, pady=20)

    tk.Label(current_page_frame, text="✨ AI Travel Matchmaker ✨\nHow are you feeling?", 
             font=('Georgia', 24, 'italic'), bg="lightpink", fg="#4a2c40").pack(pady=15)

    mood_entry = ctk.CTkEntry(master=current_page_frame, placeholder_text="Describe your mood...", width=450, height=35)
    mood_entry.pack(pady=10)

    ctk.CTkButton(master=current_page_frame, text="Discover Destination", fg_color="lightblue", 
                  text_color="black", corner_radius=25, command=run_ai_search).pack(pady=10)

    ai_response_label = tk.Label(current_page_frame, text="", font=('Arial', 20), 
                                 bg="lightpink", fg="#4a2c40", wraplength=550)
    ai_response_label.pack(pady=15)
    toggle_btn.lift()

#-------------------------------------------------------------------------------------------------COUNTRIES-----------------------------------------------------------------------------------
#COUNTRIES - 24
country_guidebook = {
    "Italy": ["Rome", "Venice", "Florence", "Milan"],
    "UAE": ["Dubai", "Abu Dhabi", "Sharjah"],
    "Switzerland": ["Zurich", "Geneva", "Lucerne"],
    "South Korea": ["Seoul", "Busan", "Incheon"],
    "Japan": ["Tokyo", "Kyoto", "Osaka"],
    "Thailand": ["Bangkok", "Phuket", "Chang Mai"],
    "China": ["Beijing", "Shanghai", "Guangzhou"],
    "India": ["Delhi", "Mumbai", "Bangalore"],
    "Africa": ["Cape Town", "Cairo", "Nairobi", "Marrakesh"],
    "Maldives": ["Malé", "Maafushi", "Hulhumalé"],
    "Georgia": ["Tbilisi", "Batumi", "Kutaisi"],
    "Spain": ["Madrid", "Barcelona", "Seville", "Valencia"],
    "Greece": ["Athens", "Santorini", "Mykonos", "Thessaloniki"],
    "Indonesia": ["Bali", "Jakarta", "Yogyakarta"],
    "Vietnam": ["Hanoi", "Ho Chi Minh City", "Da Nang", "Hoi An"],
    "France": ["Paris", "Nice", "Lyon", "Marseille"],
    "Germany": ["Berlin", "Munich", "Frankfurt", "Hamburg"],
    "USA": ["New York", "Los Angeles", "Chicago", "Miami"],
    "Sweden": ["Stockholm", "Gothenburg", "Malmö"],
    "Canada": ["Toronto", "Vancouver", "Montreal", "Banff"],
    "Singapore": ["Singapore City", "Sentosa"],
    "Iceland": ["Reykjavík", "Akureyri", "Vík"],
    "Peru": ["Lima", "Cusco", "Arequipa"],
    "Norway": ["Oslo", "Bergen", "Tromsø"]
}
menu_is_open = False


#TRIAL FOR IMAGE BTN.
def hi(btnimg):
    global label2, label3, city_label, l
    l= tk.Label(root, text= "The venues that you can visit in Rome are: ", font = ('Georgia', 50, 'italic underline'),bg = "lightpink",fg="#4a2c40")
    
    l.pack()
    if city_label is not None:
        city_label.pack_forget()
    btnimg.pack_forget()    

#------------------------------------------------------------------------------------------------SIDEBAR CREATION--------------------------------------------------------------------------------------------    
#CREATE SIDEBAR:
def toggle_sidebar():
    global toggle_btn
    global menu_is_open
    if menu_is_open: 
        sidebar_frame.place_forget()
        toggle_btn.configure(bg_color="lightpink")
        menu_is_open = False
    else:
        sidebar_frame.place(x=0, y=0, relheight=1.0, relwidth=0.25)
        sidebar_frame.lift()
        toggle_btn.lift()
        toggle_btn.configure(bg_color="lightblue")
        menu_is_open = True

#-------------------------------------------------------------------------------------------------------GO BACK----------------------------------------------------------------------------------------------------
# GO BACK

def back():
    global label1, button, gif_label
    if menu_is_open:
        toggle_sidebar()
    toggle_btn.lift()
    
    # 1. Clear everything currently on screen
    for widget in root.winfo_children():
        if widget not in (sidebar_frame, toggle_btn):
            widget.destroy()

    # 2. Re-create opening screen elements fresh
    gif_label = tk.Label(root, bg="lightpink", width=600, height=430)
    gif_label.pack(pady=10)
    animate(0)

    label1 = tk.Label(
        root, 
        text="Hello Everyone!!\nThank you for choosing to begin your adventure with us. We hope you have a wonderful time", 
        font=('Georgia', 30, 'italic'), 
        bg="lightpink"
    )
    label1.pack()

    button = modify_button("Click Me!", say_hi)
    button.pack()


#----------------------------------------------------------------------------------------------------WLCM SCREEN-------------------------------------------------------------------------------------------------------
#WELCOME SCREEN

def say_hi():
    global label2, label3, grid_container, ai_photo_references

    # 1. Wipe all main content from the root window safely
    for widget in root.winfo_children():
        if widget not in (sidebar_frame, toggle_btn):
            widget.destroy()

    # 2. Re-create the welcome screen text fresh
    label2 = tk.Label(
        root, 
        text="We are so excited to go on this journey with you!", 
        font=('Georgia', 50, 'italic underline'), 
        bg="lightpink", 
        fg="#4a2c40"
    )
    label2.pack()

    label3 = tk.Label(
        root, 
        text="Please choose the country you'd like to visit: ", 
        font=('Georgia', 35, 'italic'), 
        bg="lightpink"
    )
    label3.pack(anchor='w')

    grid_container = tk.Frame(root, bg="lightpink")
    grid_container.pack(expand=True, fill="both", padx=20, pady=10)

    NUM_COLUMNS = 6
    for col in range(NUM_COLUMNS):
        grid_container.columnconfigure(col, weight=1)
        
    country_emojis = {
    "Italy": "🇮🇹", "UAE": "🇦🇪", "Switzerland": "🇨🇭", "South Korea": "🇰🇷",
    "Japan": "🇯🇵", "Thailand": "🇹🇭", "China": "🇨🇳", "India": "🇮🇳",
    "Africa": "🌍", "Maldives": "🇲🇻", "Georgia": "🇬🇪", "Spain": "🇪🇸",
    "Greece": "🇬🇷", "Indonesia": "🇮🇩", "Vietnam": "🇻🇳", "France": "🇫🇷",
    "Germany": "🇩🇪", "USA": "🇺🇸", "Sweden": "🇸🇪", "Canada": "🇨🇦",
    "Singapore": "🇸🇬", "Iceland": "🇮🇸", "Peru": "🇵🇪", "Norway": "🇳🇴"
}
    ai_photo_references.clear()
    for index, country in enumerate(country_guidebook.keys()):
        # Base setup: Standard text button parameters act as our automatic fallback
        btn = ctk.CTkButton(
            master=grid_container, 
            text=f"{country_emojis.get(country, '✈️')} {country}",
            font=('arial', 14, 'bold'),
            fg_color="lightblue",
            text_color="black",
            corner_radius=25,
            width=200,
            height=45,
            command=lambda c=country: explore_country(c)
        )
        try:
            img_path = os.path.join(current_folder, "static", f"{country}.jpeg")
            if not os.path.exists(img_path):
                img_path = os.path.join(current_folder, "static", f"{country}.jpg")
            pil_img = Image.open(img_path)
            ctk_country_img = ctk.CTkImage(light_image=pil_img, size=(220, 135))
            ai_photo_references.append(ctk_country_img)
            
            btn.configure(
                image=ctk_country_img, 
                compound="top", 
                fg_color="transparent", 
                hover_color="#e0b3c5",
                text_color="#4a2c40",
                height=145, 
                corner_radius=15
            )
        except Exception as e:
            print(f"Could not load welcome image for {country}: {e}")

        row_pos = index // NUM_COLUMNS
        col_pos = index % NUM_COLUMNS
        btn.grid(row=row_pos, column=col_pos, padx=8, pady=6, sticky="nsew")
        country_buttons.append(btn)
            
    button.pack_forget()
    label1.pack_forget()
    gif_label.pack_forget()

#-----------------------------------------------------------------------------------------------------COUNTRIES BTN------------------------------------------------------------------------------------------------------------------
#COUNTRIES BTN
def explore_country(country_name):
    global label2, label3, country_label, grid_container, spots_title_label, count, spot_buttons
    count += 1
    try:
        global current_row_id 
        cursor.execute(f"INSERT INTO project(Country) VALUES ('{country_name.upper()}')")
        conn.commit()
        
        # 🟢 Capture the exact unique ID of the row MySQL just created
        current_row_id = cursor.lastrowid 
    except Exception as e:
        print(f"Database insertion failed: {e}")

        
    try:
        f = open("project.txt", "a")
        f.write(f"-----------------------------------------\n")
        f.write(f"📍 DESTINATION {count}\n")
        f.write(f"   Country: {country_name.upper()}\n")
        f.close()
    except Exception as e:
        print("Error occurred writing to file")

   
    if label2 is not None:
        label2.pack_forget()
    if label3 is not None:
        label3.pack_forget()
    
    if 'grid_container' in globals() and grid_container.winfo_exists():
        grid_container.destroy()
            
    country_buttons.clear()
    spot_buttons.clear()
        
    cities = country_guidebook[country_name]
    
    country_label = tk.Label(root, text=f"Welcome to {country_name}!\n Here are the most famous cities and spots:", font=('Georgia', 30, 'italic'), bg="lightpink")
    country_label.pack(pady=10)

    # CITY BTN  
    for city in cities:
        city_btn = ctk.CTkButton(
            master=root,
            text=f"Visit {city}",
            font=('arial', 20),
            fg_color="lightgreen",  
            text_color="black",
            corner_radius=25,
            command=lambda c=city: explore_city(c)  
        )
        city_btn.pack(pady=5, anchor="w", padx=30)
        city_buttons.append(city_btn)

    # Initialize the spots title label here so explore_spot_details can use it!
    spots_title_label = tk.Label(root, text="✨ Popular Tourist Hotspots (Click to discover AI insights):", font=('Georgia', 18, 'bold'), bg="lightpink", fg="#4a2c40")
    spots_title_label.pack(pady=10)

    spots_container = tk.Frame(root, bg="lightpink")
    spots_container.pack(fill="x", padx=40, pady=5)

    spots_data = country_spots.get(country_name, [])
    
    for idx, spot in enumerate(spots_data):
        spots_container.columnconfigure(idx, weight=1)

        spot_btn = ctk.CTkButton(
            master=spots_container,
            text=spot["name"],
            font=('arial', 14, 'bold'),
            fg_color="lightblue",
            text_color="black",
            corner_radius=15,
            width=180,
            height=45,
            command=lambda s=spot["name"]: explore_spot_details(s, country_name)
        )

        try:
            base_name, _ = os.path.splitext(spot["image"]) 
            
            img_path = os.path.join(current_folder, "static", f"{base_name}.jpeg")
            if not os.path.exists(img_path):
                img_path = os.path.join(current_folder, "static", f"{base_name}.jpg")
                
            pil_img = Image.open(img_path)
            ctk_spot_img = ctk.CTkImage(light_image=pil_img, size=(520, 450)) # Adjusted size to prevent overflow
            ai_photo_references.append(ctk_spot_img) 

            spot_btn.configure(
                image=ctk_spot_img,
                compound="top",
                fg_color="transparent",
                hover_color="#e0b3c5",
                text_color="#4a2c40",
                height=220,
                corner_radius=12
            )
        except Exception as e:
            print(f"Could not load spot image for {spot['name']}: {e}")
            
        spot_btn.grid(row=0, column=idx, padx=15, pady=5, sticky="n")
        spot_buttons.append(spot_btn) # crucial link added here
#---------------------------------------------------------------------------------------------------------TO SELECT CITY--------------------------------------------------------------------------------------------------------------

#INSIDE THE CITY BTN
def explore_city(city_name):
    global label2, label3, country_label,city_label, home_btn, spots_title_label, cities_header_label, current_row_id

    try:
        f = open("project.txt", "a")
        f.write(f"   City:    {city_name}\n")
        f.write(f"-----------------------------------------\n\n")
        f.close()
    except Exception as e:
        print("Error occured")

        
    try:
        if current_row_id is not None:
            cursor.execute(f"UPDATE project SET City = '{city_name.upper()}' WHERE `S.no` = {current_row_id}")
            conn.commit()
        else:
            cursor.execute(f"INSERT INTO project(City) VALUES ('{city_name.upper()}')")
            conn.commit()
            current_row_id = cursor.lastrowid
    except Exception as e:
        print(f"Database city update failed: {e}")
        

 # Change your old 'if' block to this nested version:
    if cities_header_label is not None:
        try:
            if cities_header_label.winfo_exists():
                cities_header_label.pack_forget()
        except:
            pass
    if 'spots_title_label' in globals() and spots_title_label is not None:
        try:
            if spots_title_label.winfo_exists():
                spots_title_label.pack_forget()
        except:
            pass
        
    if 'grid_container' in globals() and grid_container.winfo_exists():
        grid_container.destroy()
    for widget in root.winfo_children():
        if widget == sidebar_frame or widget == button or widget == toggle_btn:
            continue
        if isinstance(widget, tk.Frame) and widget != sidebar_frame:
            widget.destroy()
        if isinstance(widget, tk.Label) and ("Welcome to" in widget.cget("text") or "famous tourist spots" in widget.cget("text")):
            try:
                text_content = widget.cget("text")
                if "Welcome to" in text_content or "famous tourist spots" in text_content:
                    widget.destroy()
            except:
                pass

    if country_label is not None:
        country_label.pack_forget()
    for btn in city_buttons:
        btn.pack_forget()

    city_label = tk.Label(root, text=f"Pack your bags! We are heading to {city_name}!", font=('arial', 40, 'bold'), bg="lightpink")
    city_label.pack(padx=30,pady=30)
#-------------------------------------------------------------------------------------------AFTER SELECTION OF CITY-----------------------------------------------------------------------------------------------------------------

    # 🟢 Loading Indicator for AI
    ai_city_spots_label = tk.Label(root, text=f"🤖 Asking AI for top 5 places to visit in {city_name}...", font=('Georgia', 16, 'italic'), bg="lightpink", fg="#4a2c40", justify="left",anchor="w", wraplength=800)
    ai_city_spots_label.pack(anchor= "w",fill="x",padx=30, pady=10)
    root.update()

    # 🟢 Fetch 5 spots using AI
    prompt = f"""
    List the top 5 must-visit attractions/places in {city_name}.
    STRICT RULES:
    1. Do NOT write introductory or concluding text.
    2. Format strictly as a numbered list from 1 to 5 with a very brief explanation for each place.
    3. Keep the total response short and clear.
    """
    try:
        completion = groq_client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )
        places_list = completion.choices[0].message.content
    except Exception as e:
        print(f"Groq Error: {e}")
        places_list = f"1. Historical Landmark\n2. Famous City Square\n3. Local Market\n4. National Museum\n5. Scenic Viewpoint"
        
    ai_city_spots_label.configure(
        text=f"✨ Top 5 Places to Visit in {city_name}:\n\n{places_list}",
        font=('Arial', 16, 'bold')
    )

    #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    #IMAGE AS BTN:
    icon_file = Image.open(os.path.join(current_folder, "static", "Travel.jpg"))
    btn_icon = ctk.CTkImage(light_image=icon_file, size=(300, 250))
    home_btn = ctk.CTkButton(
        master=root,
        text=" CHOOSE MORE COUNTRIES??🌍",
        image=btn_icon,
        compound="bottom",        
        fg_color="transparent",
        text_color="black",
        command=say_hi
    )
    home_btn.pack(anchor='w', padx=10, pady=10)

#--------------------------------------------------------------------------------------------------MAKE MY TRIP------------------------------------------------------------------------------------------------------------


# AI PART OF IT:
def generate_trip_itinerary(country_entry, days_entry, budget_entry, cuisine_entry, output_text):
    country = country_entry.get().strip()
    days = days_entry.get().strip()
    budget = budget_entry.get().strip()
    cuisine = cuisine_entry.get().strip() or "Local specialties"

    if not country or not days or not budget:
        output_text.delete("1.0", "end")
        output_text.insert("1.0", "⚠️ Please fill in all fields (Country, Days, and Budget).")
        return

    output_text.delete("1.0", "end")
    output_text.insert("1.0", f"🤖 Crafting your {days}-day itinerary for {country}... Please wait...\n")
    root.update()

    prompt = f"""
    You are an expert travel planner. Create a clean, beautifully formatted {days}-day itinerary for {country} with a total budget of {budget}.

    FORMATTING RULES FOR TEXT FILE DISPLAY:
    1. DO NOT ever use markdown characters like asterisks (**), dashes (|), or headers (##).
    2. Use '┌', '─', '┐', '│', '└', '┘' to wrap section headers in clean ASCII box borders.
    3. Use '────────────────────────────────────────────────────' as section dividers.
    4. Use unicode symbols like ❖, ✦, ➢, or 📍 for bullet points.
    5. Under 'Quick Day-by-Day Plan', EACH day MUST be exactly 2 lines long:
       Line 1: Morning & Afternoon activities with costs.
       Line 2: Evening activity & Dinner spot with costs.

    FORMAT STRUCTURE:
    ┌──────────────────────────────────────────────────
    │          BUDGET BREAKDOWN  
    └──────────────────────────────────────────────────
    ❖ [List budget items]
    ❖ [Show expected total budget]


    ────────────────────────────────────────────────────
    📍 QUICK DAY-BY-DAY PLAN
    ────────────────────────────────────────────────────
    Day 1:
    [Line 1 - Morning/Afternoon]
    [Line 2 - Evening/Dinner spot matching {cuisine}]

    Day 2:
    [Line 1 - Morning/Afternoon]
    [Line 2 - Evening/Dinner spot matching {cuisine}]

    ────────────────────────────────────────────────────
    ✦ ESSENTIAL TIPS
    ────────────────────────────────────────────────────
    ➢ [3 quick tips including top food recommendations]
    """

    try:
        completion = groq_client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        itinerary = completion.choices[0].message.content
        itinerary = itinerary.replace("**", "")
        header = (
            "====================================================\n"
            "          🌍 YOUR CUSTOM TRAVEL ITINERARY ✈️          \n"
            f"          Destination: {country.upper()}          \n"
            f"          Duration: {days} Days | Budget: {budget}\n"
            f"          Cuisine Vibe: {cuisine.capitalize()}\n"
            "====================================================\n\n"
        )

        full_content = header + itinerary

        # Save to text file
        with open("itinerary.txt", "w", encoding="utf-8") as f:
            f.write(full_content)
            
    except Exception as e:
        itinerary = f"Error connecting to Groq AI: {e}"

    output_text.delete("1.0", "end")
    output_text.insert("1.0", itinerary)
    
#FOR THE TKINTER SCREEN
def makemytrip():
    global current_page_frame, menu_is_open

    label1.pack_forget()
    button.pack_forget()
    gif_label.pack_forget()

    for widget in root.winfo_children():
        if widget not in (sidebar_frame, toggle_btn):
            widget.destroy()

    if menu_is_open:
        toggle_sidebar()

    current_page_frame = ctk.CTkFrame(master=root, fg_color="lightpink")
    current_page_frame.pack(fill="both", expand=True, pady=15, padx=30)

    tk.Label(
        current_page_frame, 
        text="✨ AI Trip Planner ✨", 
        font=('Georgia', 26, 'bold'), 
        bg="lightpink", 
        fg="#4a2c40"
    ).pack(pady=(10, 15))

    form_frame = tk.Frame(current_page_frame, bg="lightpink")
    form_frame.pack(pady=5)

    tk.Label(form_frame, text="Country:", font=('Arial', 13, 'bold'), bg="lightpink", fg="#4a2c40").grid(row=0, column=0, padx=6, pady=5)
    country_entry = ctk.CTkEntry(master=form_frame, placeholder_text="e.g. UAE", width=160, font=('Arial', 13))
    country_entry.grid(row=0, column=1, padx=8, pady=5)

    tk.Label(form_frame, text="Days:", font=('Arial', 13, 'bold'), bg="lightpink", fg="#4a2c40").grid(row=0, column=2, padx=6, pady=5)
    days_entry = ctk.CTkEntry(master=form_frame, placeholder_text="e.g. 4", width=80, font=('Arial', 13))
    days_entry.grid(row=0, column=3, padx=8, pady=5)

    tk.Label(form_frame, text="Budget in dollars:", font=('Arial', 13, 'bold'), bg="lightpink", fg="#4a2c40").grid(row=0, column=4, padx=6, pady=5)
    budget_entry = ctk.CTkEntry(master=form_frame, placeholder_text="e.g. $2000", width=120, font=('Arial', 13))
    budget_entry.grid(row=0, column=5, padx=8, pady=5)

    tk.Label(form_frame, text="Cuisine:", font=('Arial', 13, 'bold'), bg="lightpink", fg="#4a2c40").grid(row=0, column=6, padx=6, pady=5)
    cuisine_entry = ctk.CTkEntry(master=form_frame, placeholder_text="e.g. Italian, Vegan, Local", width=160, font=('Arial', 13))
    cuisine_entry.grid(row=0, column=7, padx=8, pady=5)

    ctk.CTkButton(
        master=current_page_frame, 
        text="✨ Generate Itinerary", 
        fg_color="lightblue", 
        text_color="#4a2c40", 
        hover_color="#a1d6e2",
        corner_radius=25, 
        width=220,
        height=40,
        font=('Arial', 15, 'bold'),
        command=lambda: generate_trip_itinerary(country_entry, days_entry, budget_entry, cuisine_entry, output_text)
    ).pack(pady=15)

    ctk.CTkButton(
        master=btn_frame, 
        text="📄 Open in Text Editor", 
        fg_color="lightgreen", 
        text_color="black", 
        hover_color="#b2e2b2",
        corner_radius=25, 
        width=200,
        height=40,
        font=('Arial', 14, 'bold'),
        command=open_itinerary_in_notepad
    ).pack(side="left", padx=10)
    

    output_text = ctk.CTkTextbox(
        master=current_page_frame, 
        font=('Arial', 15),
        text_color="#2b1a26",
        fg_color="#fff5f8",
        border_color="#4a2c40",
        border_width=2,
        corner_radius=15,
        wrap="word"
    )
    output_text.pack(pady=(5, 15), padx=20, fill="both", expand=True)
    
    toggle_btn.lift()

#---------------------------------------------------------------------------------------------------OPEN THE FILE------------------------------------------------------------------------------------------------------------

def open_itinerary_in_notepad():
    itinerary_file = "itinerary.txt"
    
    # Check if file exists before trying to open it
    if os.path.exists(itinerary_file):
        if sys.platform == "darwin":
            subprocess.run(["open", itinerary_file])

    else:
        print("No itinerary file found to open!")

        
#-----------------------------------------------------------------------------------------------------------WLCM GIF------------------------------------------------------------------------------------------------------------
    
#FOR WLCM GIF
def animate(frame_index):
    try:
        if 'gif_label' in globals() and gif_label is not None and gif_label.winfo_exists():
            frame = frames[frame_index]
            gif_label.config(image=frame)
            root.after(50, animate, (frame_index + 1) % len(frames))
    except Exception as e:
        pass

    
#CLICK ME BTN IN WLCM SCREEN
def modify_button(text, command):
    return ctk.CTkButton(
        master=root, 
        text=text, 
        command=command,
        font=('Georgia', 20), 
        fg_color="lightblue",       
        text_color="black",         
        hover_color="#a1d6e2",      
        corner_radius=25,       
        width=160,
        height=50
    )


#ROOT SCREEN
root = tk.Tk()
root.geometry("1100x750")
root.title("Project")
root.configure(
    bg="lightpink",
    bd=16,                                 
    relief="groove",                        
    highlightcolor="red",                
    highlightbackground="red"         
)


#CREATE SIDEBAR
sidebar_frame = ctk.CTkFrame(master=root, fg_color="lightblue", width=0,border_width=10, border_color="#4a2c40", corner_radius=0) 


tk.Label(sidebar_frame, text="Menu", font=("Arial", 30), bg="lightblue", fg="black").pack(pady=10)


current_folder = os.path.dirname(os.path.abspath(__file__))

#FOR IMG IN SIDEBAR
image_path = os.path.join(current_folder, "static", "Sidebar image.jpg")                          
pil_image = Image.open(image_path)                        
ctk_sidebar_image = ctk.CTkImage(light_image=pil_image, size=(250, 90))
image_label = ctk.CTkLabel(
    master=sidebar_frame, 
    image=ctk_sidebar_image, 
    text=""
)

image_label.pack(pady=(15, 10))


#HOME BTN IN SIDEBAR
ctk.CTkButton(
    sidebar_frame,
    text="🏠Home",
    fg_color="lightgreen",
    text_color="black",
    command = back
).pack(pady=5)

ctk.CTkButton(
    sidebar_frame, 
    text="✨ AI Suggest My Trip", 
    fg_color="#4a2c40", 
    text_color="white", 
    hover_color="#633c56",
    command=open_ai_planner
).pack(pady=5)

ctk.CTkButton(
    sidebar_frame, 
    text="✨ AI Plan My Trip", 
    fg_color="#4a2c40", 
    text_color="white", 
    hover_color="#633c56",
    command=makemytrip
).pack(pady=5)



#CREATE BTN FOR SIDEBAR
toggle_btn = ctk.CTkButton(
    master=root, 
    text="☰", 
    width=40, 
    command=toggle_sidebar,
    bg_color="#333333"
)
toggle_btn.place(x=10, y=10)


#WLCM GIF
gif_path = os.path.join(current_folder, "static", "giphy.gif")

img = Image.open(gif_path)
frames = [ImageTk.PhotoImage(frame.copy()) for frame in ImageSequence.Iterator(img)]

gif_label = tk.Label(root, bg="lightpink", width=600, height=430)
gif_label.pack(pady=10)

animate(0)


#WLCM TEXT
label1= tk.Label(root, text= "Hello Everyone!!\nThank you for choosing to begin your adventure with us. We hope you have a wonderful time", font = ('Georgia', 30, 'italic'),bg = "lightpink")
label1.pack()


#WLCM CLICK ME
button = modify_button("Click Me!", say_hi)
button.pack()

root.mainloop()
conn.close()