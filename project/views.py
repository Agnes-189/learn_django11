from django.shortcuts import render, redirect, get_object_or_404
from .models import Message

def home_view(request):
    if request.method == 'POST':
        new_text = request.POST.get('message_text') 
        if new_text: 
            # This MUST say "text=new_text" to match the model!
            Message.objects.create(text=new_text) 
        return redirect('home') 

    all_messages = Message.objects.all() 
    context = {
        'messages': all_messages 
    }
    return render(request, 'project/home.html', context) 

def delete_message(request, message_id):
    if request.method == 'POST':
        message_to_delete = get_object_or_404(Message, id=message_id)
        message_to_delete.delete()
        
    return redirect('home')