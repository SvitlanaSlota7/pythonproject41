from django.shortcuts import render, get_object_or_404, redirect
from .models import Note
from .forms import NoteForm
from django.utils import timezone


def note_list(request):
    notes = Note.objects.all().order_by('-created_at')

    # 1. Функціональність пошуку за title
    search_query = request.GET.get('search', '')
    if search_query:
        notes = notes.filter(title__icontains=search_query)

    # 2. Функціональність фільтрування за категорією
    category_filter = request.GET.get('category', '')
    if category_filter:
        notes = notes.filter(category=category_filter)

    # 3. Функціональність фільтрування за часом нагадування (актуальні/майбутні)
    reminder_filter = request.GET.get('reminder', '')
    if reminder_filter == 'upcoming':
        notes = notes.filter(reminder_time__gte=timezone.now())

    # 4. Форма для створення нової нотатки прямо на головній сторінці
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():  # Виправлено друкарську помилку: form.is_valid()
            form.save()
            return redirect('note_list')
    else:
        form = NoteForm()

    categories = Note.CATEGORY_CHOICES

    context = {
        'notes': notes,
        'form': form,
        'categories': categories,
        'search_query': search_query,
    }
    return render(request, 'notes/note_list.html', context)


def note_detail(request, pk):
    note = get_object_or_404(Note, pk=pk)  # Виправлено друкарську помилку: get_object_or_404

    # Редагування нотатки
    if request.method == 'POST':
        if 'delete' in request.POST:  # Логіка видалення
            note.delete()
            return redirect('note_list')

        form = NoteForm(request.POST, instance=note)
        if form.is_valid():  # Виправлено друкарську помилку: form.is_valid()
            form.save()
            return redirect('note_list')
    else:
        form = NoteForm(instance=note)

    return render(request, 'notes/note_detail.html', {'note': note, 'form': form})