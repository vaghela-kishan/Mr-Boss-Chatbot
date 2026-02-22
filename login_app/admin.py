from django.contrib import admin
from .models import Login_data,Register_data
from .models import Rest_password_data,Contact_data,History


#We create here to 5 table of our database 
class demo(admin.ModelAdmin):
    list_display = ["Email", "pass1"]#login data here
class demo2(admin.ModelAdmin):
    list_display = ["name","Email1", "pass2"]#Registration data here
class demo3(admin.ModelAdmin):
    list_display=['Email2',"pass_reset"]#Reset our password
class demo4(admin.ModelAdmin):
    list_display=['full_name','Email3',"mess"]#Contact form to Enquiery 
class demo5(admin.ModelAdmin):
    list_display=["q1","t1","date"]#Histrory our data base 


#All class register here for django rules
admin.site.register(Login_data,demo)
admin.site.register(Register_data,demo2)
admin.site.register(Rest_password_data,demo3)
admin.site.register(Contact_data,demo4)
admin.site.register(History,demo5)
