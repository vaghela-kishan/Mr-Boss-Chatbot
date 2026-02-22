from django.db import models
#create to database's tables Here..!
class Login_data(models.Model):
    Email=models.EmailField()
    pass1=models.IntegerField()

class Register_data(models.Model):
    name=models.TextField(max_length=15)
    Email1=models.EmailField(unique=True)
    pass2=models.IntegerField()

class Rest_password_data(models.Model):
    Email2=models.EmailField()
    pass_reset=models.IntegerField()
   
class Contact_data(models.Model):
    full_name=models.TextField(max_length=15)
    Email3=models.EmailField()
    mess=models.TextField(max_length=50)

class History(models.Model):
    q1 = models.TextField(max_length=5000, null=True, blank=True)
    t1=models.TextField(max_length=50000)
    date = models.DateTimeField(auto_now_add=True)    
   

