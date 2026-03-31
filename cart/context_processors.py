from .models import Cart, CartItem

def cart_items(request):

    items = []
    total = 0

    if request.user.is_authenticated:
        try:
            cart = Cart.objects.get(user=request.user)
            items = CartItem.objects.filter(cart=cart)

            total = sum(item.book.price * item.quantity for item in items)

        except Cart.DoesNotExist:
            pass

    return {
        "items": items,
        "total": total
    }