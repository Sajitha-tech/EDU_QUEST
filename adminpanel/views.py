from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Quiz, Question
from student.models import Attempt, Feedback
from django.db.models import Avg, Count, Max
from authentication.models import User

@login_required
def dashboard(request):
    quizzes = Quiz.objects.all().order_by('-id')
    attempts = Attempt.objects.all().order_by('-completed_at')
    students = User.objects.filter(role='student').order_by('-date_joined')
    
    quiz_performance = Quiz.objects.annotate(
        attempt_count=Count('attempt'),
        average_score=Avg('attempt__score'),
        highest_score=Max('attempt__score')
    ).order_by('-attempt_count')

    top_scorers = Attempt.objects.select_related('student', 'quiz').order_by('-score')[:10]
    feedbacks = Feedback.objects.select_related('student', 'quiz').order_by('-created_at')
    
    return render(request, "dashboard.html", {
        "quizzes": quizzes,
        "attempts": attempts,
        "students": students,
        "quiz_performance": quiz_performance,
        "top_scorers": top_scorers,
        "feedbacks": feedbacks
    })


@login_required
def create_quiz(request):
    if request.method == "POST":
        title = request.POST.get("title")
        category = request.POST.get("category")
        difficulty_level = request.POST.get("difficulty_level", "Medium")
        duration_easy = request.POST.get("duration_easy", 0)
        duration_medium = request.POST.get("duration_medium", 0)
        duration_hard = request.POST.get("duration_hard", 0)
        
        marks_easy = int(request.POST.get("marks_easy") or 0)
        marks_medium = int(request.POST.get("marks_medium") or 0)
        marks_hard = int(request.POST.get("marks_hard") or 0)

        quiz = Quiz.objects.create(
            title=title,
            category=category,
            difficulty_level=difficulty_level,
            duration_easy=duration_easy,
            duration_medium=duration_medium,
            duration_hard=duration_hard,
            marks_easy=marks_easy,
            marks_medium=marks_medium,
            marks_hard=marks_hard,
            number_of_questions=0
        )

        i = 1
        added_easy = 0
        added_medium = 0
        added_hard = 0
        question_count = 0

        while True:
            question_text = request.POST.get(f"question_{i}")
            if not question_text:
                break

            q_diff = request.POST.get(f"difficulty_{i}", "Medium")
            marks = int(request.POST.get(f"marks_{i}") or 0)

            if q_diff == "Easy" and added_easy + marks > marks_easy:
                break
            elif q_diff == "Medium" and added_medium + marks > marks_medium:
                break
            elif q_diff in ["Hard", "Difficult"] and added_hard + marks > marks_hard:
                break

            Question.objects.create(
                quiz=quiz,
                question_text=question_text,
                option_a=request.POST.get(f"a_{i}"),
                option_b=request.POST.get(f"b_{i}"),
                option_c=request.POST.get(f"c_{i}"),
                option_d=request.POST.get(f"d_{i}"),
                correct_answer=request.POST.get(f"correct_{i}"),
                difficulty_level=q_diff,
                marks=marks
            )

            if q_diff == "Easy":
                added_easy += marks
            elif q_diff == "Medium":
                added_medium += marks
            else:
                added_hard += marks

            question_count += 1
            i += 1

        quiz.number_of_questions = question_count
        quiz.save()
        return redirect("dashboard")

    return render(request, "create_quiz.html")


@login_required
def edit_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = Question.objects.filter(quiz=quiz)

    if request.method == "POST":
        quiz.title = request.POST.get("title")
        quiz.category = request.POST.get("category")
        quiz.difficulty_level = request.POST.get("difficulty_level", "Medium")
        duration_easy = request.POST.get("duration_easy", 0)
        duration_medium = request.POST.get("duration_medium", 0)
        duration_hard = request.POST.get("duration_hard", 0)
        
        marks_easy = int(request.POST.get("marks_easy") or 0)
        marks_medium = int(request.POST.get("marks_medium") or 0)
        marks_hard = int(request.POST.get("marks_hard") or 0)

        quiz.duration_easy = duration_easy
        quiz.duration_medium = duration_medium
        quiz.duration_hard = duration_hard
        quiz.marks_easy = marks_easy
        quiz.marks_medium = marks_medium
        quiz.marks_hard = marks_hard
        quiz.save()

        Question.objects.filter(quiz=quiz).delete()

        i = 1
        added_easy = 0
        added_medium = 0
        added_hard = 0
        question_count = 0

        while True:
            question_text = request.POST.get(f"question_{i}")
            if not question_text:
                break

            q_diff = request.POST.get(f"difficulty_{i}", "Medium")
            marks = int(request.POST.get(f"marks_{i}") or 0)

            if q_diff == "Easy" and added_easy + marks > marks_easy:
                break
            elif q_diff == "Medium" and added_medium + marks > marks_medium:
                break
            elif q_diff in ["Hard", "Difficult"] and added_hard + marks > marks_hard:
                break

            Question.objects.create(
                quiz=quiz,
                question_text=question_text,
                option_a=request.POST.get(f"a_{i}"),
                option_b=request.POST.get(f"b_{i}"),
                option_c=request.POST.get(f"c_{i}"),
                option_d=request.POST.get(f"d_{i}"),
                correct_answer=request.POST.get(f"correct_{i}"),
                difficulty_level=q_diff,
                marks=marks
            )

            if q_diff == "Easy":
                added_easy += marks
            elif q_diff == "Medium":
                added_medium += marks
            else:
                added_hard += marks

            question_count += 1
            i += 1

        quiz.number_of_questions = question_count
        quiz.save()
        return redirect("dashboard")

    return render(request, "edit_quiz.html", {
        "quiz": quiz,
        "questions": questions
    })


@login_required
def delete_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    quiz.delete()
    return redirect("dashboard")


@login_required
def delete_question(request, question_id):
    question = get_object_or_404(Question, id=question_id)
    quiz_id = question.quiz.id
    question.delete()
    return redirect("edit_quiz", quiz_id)

@login_required
def student_detail(request, student_id):
    student = get_object_or_404(User, id=student_id, role='student')
    attempts = Attempt.objects.filter(student=student).select_related('quiz').order_by('-completed_at')
    feedbacks = Feedback.objects.filter(student=student).select_related('quiz').order_by('-created_at')
    
    # Calculate performance metrics
    total_quizzes = attempts.count()
    if total_quizzes > 0:
        avg_score = attempts.aggregate(Avg('score'))['score__avg'] or 0
        max_score = attempts.aggregate(Max('score'))['score__max'] or 0
    else:
        avg_score = 0
        max_score = 0
    
    return render(request, "student_detail.html", {
        "student": student,
        "attempts": attempts,
        "feedbacks": feedbacks,
        "total_quizzes": total_quizzes,
        "avg_score": avg_score,
        "max_score": max_score,
    })


@login_required
def quiz_detail(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    attempts = Attempt.objects.filter(quiz=quiz).select_related('student').order_by('-completed_at')
    
    # Calculate performance metrics for this specific quiz
    total_participants = attempts.values('student').distinct().count()
    total_attempts = attempts.count()
    if total_attempts > 0:
        avg_score = attempts.aggregate(Avg('score'))['score__avg'] or 0
        max_score = attempts.aggregate(Max('score'))['score__max'] or 0
    else:
        avg_score = 0
        max_score = 0
        
    return render(request, "quiz_detail.html", {
        "quiz": quiz,
        "attempts": attempts,
        "total_participants": total_participants,
        "total_attempts": total_attempts,
        "avg_score": avg_score,
        "max_score": max_score,
    })
