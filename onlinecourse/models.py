selected_ids = list(submission.choices.values_list('id', flat=True))
total_score = 0

for question in course.question_set.all():
    if question.is_get_score(selected_ids):
        total_score += question.grade

context = {
    'course': course,
    'submission': submission,
    'selected_ids': selected_ids,
    'grade': total_score,
}
return render(request, 'onlinecourse/exam_result_bootstrap.html', context)
