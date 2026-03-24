from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Quiz, Question
from student.models import Attempt
from authentication.models import User


@login_required
def dashboard(request):
    quizzes = Quiz.objects.all().order_by('-id')
    attempts = Attempt.objects.all().order_by('-completed_at')
    students = User.objects.filter(role='student').order_by('-date_joined')
    
    return render(request, "dashboard.html", {
        "quizzes": quizzes,
        "attempts": attempts,
        "students": students
    })


@login_required
def create_quiz(request):
    if request.method == "POST":
        title = request.POST.get("title")
        category = request.POST.get("category")
        duration = request.POST.get("duration")
        total_marks = int(request.POST.get("total_marks") or 0)

        quiz = Quiz.objects.create(
            title=title,
            category=category,
            duration=duration,
            total_marks=total_marks,
            number_of_questions=0
        )

        i = 1
        total_added_marks = 0
        question_count = 0

        while True:
            question_text = request.POST.get(f"question_{i}")
            if not question_text:
                break

            marks = int(request.POST.get(f"marks_{i}") or 0)
            if total_added_marks + marks > total_marks:
                break

            Question.objects.create(
                quiz=quiz,
                question_text=question_text,
                option_a=request.POST.get(f"a_{i}"),
                option_b=request.POST.get(f"b_{i}"),
                option_c=request.POST.get(f"c_{i}"),
                option_d=request.POST.get(f"d_{i}"),
                correct_answer=request.POST.get(f"correct_{i}"),
                marks=marks
            )

            total_added_marks += marks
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
        quiz.duration = request.POST.get("duration")
        total_marks = int(request.POST.get("total_marks") or 0)

        quiz.total_marks = total_marks
        quiz.save()

        Question.objects.filter(quiz=quiz).delete()

        i = 1
        total_added_marks = 0
        question_count = 0

        while True:
            question_text = request.POST.get(f"question_{i}")
            if not question_text:
                break

            marks = int(request.POST.get(f"marks_{i}") or 0)
            if total_added_marks + marks > total_marks:
                break

            Question.objects.create(
                quiz=quiz,
                question_text=question_text,
                option_a=request.POST.get(f"a_{i}"),
                option_b=request.POST.get(f"b_{i}"),
                option_c=request.POST.get(f"c_{i}"),
                option_d=request.POST.get(f"d_{i}"),
                correct_answer=request.POST.get(f"correct_{i}"),
                marks=marks
            )

            total_added_marks += marks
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