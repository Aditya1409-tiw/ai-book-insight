from django.urls import path
from .views import get_books, add_book, get_book_detail, ask_question

urlpatterns = [
    path('books/', get_books),
    path('add-book/', add_book),
    path('books/<int:id>/', get_book_detail),
    path('ask/', ask_question),
]