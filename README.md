# WordWise — Django Dictionary Web App

WordWise is a clean, modern dictionary web application built with Django. Look up any English word for definitions, phonetics, examples, synonyms, and antonyms — powered by the Free Dictionary API.

Create an account to save search history and bookmark your favorite words for quick access later.

## Features

- **Word search** — definitions, phonetics, usage examples, synonyms, and antonyms
- **Audio pronunciation** — play pronunciation audio when available
- **Word of the day** — a featured word on the home page, refreshed daily
- **User authentication** — sign up, log in, and log out
- **Search history** — track words you have looked up (logged-in users)
- **Favorite words** — save and manage bookmarked words (logged-in users)

## Tech Stack

- **Python**
- **Django**
- **SQLite**
- **Free Dictionary API** ([dictionaryapi.dev](https://dictionaryapi.dev))
- **HTML / CSS / JavaScript**

## Setup

1. **Clone the repo**

   ```bash
   git clone <your-repo-url>
   cd dictionary_project
   ```

2. **(Optional) Create a virtual environment**

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Apply database migrations**

   ```bash
   python manage.py migrate
   ```

5. **Run the development server**

   ```bash
   python manage.py runserver
   ```

6. **Open the app** in your browser at [http://127.0.0.1:8000](http://127.0.0.1:8000)

## Screenshots

### Home Page

![Home](dictapp/static/screenshots/home.png)

### Word Search

![Search](dictapp/static/screenshots/search.png)

### Search History

![History](dictapp/static/screenshots/history.png)

## Project Structure

```
dictionary_project/     # Django project settings
dictapp/                # Main application (views, models, templates, static)
manage.py
requirements.txt
```

## License

This project was built as a learning / portfolio project. Feel free to use and adapt it.

## Author

**Anjali Mistry**  
B.E – Computer Engineering    
LJ University    
[AnjaliKMistry](https://github.com/AnjaliKMistry)
