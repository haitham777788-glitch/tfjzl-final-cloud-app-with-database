class Question(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    content = models.CharField(max_length=200)
    grade = models.IntegerField(default=0)

    def __str__(self):
        return self.content

    def is_get_score(self, selected_ids):
        all_choices = self.choice_set.count()
        selected_correct = self.choice_set.filter(is_correct=True, id__in=selected_ids).count()
        if all_choices == selected_correct:
            return True
        else:
            return False


class Submission(models.Model):
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE)
    choices = models.ManyToManyField(Choice)
    total_score = models.FloatField(default=0)

    def __str__(self):
        return f"Submission {self.id} - {self.enrollment.user.username}"
    total_score = models.FloatField(default=0)
