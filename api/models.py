from django.db import models

# Create your models here.
class Book(models.Model):
    title=models.CharField(max_length=100)
    author=models.CharField(max_length=50)
    published_year=models.IntegerField()

    def __str__(self):
        return self.title
    

class BorrowedBook(models.Model):
    book=models.ForeignKey(Book, on_delete=models.CASCADE, related_name='borrowed')
    borrower_name=models.CharField(max_length=50)
    borrowed_date=models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.borrower_name} borrowed {self.book.title}"