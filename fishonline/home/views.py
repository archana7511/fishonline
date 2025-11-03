
from django.shortcuts import render,HttpResponse,redirect,get_object_or_404
from .models import *
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth import authenticate
from datetime import date,datetime,timedelta
from django.contrib.auth import logout
from django.utils.timezone import now


# Create your views here.



def loginn(request):
    return render(request,'login.html')


def register(request):              
    return render(request,'register.html')

def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')


def images(request):
    return render(request,'images.html')




   






def login_action(request):
    u=request.POST.get("username")
    p=request.POST.get("password")
    obj=authenticate(username=u,password=p)
    if obj is not None:
        if obj.is_superuser == 1:
            request.session['aname'] = u
            request.session['slogid'] = obj.id
            return redirect('admin_home')
        else:
          messages.add_message(request, messages.INFO, 'Invalid User.')
          return redirect('loginn')
    else:
        newp=p
        try:
            obj1=Login.objects.get(username=u,password=newp)

            if obj1.user_type=="User":
                if(obj1.status=="Approved"):
                    request.session['uname'] = u
                    request.session['slogid'] = obj1.login_id
                    return redirect('user_home')
                elif(obj1.status=="Not Approved"):
                  messages.add_message(request, messages.INFO, 'Waiting For Approval.')
                  return redirect('loginn')
                else:
                  messages.add_message(request, messages.INFO, 'Invalid User.')
                  return redirect('loginn')
                
            elif obj1.user_type=="Distributor":
                if(obj1.status=="Approved"):
                    request.session['dname'] = u
                    request.session['slogid'] = obj1.login_id
                    return redirect('distributor_home')
                elif(obj1.status=="Not Approved"):
                  messages.add_message(request, messages.INFO, 'Waiting For Approval.')
                  return redirect('loginn')
                else:
                  messages.add_message(request, messages.INFO, 'Invalid User.')
                  return redirect('loginn')
            else:
                 messages.add_message(request, messages.INFO, 'Invalid User.')
                 return redirect('loginn')
        except Login.DoesNotExist:
         messages.add_message(request, messages.INFO, 'Invalid User.')
         return redirect('loginn') 


def user_action(request):
   
    username=request.POST.get("username")
    data = {
       'username_exists':      Login.objects.filter(username=username).exists(),
        'error':"Username Already Exist"
    }
    if(data["username_exists"]==False):
        tbl1=Login()
        username=request.POST.get("username")
        tbl1.username=request.POST.get("username")
        password=request.POST.get("password")
        tbl1.password=password
        tbl1.user_type="User"
        tbl1.status="Approved"
        tbl1.save()
        obj=Login.objects.get(username=username,password=password)

        u=UserRegister()

        u.login_id = obj.login_id
        u.name=request.POST.get("Name")
        u.phone_number =request.POST.get("phone")
        u.email=request.POST.get("Email")
        u.address=request.POST.get("Address")
        u.save()
        messages.add_message(request, messages.INFO, 'Registered successfully.')
        return redirect('register')
    else:
        messages.add_message(request, messages.INFO, 'User name is already Exist. Sorry Registration Failed.')
        return redirect('register')
    



def distributor_action(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        data = {
            'username_exists': Login.objects.filter(username=username).exists(),
            'error': "Username Already Exists"
        }
        
        if not data["username_exists"]:
            password = request.POST.get("password")
            
            tbl1 = Login()
            tbl1.username = username
            tbl1.password = password 
            tbl1.user_type = "Distributor"
            tbl1.status = "Approved"
            tbl1.save()
            
            obj = Login.objects.get(username=username)
            
            w = Distributor()
            w.login = obj
            w.name = request.POST.get("name")
            w.phone_number = request.POST.get("phone")
            w.email = request.POST.get("email")
            w.address = request.POST.get("address")
            w.save()
            
            messages.add_message(request, messages.INFO, 'Distributor registered successfully.')
            return redirect('distributor_action')
        else:
            messages.add_message(request, messages.INFO, 'Username already exists. Sorry, registration failed.')
            return redirect('distributor_action')
    return render(request, 'master/distribute.html')





def logout_view(request):
    logout(request)  
    request.session.delete()
    return redirect('loginn') 



def admin_home(request):
    if 'aname' in request.session:
     return render(request,'Master/index.html')
    else:
      return redirect('user_login')
    
def distributor_home(request):
    if 'dname' in request.session:
     data=Distributor.objects.get(login_id= request.session['slogid'])
     request.session['distributor_id']=data.distributor_id
     return render(request,'distributor/index.html')
    else:
      return redirect('loginn')
    
    
def user_home(request):
    if 'uname' in request.session:
     data=UserRegister.objects.get(login_id= request.session['slogid'])
     request.session['user_id']=data.user_id
     return render(request,'User/index.html')
    else:
      return redirect('user_login')  



def addfish(request):
    if 'aname' not in request.session:
        return redirect('user_login')
    if request.method == "POST":
        obj = Fish()

        obj.name = request.POST['name']
        obj.description = request.POST['description']
        obj.price = request.POST['price']
        obj.available_quantity = request.POST['available_quantity']
        
        if 'image' in request.FILES:
            obj.image = request.FILES['image']  # Save the uploaded image

        obj.save()
        messages.add_message(request, messages.INFO, 'Fish Added successfully.')

        return redirect('addfish')

    return render(request, 'master/addfish.html')



def fishlist(request):
    data= Fish.objects.all()   
    return render(request, 'master/fishlist.html',{'data':data})



def delete(request):
    obj=Fish.objects.get(fish_id=request.GET.get('fish_id'))
    obj.delete()
    messages.add_message(request, messages.INFO, 'Fish deleted successfully.')
    return redirect('fishlist')


def addfood(request):
    if 'aname' not in request.session:
        return redirect('user_login')
    if request.method == "POST":
        obj = Food()

        obj.name = request.POST['name']
        obj.description = request.POST['description']
        obj.price = request.POST['price']
        obj.available_quantity = request.POST['available_quantity']
        
        if 'image' in request.FILES:
            obj.image = request.FILES['image']  # Save the uploaded image

        obj.save()
        messages.add_message(request, messages.INFO, 'Fish Food Added successfully.')
        return redirect('addfood')  
    return render(request, 'master/addfood.html')




def foodlist(request):
    if 'aname' not in request.session:
        return redirect('user_login')
    food_items = Food.objects.all()
    return render(request, 'master/foodlist.html', {'data': food_items})



def fooddelete(request):
    obj=Food.objects.get(food_id=request.GET.get('food_id'))
    obj.delete()
    messages.add_message(request, messages.INFO, 'Fish Food deleted successfully.')
    return redirect('foodlist')




def listdistributor(request):
    if 'aname' not in request.session:
        return redirect('user_login')
    distributors = Distributor.objects.all()
    return render(request, 'master/listdistributor.html', {'data': distributors})



def dis_delete(request):
    obj = Distributor.objects.get(distributor_id=request.GET.get('distributor_id'))  
    obj.delete()  
    return redirect('listdistributor') 














def listfish(request):
    data= Fish.objects.all()   
    return render(request, 'user/fish.html',{'data':data})


def foodlist_user(request):
    data= Food.objects.all()   
    return render(request, 'user/food.html',{'data':data})






def fishbook(request):
    fish = Fish.objects.get(fish_id=request.GET.get('fish_id'))
    

    return render(request, 'user/book.html', {"fish": fish})


def fishbook(request):
    fish = Fish.objects.get(fish_id=request.GET.get('fish_id'))
    user = get_object_or_404(UserRegister, user_id=request.session['user_id'])
    if request.method == 'POST':
        # Get data from the form
        quantity = int(request.POST.get('quantity'))
        card_number = request.POST.get('card_number')
        cvv = request.POST.get('cvv')
        expiry_date = request.POST.get('expiry_date')

        # Check if the fish quantity is available
        if quantity > fish.available_quantity:
            messages.error(request, "Not enough stock available.")
            return redirect('fishbook')  # Redirect back to the fish booking page

        # Calculate total amount
        total_amount = fish.price * quantity

        # Create a new order
        order = Order(
            fish=fish,
            user=user,
            quantity=quantity,
            total_amount=total_amount,
            card_number=card_number,
            cvv=cvv,
            expiry_date=expiry_date
        )
        order.save()

        # Update the available quantity of the fish
        fish.available_quantity -= quantity
        fish.save()

        # Show success message
        messages.success(request, "Your order has been placed successfully!")

        return redirect('listfish')  # Redirect to order confirmation page

    return render(request, 'user/book.html', {"fish": fish})










def feedback(request):
    if 'uname' not in request.session:
        return redirect('loginn_login')
    
    user = UserRegister.objects.get(login_id=request.session['slogid'])

    if request.method == 'POST':
        feedback_text = request.POST.get("feedback")
        if feedback_text:
            Feedback.objects.create(
                feedback=feedback_text,
                date=now(),
                user=user
            )
            messages.success(request, 'Submitted successfully')
            return redirect('feedback')
    data = Feedback.objects.filter(user=user)
    return render(request, 'user/feedback.html',{'data': data})

def reply_feedback(request):
    if 'aname' in request.session:
        if request.method == 'POST':
            fd_id = request.POST.get('fd_id')
            reply = request.POST.get('reply')
            
            Feedback.objects.filter(fd_id=fd_id).update(reply=reply)
            messages.success(request, 'Reply submitted successfully.')
            return redirect('reply_feedback') 
            
        else:
            data = Feedback.objects.all() 
            return render(request, 'master/feedback_view.html', {'data': data})
    else:
        return redirect('user_home')









def foodbook(request):
    food_id = request.GET.get('food_id')
    
    if not food_id or not food_id.isdigit(): 
        messages.error(request, "Invalid or missing Food ID.")
        return redirect('foodlist_user')  
    food = get_object_or_404(Food, food_id=food_id)
    user = get_object_or_404(UserRegister, user_id=request.session.get('user_id'))
    
    if request.method == 'POST':
        try:
            # Get form data
            quantity = int(request.POST.get('quantity'))
            card_number = request.POST.get('card_number')
            cvv = request.POST.get('cvv')
            expiry_date = request.POST.get('expiry_date')
        except (TypeError, ValueError):
            messages.error(request, "Invalid input.")
            return redirect('foodbook')  # Redirect back to the food booking page

        if quantity > food.available_quantity:
            messages.error(request, "Not enough stock available.")
            return redirect('foodbook')  # Redirect back to the food booking page

        total_amount = food.price * quantity

        order = Order(
            food=food,
            user=user,
            quantity=quantity,
            total_amount=total_amount,
            card_number=card_number,
            cvv=cvv,
            expiry_date=expiry_date
        )
        order.save()

        food.available_quantity -= quantity  
        food.save()

        messages.success(request, "Your order has been placed successfully!")
        return redirect('foodlist_user')  # Redirect to list food page after booking

    return render(request, 'user/foodbook.html', {"food": food})



        


def history(request):
    
    if 'uname' not in request.session:
        return redirect('loginn')

    
    user = get_object_or_404(UserRegister, user_id=request.session['user_id'])

    data = Order.objects.filter(user_id=user)

    # Render the template and pass the data
    return render(request, 'user/history.html', {'data': data})
         


def bookings(request):
    if 'aname' not in request.session:
        return redirect('loginn')
    order=Order.objects.exclude(status='Assigned')
    distributor=Distributor.objects.all()
    return render(request,'master/bookings.html',{'order':order,'distributor':distributor})





from django.shortcuts import redirect, render
from django.contrib import messages
from .models import AssignWork, Order  # Make sure to import Order model

def assign_distributor(request):
    if 'aname' not in request.session:
        return redirect('loginn')  # Redirect to login if session does not exist

    if request.method == 'POST':
        distributor_id = request.POST.get('distributor')
        order_id = request.POST.get('order_id')

        # Check if distributor is already assigned to the order
        existing_assignment = AssignWork.objects.filter(distributor_id=distributor_id, order_id=order_id).exists()

        if existing_assignment:
            messages.error(request, "Distributor is already assigned to this order!")
            return redirect('bookings')  # Redirect to orders list if already assigned

        # Create a new assignment record
        obj = AssignWork()
        obj.status = 'Assigned'  # Initial status of the assignment
        obj.order_id = order_id
        obj.distributor_id = distributor_id
        obj.save()

        # Update the status of the order to "Assigned"
        order = Order.objects.get(order_id=order_id)  # Get the order by ID
        order.status = 'Assigned'  # Update the order status
        order.save()  # Save the changes

        messages.success(request, "Distributor assigned successfully and order status updated.")
        return redirect('bookings')  # Redirect back to the orders list

    return render(request, 'Master/orders.html')  # Render the orders page

def work_list(request):
    if 'dname' in request.session:
        distributor = request.session['dname']
        distributor =Distributor.objects.get(login_id= request.session['slogid'])
        data = AssignWork.objects.filter(distributor=distributor).exclude(status='Completed')
        return render(request, 'distributor/a_works.html', {'data': data})
    else:
        return redirect('user_login')



def status(request):
    if 'dname' not in request.session:
        return redirect('loginn')  # Redirect if distributor is not logged in

    if request.method == 'POST':
        id = request.POST.get('id')  # Get the ID of the AssignWork
        new_status = request.POST.get('status')  # Get the new status

        # Fetch the AssignWork object by ID and update status
        work_assign = AssignWork.objects.filter(id=id).first()

        if work_assign:  # If the work assignment exists
            work_assign.status = new_status
            work_assign.save()

            # Update the related Order status based on the AssignWork status
            order = work_assign.order
            if new_status == "Assigned":
                order.status = "Assigned"  # Set the Order status to 'Assigned'
            elif new_status == "In Progress":
                order.status = "In Progress"  # Set the Order status to 'In Progress'
            elif new_status == "Completed":
                order.status = "Completed"  # Set the Order status to 'Completed'

            order.save()  # Save the updated Order status

            messages.success(request, 'Status updated successfully.')
        else:
            messages.error(request, 'Work Assignment not found.')

        return redirect('work_list')  # Redirect back after processing

    return redirect('work_list')  # For GET requests, just redirect





