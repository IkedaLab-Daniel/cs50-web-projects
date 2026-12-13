from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    pass

"""
[1]
Models: Your application should have at least three models in addition to the User model: one for auction listings, one for bids, and one for comments made on auction listings. It’s up to you to decide what fields each model should have, and what the types of those fields should be. You may have additional models if you would like.
"""

class Category(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

class Listing(models.Model):
    title = models.CharField(max_length=64)
    description = models.TextField()
    starting_bid = models.DecimalField(decimal_places=2, max_digits=10)
    current_bid = models.DecimalField(decimal_places=2, max_digits=10)
    image_url = models.URLField(max_length=500, blank=True)
    category = models.ForeignKey(
        Category,
        related_name='listings',
        on_delete=models.PROTECT
    )
    owner = models.ForeignKey(
        User,
        related_name='listings',
        on_delete=models.CASCADE
    )
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title}  ----  {self.owner}"

class Wishlist(models.Model):
    owner = models.ForeignKey(
        User,
        related_name='wishlists',
        on_delete=models.CASCADE   
    )
    listing = models.ForeignKey(
        Listing,
        related_name='wishlist',
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"Item: {self.listing} - in wishlist of user {self.owner}"

class Bid(models.Model):
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    listing = models.ForeignKey(
        Listing,
        on_delete=models.CASCADE
    )

    bid = models.DecimalField(decimal_places=2, max_digits=10)

    def __str__(self):
        return f"{self.bid} by {self.owner} for listing: {self.listing}"