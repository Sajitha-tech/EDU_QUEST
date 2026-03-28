from django.db import models

class Quiz(models.Model):
    DIFFICULTY_CHOICES = (
        ('Easy', 'Easy'),
        ('Medium', 'Medium'),
        ('Hard', 'Hard'),
    )

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    difficulty_level = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default='Medium')
    
    marks_easy = models.IntegerField(default=0)
    marks_medium = models.IntegerField(default=0)
    marks_hard = models.IntegerField(default=0)
    
    duration_easy = models.IntegerField(default=0)
    duration_medium = models.IntegerField(default=0)
    duration_hard = models.IntegerField(default=0)
    number_of_questions = models.IntegerField()



    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Question(models.Model):
    DIFFICULTY_CHOICES = (
        ('Easy', 'Easy'),
        ('Medium', 'Medium'),
        ('Difficult', 'Difficult'),
    )

    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    question_text = models.TextField()
    difficulty_level = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default='Easy')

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