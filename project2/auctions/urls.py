from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    path("create", views.create, name="create"),
    path("wishlist", views.wishlist, name="wishlist"),
    path("categories", views.categories, name="categories"),
    path("categories/<str:category_id>", views.category_view, name="category_view"),
    path("<str:listing>", views.listing, name="listing"),
]
