from django.db import models

class Exam(models.Model):
    CATEGORY_CHOICES = (
        ('Central Govt', 'Central Govt'),
        ('State Govt', 'State Govt'),
        ('PSU', 'PSU'),
        ('Engineering', 'Engineering'),
        ('Medical', 'Medical'),
        ('Management', 'Management'),
        ('Defence', 'Defence'),
        ('Banking', 'Banking'),
        ('Other', 'Other')
    )

    name = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    conducting_body = models.CharField(max_length=200)
    eligibility = models.TextField(help_text="Age, education, nationality etc.")
    syllabus = models.TextField()
    official_link = models.URLField(blank=True, null=True)
    vacancies = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class ExamDate(models.Model):
    TYPE_CHOICES = (
        ('notification', 'Notification'),
        ('application_start', 'Application Start'),
        ('application_end', 'Application End'),
        ('exam', 'Exam Date'),
        ('result', 'Result Date')
    )
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='dates')
    date_type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    date = models.DateField()

    def __str__(self):
        return f"{self.exam.name} - {self.get_date_type_display()} - {self.date}"
