from django.db import models

class Category (models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Book (models.Model):
    title = models.CharField (max_length=250)
    author = models.CharField (max_length=250)
    description = models.TextField ()
    price = models.DecimalField(max_digits=10,decimal_places=2)
    image = models.ImageField(upload_to="books/")
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    bestseller = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
