from django.db import models
from django.conf import settings
from adminpanel.models import Quiz

class Attempt(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    difficulty_level = models.CharField(max_length=20, default='Easy')
    score = models.IntegerField()
    total_marks = models.IntegerField()
    time_taken = models.IntegerField(default=0, help_text="Time taken in seconds")
    completed_at = models.DateTimeField(auto_now_add=True)


    @property
    def time_taken_formatted(self):
        mins = self.time_taken // 60
        secs = self.time_taken % 60
        return f"{mins}m {secs}s"

    def __str__(self):
        return f"{self.student.username} - {self.quiz.title} ({self.score}/{self.total_marks})"

class Feedback(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Feedback by {self.student.username} for {self.quiz.title} ({self.rating}/5)"
