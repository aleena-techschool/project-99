from django.shortcuts import render,redirect,get_object_or_404
from .models import Note


def note_list(request):
    notes = Note.objects.all().order_by('id')

    return render(request,'notes/index.html',{
        'notes':notes
    })


def add_note(request):
    if request.method == "POST":
        title = request.POST.get('title')
        content = request.POST.get('content')

        Note.objects.create(
            title=title,
            content=content
        )

        return redirect('note_list')
    

def delete_note(request,id):
    note = get_object_or_404(Note, id=id)

    note.delete()

    return redirect('note_list')