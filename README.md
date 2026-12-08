# 🌍 TOURIT (AI Travel App)

A simple Python app to explore countries and plan trips with AI.

## ✨ Features

* **Explore:** Pick from 24 countries and view top spots.
* **AI Suggestions:** Type your mood to find matching places.
* **Trip Planner:** Enter days, budget, and food to get a trip plan.
* **Save:** Saves trips to text files and MySQL.

## 📦 Modules Used

* `tkinter` & `customtkinter` (for the app window and buttons)
* `PIL` / Pillow (for images and GIFs)
* `groq` (for AI travel suggestions and plans)
* `mysql.connector` (for saving trips to MySQL)
* `os`, `sys`, `subprocess` (for file paths and opening text files)

## 📁 Folders

```
project_folder:
1.Tourit_revised.py
2.project.txt
3.itinerary.txt
4.static/ (all images and GIFs)
```

## ▶️ How to Run

1. Install required packages:
   ```
   pip install pillow customtkinter groq mysql-connector-python
   ```

2. Add your MySQL details (database `12b`) and Groq API key in `tourit_revised.py`.

3. Run the app:
   ```
   python tourit_revised.py
   ```
