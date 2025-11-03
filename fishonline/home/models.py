from django.db import models

# Login Model to store user login details
class Login(models.Model):
    login_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=50, unique=True) 
    password = models.CharField(max_length=255)  
    user_type = models.CharField(max_length=50) 
    status = models.CharField(max_length=50)  

    class Meta:
        db_table = 'tbl_login'


# User Registration Model
class UserRegister(models.Model):
    user_id = models.AutoField(primary_key=True)
    login = models.ForeignKey(Login, on_delete=models.CASCADE)  
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15, null=True, blank=True) 
    email = models.EmailField(max_length=100, unique=True) 
    address = models.TextField()
                       
    class Meta:
        db_table = 'tbl_user_registration'                                    


# Distributor Model (User type can be 'distributor')
class Distributor(models.Model):
    distributor_id = models.AutoField(primary_key=True)  
    login = models.ForeignKey(Login, on_delete=models.CASCADE) 
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15, null=True, blank=True)
    email = models.EmailField(max_length=100, unique=True)
    address = models.TextField()

    class Meta:
        db_table = 'tbl_distributor'


# Fish Model
class Fish(models.Model):
    fish_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='fish_images/',null=True) 
    available_quantity = models.PositiveIntegerField()

    class Meta:
        db_table = 'tbl_fish'


# Food Model
class Food(models.Model):
    food_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='food_images/', null=True)
    available_quantity = models.PositiveIntegerField()

    class Meta:
        db_table = 'tbl_food'

# Order Model 
class Order(models.Model):
    order_id = models.AutoField(primary_key=True)
    fish = models.ForeignKey(Fish, on_delete=models.CASCADE,null=True) 
    food = models.ForeignKey(Food, on_delete=models.CASCADE,null=True) 
    user = models.ForeignKey(UserRegister, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()  
    total_amount = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)
    card_number = models.CharField(max_length=16, null=True, blank=True)  
    expiry_date = models.CharField(max_length=5, null=True, blank=True)
    cvv = models.CharField(max_length=3, null=True, blank=True)
    status = models.CharField(max_length=50,null=True)  

    class Meta:
        db_table = 'tbl_order'

 



class AssignWork(models.Model):
    
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    distributor = models.ForeignKey(Distributor, on_delete=models.CASCADE)
    assigned_date =  models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50, choices=[('Assigned', 'Assigned'), ('In Progress', 'In Progress'), ('Completed', 'Completed')], default='Assigned')
    class Meta:
        db_table = 'tbl_assignwork'
   





# Feedback Model
class Feedback(models.Model):
    fd_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(UserRegister, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    feedback = models.TextField()
    reply = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'tbl_feedback'
