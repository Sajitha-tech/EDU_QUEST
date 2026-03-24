from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from adminpanel.models import Quiz, Question
from .models import Attempt

@login_required
def student_dashboard(request):
    attempts = Attempt.objects.filter(student=request.user).order_by('-completed_at')
    return render(request, 'student_dashboard.html', {'attempts': attempts})

@login_required
def available_quizzes(request):
    quizzes = Quiz.objects.all().order_by('-created_at')
    return render(request, 'available_quizzes.html', {'quizzes': quizzes})

@login_required
def take_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = Question.objects.filter(quiz=quiz)

    if request.method == "POST":
        score = 0
        for q in questions:
            selected_option = request.POST.get(f'question_{q.id}')
            if selected_option == q.correct_answer:
                score += q.marks
        
        attempt = Attempt.objects.create(
            student=request.user,
            quiz=quiz,
            score=score,
            total_marks=quiz.total_marks
        )
        return redirect('quiz_result', attempt_id=attempt.id)

    return render(request, 'take_quiz.html', {
        'quiz': quiz,
        'questions': questions
    })

@login_required
def quiz_result(request, attempt_id):
    attempt = get_object_or_404(Attempt, id=attempt_id, student=request.user)
    return render(request, 'quiz_result.html', {'attempt': attempt})
