from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse

from .models import User, Listing, Category, Wishlist

def index(request):
    listings = Listing.objects.all()
    return render(request, "auctions/index.html", {
        'listings': listings,
        'wishlist_count': get_user_wishlist_count(request)
    })


def login_view(request):
    if request.method == "POST":
        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "auctions/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        
        return render(request, "auctions/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "auctions/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "auctions/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/register.html")

def listing(request, listing):
    listing_found = Listing.objects.get(id=listing)
    wishlist = Wishlist.objects.filter(listing=listing, owner=request.user)

    return render(request, "auctions/listing.html", {
        "listing": listing_found,
        'wishlist_count': get_user_wishlist_count(request),
        "wishlist": wishlist
    })

def create(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        starting_bid = request.POST.get("starting_bid")
        current_bid = request.POST.get("starting_bid")
        image_url = request.POST.get("image_url")
        category = Category.objects.get(pk=request.POST.get("category"))
        user = request.user

        Listing.objects.create(
            title=title,
            description=description,
            starting_bid=starting_bid,
            current_bid = current_bid,
            image_url = image_url,
            category=category,
            owner = user
        )

        return HttpResponseRedirect(reverse("index"))

    else:
        categories = Category.objects.all()
        return render(request, "auctions/create.html", {
            "categories": categories,
            'wishlist_count': get_user_wishlist_count(request)
        })

def wishlist(request):
    if request.method == "POST":
        listing = Listing.objects.get(pk=request.POST.get("listing"))
        user = request.user
        wishlist = Wishlist.objects.filter(listing=listing, owner=user)

        if wishlist:
            wishlist.delete()
        else:
            Wishlist.objects.create(
                listing = listing,
                owner=user
            )   

        return HttpResponseRedirect(reverse("index"))
    if request.method == "GET":
        wishlists = Wishlist.objects.filter(owner=request.user)

        return render(request, "auctions/wishlists.html", {
            "wishlists": wishlists,
            'wishlist_count': get_user_wishlist_count(request),
        })

# Reusable - get current user wishlist len
def get_user_wishlist_count(request):
    wishlist_count = 0
    if request.user.is_authenticated:
        wishlists = Wishlist.objects.filter(owner=request.user)
        wishlist_count = len(wishlists)

    return wishlist_count

# Categories view here
def categories(request):
    categories = Category.objects.all()
    return render(request, "auctions/categories.html", {
        "categories": categories,
        'wishlist_count': get_user_wishlist_count(request),
    })

def category_view(request, category_id):
    listings = Listing.objects.filter(category = category_id)
    category = Category.objects.get(pk=category_id)

    return render(request, "auctions/category_view.html", {
        "listings": listings,
        'wishlist_count': get_user_wishlist_count(request),
        "category": category
    })