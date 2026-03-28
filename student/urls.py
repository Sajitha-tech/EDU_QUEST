from django.urls import path
from .views import *

urlpatterns = [
    path('dashboard/', student_dashboard, name='student_dashboard'),
    path('quizzes/', available_quizzes, name='available_quizzes'),
    path('select-difficulty/<int:quiz_id>/', select_difficulty, name='select_difficulty'),
    path('take-quiz/<int:quiz_id>/', take_quiz, name='take_quiz'),
    path('quiz-result/<int:attempt_id>/', quiz_result, name='quiz_result'),
]

