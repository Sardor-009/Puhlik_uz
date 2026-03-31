from django.shortcuts import render, get_object_or_404
from .models import Book, Category


# Home page
def home(request):

    categories = Category.objects.all()

    return render(request, "home.html", {
        "categories": categories
    })


# Category ichidagi kitoblar
def category_books(request, category_id):

    category = get_object_or_404(Category, id=category_id)

    books = Book.objects.filter(category=category)

    return render(request, "books/book_list.html", {
        "books": books,
        "category": category
    })


def book_detail(request, book_id):

    book = get_object_or_404(Book, id=book_id)

    return render(request, "books/book_detail.html", {
        "book": book
    })