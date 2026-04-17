from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Book
from .serializers import BookSerializer


# ✅ GET all books
@api_view(['GET'])
def get_books(request):
    books = Book.objects.all()
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)


# ✅ ADD new book (POST)
@api_view(['POST'])
def add_book(request):
    serializer = BookSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)


# ✅ GET single book detail
@api_view(['GET'])
def get_book_detail(request, id):
    try:
        book = Book.objects.get(id=id)
        serializer = BookSerializer(book)
        return Response(serializer.data)
    except Book.DoesNotExist:
        return Response({"error": "Book not found"})


# ✅ Helper: Generate summary
def generate_summary(text):
    return text[:100] + "..." if text else ""


# ✅ Helper: Detect genre
def get_genre(text):
    text = text.lower()
    if "magic" in text or "fantasy" in text:
        return "Fantasy"
    elif "self" in text or "habit" in text or "improve" in text:
        return "Self-help"
    elif "love" in text:
        return "Romance"
    else:
        return "General"


# ✅ ASK QUESTION (AI logic without API key)
@api_view(['POST'])
def ask_question(request):
    question = request.data.get('question', '').lower()

    books = Book.objects.all()

    # 🔍 simple matching logic
    for book in books:
        desc = (book.description or "").lower()

        if any(word in question for word in desc.split()):
           return Response({
                "title": book.title,
                "author": book.author,
                "genre": get_genre(book.description),
                "summary": generate_summary(book.description),
                "score": len(question)  # simple AI score
  })

    # 🎯 fallback logic (smart keywords)
    if "habit" in question or "self" in question or "improve" in question:
        book = Book.objects.filter(title__icontains="Atomic").first()

    elif "magic" in question or "fantasy" in question:
        book = Book.objects.filter(title__icontains="Harry").first()

    elif "dream" in question or "life" in question:
        book = Book.objects.filter(title__icontains="Alchemist").first()

    else:
        return Response({"answer": "No relevant books found"})

    if book:
        return Response({
            "title": book.title,
            "author": book.author,
            "genre": get_genre(book.description),
            "summary": generate_summary(book.description)
        })

    return Response({"answer": "No relevant books found"})