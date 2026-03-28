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
def select_difficulty(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    return render(request, 'select_difficulty.html', {'quiz': quiz})

@login_required
def take_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    difficulty = request.GET.get('difficulty', 'Easy')
    
    if difficulty == 'Easy':
        active_duration = quiz.duration_easy
    elif difficulty == 'Medium':
        active_duration = quiz.duration_medium
    else:
        active_duration = quiz.duration_hard
        if difficulty == 'Hard':
            difficulty = 'Difficult'

    questions = Question.objects.filter(quiz=quiz, difficulty_level=difficulty)

    if request.method == "POST":
        score = 0
        time_taken = request.POST.get('time_taken', 0)
        try:
            time_taken = int(time_taken)
        except ValueError:
            time_taken = 0

        for q in questions:
            selected_option = request.POST.get(f'question_{q.id}')
            if selected_option == q.correct_answer:
                score += q.marks
        
        total_marks = sum(q.marks for q in questions)
        
        attempt = Attempt.objects.create(
            student=request.user,
            quiz=quiz,
            score=score,
            total_marks=total_marks if total_marks > 0 else 1,
            time_taken=time_taken,
            difficulty_level=difficulty
        )
        return redirect('quiz_result', attempt_id=attempt.id)

    return render(request, 'take_quiz.html', {
        'quiz': quiz,
        'questions': questions,
        'difficulty': difficulty,
        'active_duration': active_duration
    })

@login_required
def quiz_result(request, attempt_id):
    attempt = get_object_or_404(Attempt, id=attempt_id, student=request.user)
    
    percentage = (attempt.score / attempt.total_marks) * 100 if attempt.total_marks > 0 else 0
    passed = False
    
    if attempt.difficulty_level == 'Easy':
        passed = percentage >= 60
    elif attempt.difficulty_level == 'Medium':
        passed = percentage >= 70
    elif attempt.difficulty_level == 'Difficult':
        passed = percentage >= 80

    if request.method == "POST":
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')
        if rating:
            from .models import Feedback
            Feedback.objects.create(
                student=request.user,
                quiz=attempt.quiz,
                rating=int(rating),
                comment=comment
            )
            return render(request, 'quiz_result.html', {'attempt': attempt, 'feedback_submitted': True, 'passed': passed, 'percentage': percentage})

    return render(request, 'quiz_result.html', {'attempt': attempt, 'passed': passed, 'percentage': percentage})
