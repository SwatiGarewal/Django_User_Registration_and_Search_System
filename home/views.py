from django.shortcuts import render,redirect,get_object_or_404
from .models import UserData
import os
from django.conf import settings
from django.contrib import messages

#------------add user
def add_user(request):
    if request.method == "POST":
        name = request.POST.get('name')
        contact = request.POST.get('contact')
        date = request.POST.get('date')
        photo = request.FILES.get('photo')
        if UserData.objects.filter(contact=contact).exists():
            messages.error(request, "User already exists with this contact")
            return redirect('add_user')
        UserData.objects.create(
            name=name,
            contact=contact,
            date=date,
            photo=photo
        )
        messages.success(request, "User added successfully")
        return redirect('add_user')

    return render(request, 'home/add_user.html')
# ----------------------search user
def search_user(request):
    query = request.GET.get('q')
    users = None
    if query:
        users = UserData.objects.filter(
            name__icontains=query)
    return render(request, 'home/search.html', {'users': users})
# -----------------------delete user
def delete_user(request, id):
    user = get_object_or_404(UserData, id=id)
    if user.photo:
        photo_path = os.path.join(settings.MEDIA_ROOT, str(user.photo))
        if os.path.exists(photo_path):
            os.remove(photo_path)
    user.delete()
    messages.success(request, "User data deleted successfully")
    return redirect('search_user')  