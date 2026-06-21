import requests
import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import SearchHistory, FavoriteWord


# ── Home ──────────────────────────────────────────────────────────────────────

def home(request):
    words_list = [
        {"word": "Serendipity",  "meaning": "The occurrence of happy or beneficial events by chance.",        "description": "Often associated with a stroke of luck or unexpected joy."},
        {"word": "Eloquent",     "meaning": "Fluent or persuasive in speaking or writing.",                   "description": "Used to describe powerful and effective communication."},
        {"word": "Ephemeral",    "meaning": "Lasting for a very short time.",                                 "description": "Things that are fleeting or short-lived."},
        {"word": "Tenacity",     "meaning": "The quality of being determined or persistent.",                 "description": "Shows strong determination to achieve something."},
        {"word": "Ubiquitous",   "meaning": "Present, appearing, or found everywhere.",                       "description": "Something that seems to be everywhere at once."},
        {"word": "Mellifluous",  "meaning": "Sweet or musical; pleasant to hear.",                            "description": "Often used to describe a beautiful singing or speaking voice."},
        {"word": "Luminous",     "meaning": "Full of or shedding light; bright or shining.",                  "description": "Can describe both literal light and a glowing personality."},
        {"word": "Resilience",   "meaning": "The capacity to recover quickly from difficulties.",              "description": "A vital quality in both people and materials."},
    ]
    today = datetime.date.today()
    index = today.toordinal() % len(words_list)
    return render(request, 'home.html', {'word_of_the_day': words_list[index]})


# ── Search ────────────────────────────────────────────────────────────────────

def search(request):
    word = request.GET.get('word', '').strip()
    if not word:
        return render(request, 'search.html')

    if request.user.is_authenticated:
        SearchHistory.objects.create(user=request.user, word=word)

    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
    response = requests.get(url)

    if response.status_code != 200:
        return render(request, 'search.html', {"error": "Word not found. Try another word."})

    data = response.json()[0]
    result = {
        "word":     data.get("word", ""),
        "phonetic": data.get("phonetic", ""),
        "audio":    "",
        "origin":   data.get("origin", ""),
        "meanings": [],
    }

    for p in data.get("phonetics", []):
        if p.get("audio"):
            result["audio"] = p["audio"]
            break

    for meaning in data.get("meanings", []):
        defs = []
        for d in meaning.get("definitions", []):
            defs.append({
                "definition": d.get("definition", ""),
                "example":    d.get("example", ""),
                "synonyms":   d.get("synonyms", []),
                "antonyms":   d.get("antonyms", []),
            })
        result["meanings"].append({
            "partOfSpeech": meaning.get("partOfSpeech", ""),
            "definitions":  defs,
        })

    return render(request, "search.html", {"result": result})


# ── Auth ──────────────────────────────────────────────────────────────────────

def signup_view(request):
    if request.method == 'POST':
        username         = request.POST['username']
        email            = request.POST['email']
        password         = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect('signup')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, "Account created! Please log in.")
        return redirect('login')

    return render(request, 'signup.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        messages.error(request, "Invalid username or password.")
        return redirect('login')
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('home')


# ── Search history ────────────────────────────────────────────────────────────

@login_required
def search_history_view(request):
    history = SearchHistory.objects.filter(user=request.user).order_by('-searched_at')
    return render(request, 'search_history.html', {'history': history})


# ── Favorites ─────────────────────────────────────────────────────────────────

@login_required
def favorites_view(request):
    favorites = FavoriteWord.objects.filter(user=request.user)
    return render(request, 'favorites.html', {'favorites': favorites})


@login_required
def add_favorite(request):
    if request.method == 'POST':
        word    = request.POST.get('word', '').strip()
        meaning = request.POST.get('meaning', '').strip()
        if word:
            FavoriteWord.objects.get_or_create(
                user=request.user,
                word=word.lower(),
                defaults={'meaning': meaning},
            )
            messages.success(request, f'"{word}" added to your favorites.')
        return redirect(f"{request.META.get('HTTP_REFERER', '/')}#{word}")
    return redirect('favorites')


@login_required
def remove_favorite(request, pk):
    if request.method != 'POST':
        return redirect('favorites')
    fav = get_object_or_404(FavoriteWord, pk=pk, user=request.user)
    fav.delete()
    messages.success(request, f'"{fav.word}" removed from favorites.')
    return redirect('favorites')
