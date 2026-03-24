from django.db import models

class Quiz(models.Model):

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    duration = models.IntegerField()
    total_marks = models.IntegerField()
    number_of_questions = models.IntegerField()



    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Question(models.Model):

    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    question_text = models.TextField()

    option_a = models.CharField(max_length=200)
    option_b = models.CharField(max_length=200)
    option_c = models.CharField(max_length=200)
    option_d = models.CharField(max_length=200)

    marks = models.IntegerField(default=1)

    correct_answer = models.CharField(max_length=1)

    @property
    def options_dict(self):
        return {
            'A': self.option_a,
            'B': self.option_b,
            'C': self.option_c,
            'D': self.option_d,
        }

    def __str__(self):
        return self.question_text