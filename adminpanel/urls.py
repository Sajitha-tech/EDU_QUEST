from django.urls import path
from .views import *

urlpatterns = [
    path('dashboard/', dashboard, name='dashboard'),
    path("create-quiz/", create_quiz, name="create_quiz"),
    path('edit-quiz/<int:quiz_id>/', edit_quiz, name='edit_quiz'),
    path('delete-quiz/<int:quiz_id>/', delete_quiz, name='delete_quiz'),
    path('delete-question/<int:question_id>/', delete_question, name='delete_question'),
    path('student-detail/<int:student_id>/', student_detail, name='student_detail'),
    path('quiz-detail/<int:quiz_id>/', quiz_detail, name='quiz_detail'),
]