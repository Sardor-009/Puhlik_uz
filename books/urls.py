from django.urls import path
from .views import home, category_books, book_detail

urlpatterns = [

    path("", home, name="home"),
    path("category/<int:category_id>/", category_books, name="category_books"),
    path("book/<int:book_id>/", book_detail, name="book_detail")
]



