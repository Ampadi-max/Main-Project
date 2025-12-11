from django.shortcuts import render
from django.contrib.auth import login
from .models import Order, OrderItems, Cart
from django.contrib.auth.models import User
from django.contrib.auth import login

from  django.shortcuts import render,redirect
from cart.models import Cart
from django.views import View
from shop.models import Product
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
import razorpay
@method_decorator(login_required,name='dispatch')

class AddToCart(View):
    #Add items to cart
    def get(self,request,i):
        p=Product.objects.get(id=i)
        u=request.user
        try:
            c=Cart.objects.get(user=u,product=p) #checks whether the product already placed by the current user
            c.quantity+=1                        #or checks whether the product is there in the Cart table
            c.save()                             #if yes increments the quantity by1
        except:
            c=Cart.objects.create(user=u,product=p,quantity=1) #else creates a new cart record inside Cart table
            c.save()
        return redirect('cart:cartview')

@method_decorator(login_required,name='dispatch')
class CartView(View):
    #display items
    def get(self,request):
        u=request.user
        c=Cart.objects.filter(user=u) #filters the cart items selected by current user
        #to find the total price
        total=0
        for i in c:
            total=total+i.subtotal()
        context={'cart':c,'total':total}
        return render(request, 'cart.html', context)


class CartdecrementView(View):
    def get(self,request,i):
        try:
            c = Cart.objects.get(id=i)
            if(c.quantity>1):

                c.quantity-=1
                c.save()
            else:
                c.delete()
        except:
            pass
        return redirect('cart:cartview')

class Removefromcart(View):
    def get(self, request, i):

        try:
            c = Cart.objects.get(id=i)

            c.delete()
        except:
            pass
        return redirect('cart:cartview')
from cart.forms import OrderForm
from django.shortcuts import render
from django.views import View
from .models import Cart, Order
from .forms import OrderForm


class Checkout(View):


    def post(self, request):
        form_instance = OrderForm(request.POST)
        if form_instance.is_valid():
            o = form_instance.save(commit=False)
            u = request.user
            o.user = u
            c = Cart.objects.filter(user=u)
            total = 0
            for i in c:
                total = total + i.subtotal()
            print(total)
            o.amount = total
            o.save()
            if (o.payment_method == "ONLINE"):
                # creates a razorpay client connection using keys
                # client = razorpay.Client(auth=('rzp_test_Rnv5iWrlcudtYY','6NqsgVjF45JrLRViO8tAlebb'))
                client = razorpay.Client(auth=('rzp_test_Rn84sLoGtHBMCk', 'QGe6jOBFuf6UJrjDAQZGPRDU'))
                # creates a new order on razorpay
                response_payment=client.order.create({'amount':(o.amount)*100, 'currency':'INR'})
                print(response_payment)
                # retrieves the order id from the response_payement
                id=response_payment['id']

                # saves it in order table
                o.order_id=id
                o.save()
                context = {'payment':response_payment}

                return render(request, 'payment.html', context)
            else:
                pass

    def get(self, request):
        form_instance= OrderForm()
        context = {'form': form_instance}
        return render(request, 'checkout.html',context)



from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from cart.models import Order
@method_decorator(csrf_exempt, name='dispatch')



class Payment_success(View):
    def post(self,request):    #here i represents the username
                                 #To add user into the current session again
        u= request.user
        login(request,u)          #adds the user object u into session

        response=request.POST   #after payment razorpay sends payment details into success view
                                #as response
        print(response)
        id=response['razorpay_order_id']
        print(id)

        #order
        order=Order.objects.get(order_id=id)
        order.is_ordered=True #after successful completion of order
        order.save()

        #order_items
        c=Cart.objects.filter(user=u)
        for i in c:
            o=OrderItems.objects.create(order=order,product=i.product,quantity=i.quantity)
            o.save()
            o.product.stock-=o.quantity
            o.product.save()

        #cart deletion
        c.delete()

        return render(request,'payment_success.html')

class Orders(View):
    def get(self,request):
        u=request.user
        o=Order.objects.filter(user=u,is_ordered=True)
        context={'orders':o}
        return render(request,'order.html',context)