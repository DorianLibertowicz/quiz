import json
import random
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import Question

def question_of_the_day(request):
    if request.method == "POST":
        # Pobieramy ID pytania, na które faktycznie odpowiada użytkownik
        q_id = request.POST.get('question_id')
        question = get_object_or_404(Question, id=q_id)
        user_answer = request.POST.get('answer')
        
        return render(request, 'quizaplikacja/question_result.html', {
            'question': question,
            'user_answer': user_answer,
            'correct': (user_answer.strip() == question.answer.strip())
        })

    # Logika wyświetlania (GET)
    specific_id = request.GET.get('q_id')
    if specific_id:
        question = get_object_or_404(Question, id=specific_id)
    else:
        questions = Question.objects.all()
        if not questions:
            return render(request, 'quizaplikacja/question_of_the_day.html', {'error': 'Baza pytań jest pusta.'})
        question = random.choice(questions)
    
    try:
        choices = json.loads(question.choices_json) if question.choices_json else []
    except:
        choices = []

    return render(request, 'quizaplikacja/question_of_the_day.html', {
        'question': question, 
        'choices': choices
    })

@login_required
def add_question(request):
    if request.method == "POST":
        text = request.POST.get('text')
        choices = request.POST.getlist('choices')
        answer = request.POST.get('answer')
        # Zapisujemy tylko niepuste opcje
        clean_choices = [c.strip() for c in choices if c.strip()]
        Question.objects.create(
            text=text, 
            choices_json=json.dumps(clean_choices), 
            answer=answer.strip()
        )
        return redirect('questions_list')
    return render(request, 'quizaplikacja/add_question.html', {'range': range(1, 5)})

@login_required
def edit_question(request, q_id):
    question = get_object_or_404(Question, id=q_id)
    try:
        current_choices = json.loads(question.choices_json) if question.choices_json else []
    except:
        current_choices = []
    
    # Zapewniamy 4 pola w formularzu
    while len(current_choices) < 4:
        current_choices.append("")

    if request.method == "POST":
        question.text = request.POST.get('text')
        choices = request.POST.getlist('choices')
        question.answer = request.POST.get('answer').strip()
        clean_choices = [c.strip() for c in choices if c.strip()]
        question.choices_json = json.dumps(clean_choices)
        question.save()
        return redirect('questions_list')
    
    return render(request, 'quizaplikacja/edit_question.html', {
        'question': question, 
        'choices': current_choices
    })

@login_required
def delete_question(request, q_id):
    question = get_object_or_404(Question, id=q_id)
    question.delete()
    return redirect('questions_list')

def questions_list(request):
    questions = Question.objects.all()
    return render(request, 'quizaplikacja/questions_list.html', {'questions': questions})

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/')
    else:
        form = UserCreationForm()
    return render(request, 'quizaplikacja/register.html', {'form': form})