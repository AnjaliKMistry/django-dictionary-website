from django.urls import path
from . import views

urlpatterns = [
    path('',            views.home,                name='home'),
    path('search/',     views.search,              name='search'),
    path('login/',      views.login_view,           name='login'),
    path('signup/',     views.signup_view,          name='signup'),
    path('logout/',     views.logout_view,          name='logout'),
    path('history/',    views.search_history_view,  name='search_history'),
    path('favorites/',          views.favorites_view,  name='favorites'),
    path('favorites/add/',      views.add_favorite,    name='add_favorite'),
    path('favorites/remove/<int:pk>/', views.remove_favorite, name='remove_favorite'),
]
