from rest_framework import viewsets
from .models import Book, BorrowedBook
from .pagination import CustomPagination
from .serializers import BookSerializer, BorrowedBookSerializer
# Create your views here.

class BookViewSet(viewsets.ModelViewSet):
    queryset=Book.objects.all().order_by('id')
    serializer_class=BookSerializer
    pagination_class=CustomPagination

class BorrowerViewSet(viewsets.ModelViewSet):
    queryset=BorrowedBook.objects.all().order_by('id')
    serializer_class=BorrowedBookSerializer
    pagination_class=CustomPagination


