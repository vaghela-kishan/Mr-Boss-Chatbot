
from django.shortcuts import render,redirect
from django.http import HttpResponse,HttpResponseRedirect
import random
import json
from django.contrib import messages
from login_app.models import Login_data ,Contact_data
from login_app.models import Register_data,Rest_password_data,History
from django.contrib.auth.hashers import make_password
from django.core.serializers.json import DjangoJSONEncoder
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import os
from django.conf import settings
from django.views.decorators.cache import never_cache
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import cache_control


def Home(request):#call the login file here..!
   return redirect('account')
demo="" 

@never_cache
def login(request):#call the default login file here..
   if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Check if email and password match a registered user
        if Register_data.objects.filter(Email1=email, pass2=password).exists():
            
            user = Register_data.objects.filter(Email1=email, pass2=password).first() 
            request.session['user_name'] = user.name
            if request.session['user_name']!=None:
                    # Save login record
                    pass3 = Login_data(Email=email, pass1=password)
                    pass3.save()
                    return redirect('save')
                    # You can pass email to templat
        else:
            messages.error(request, "Email and Passowrd Wrong,Please, Register first.")
            return redirect('login')  # Redirect back to login page (make sure URL name is correct)
   return render(request,"login.html")

@never_cache
def saveEnquery(request):#Login sucessfully so create 
   user_name = request.session.get('user_name')
   if user_name:        
    return render(request, 'index.html')
   else:
         return redirect('login')
    

def contact(request):
    if request.method=="POST":
        name = request.POST.get('full-name')
        email = request.POST.get('email')
        mess = request.POST.get('message')
        test=Contact_data(full_name=name,Email3=email,mess=mess)
        test.save()
        text="Your Contact Successfully. We will send your answer."
        messages.error(request, "Your Contact Successfully. We will send your answer.")
    return render(request,"contact.html")

def reset(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        if email and password:
            # Log the password reset request (optional)
            Rest_password_data.objects.create(Email2=email, pass_reset=password)
            
            try:
                user = Register_data.objects.get(Email1=email)
                user.pass2= password #  Change password to store
                user.save()

                # reset_data = Rest_password_data(Email2=email,pass_reset=password) 
                # reset_data.save()
                # Optionally redirect or show success message
                return redirect('login')  # Adjust based on your project
            except Register_data.DoesNotExist:
                # Show error: user not found
                return render(request, "password-reset.html", {"error": "No Any User  Available ."})

    return render(request, "password-reset.html")

def account(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if Register_data.objects.filter(Email1=email).exists():
            messages.error(request, "Email Already Registered.")
            return redirect('account')  # Sends user back to register page with error
            
        if name and email and password:
            new_user = Register_data(name=name, Email1=email, pass2=password)
            new_user.save()
            return redirect('login')  # Go to login after registration

    return render(request, "register.html")

@login_required(login_url='login')

def index(request):
 if request.session['user_name']!=None:
   return render(request,"index.html")
 else:
   return redirect('login')



# Load intents.json (use absolute path)
with open(os.path.join(settings.BASE_DIR, 'static', 'js', 'intents.json'), 'r') as f:
    intents_data = json.load(f)['intents']
@csrf_exempt
def chatbot_response(request):
    if request.method == 'POST':
            data = json.loads(request.body)
            user_input = data.get('message', '').strip().lower()
     
        # Default response
    replies = [
       "Sorry, I didn't understand that.",
        "Could you please repeate your question?",
        "I apologize, I couldn't get that. Can you try again?",
        "I'm still learning, can you explain again your message?",
        "Oops, What do you mean?",
        "I’m not sure what you mean. Could you explain a bit more?",
        "Sorry, I’m having trouble understanding you."
         ]
    reply = random.choice(replies)

    for intent in intents_data:
            for pattern in intent['patterns']:
                if pattern.lower() in user_input:
                    reply = random.choice(intent['responses'])
                    break
    History.objects.create(q1=user_input,t1=reply)#It's stored data into database 

    return JsonResponse({'response': reply})
@never_cache
def logout_view(request):
        request.session.flush()
        messages.success(request,"You have been logged out successfully.")
        return redirect('account')

