from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Cart, CartItem
from books.models import Book
from django.shortcuts import get_object_or_404


def add_to_cart(request, book_id):

    book = get_object_or_404(Book, id=book_id)

    # SESSION YARATISH
    if not request.session.session_key:
        request.session.create()

    session_key = request.session.session_key

    # CARTNI TOPISH YOKI YARATISH
    cart = Cart.objects.filter(session_key=session_key).first()

    if not cart:
        cart = Cart.objects.create(session_key=session_key)

    # ITEM
    item, created = CartItem.objects.get_or_create(
        cart=cart,
        book=book
    )

    if not created:
        item.quantity += 1
        item.save()

    # DATA
    items = CartItem.objects.filter(cart=cart)

    data = []
    total = 0

    for i in items:
        total += i.book.price * i.quantity

        data.append({
            "id": i.id,
            "title": i.book.title,
            "price": i.book.price,
            "quantity": i.quantity,
            "image": i.book.image.url
        })

    return JsonResponse({
        "items": data,
        "total": total
    })






def get_cart_data(cart):

    items = CartItem.objects.filter(cart=cart)

    data = []
    total = 0

    for i in items:
        total += i.book.price * i.quantity

        data.append({
            "id": i.id,
            "title": i.book.title,
            "price": i.book.price,
            "quantity": i.quantity,
            "image": i.book.image.url
        })

    return data, total




#
# def add_to_cart(request, book_id):
#
#     book = Book.objects.get(id=book_id)
#
#     cart, created = Cart.objects.get_or_create(user=request.user)
#
#     item, created = CartItem.objects.get_or_create(
#         cart=cart,
#         book=book
#     )
#
#     if not created:
#         item.quantity += 1
#         item.save()
#
#     items = CartItem.objects.filter(cart=cart)
#
#     data = []
#     total = 0
#
#     for i in items:
#
#         total += i.book.price * i.quantity
#
#         data.append({
#             "id": i.id,
#             "title": i.book.title,
#             "price": i.book.price,
#             "quantity": i.quantity,
#             "image": i.book.image.url
#         })
#
#     return JsonResponse({
#         "items": data,
#         "total": total
#     })



def cart_view(request):

    if not request.session.session_key:
        request.session.create()

    session_key = request.session.session_key

    cart = Cart.objects.filter(session_key=session_key).first()

    items = []
    total_price = 0

    if cart:
        items = CartItem.objects.filter(cart=cart)

        for item in items:
            total_price += item.book.price * item.quantity

    return render(request, "cart/cart.html", {
        "items": items,
        "total_price": total_price
    })


def increase_quantity(request, item_id):

    item = CartItem.objects.get(id=item_id)

    item.quantity += 1
    item.save()

    return redirect("cart")


def decrease_quantity(request, item_id):

    item = CartItem.objects.get(id=item_id)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()

    return redirect("cart")


def remove_from_cart(request, item_id):

    item = CartItem.objects.get(id=item_id)

    item.delete()

    return redirect("cart")