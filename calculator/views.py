from django.shortcuts import render
from .forms import MarksForm

def calculate_result(request):
    result = None
    total = 0
    average = 0
    percentage = 0

    if request.method == 'POST':
        form = MarksForm(request.POST)
        if form.is_valid():
            marks = [
                form.cleaned_data['subject1'],
                form.cleaned_data['subject2'],
                form.cleaned_data['subject3'],
                form.cleaned_data['subject4'],
                form.cleaned_data['subject5']
            ]
            total = sum(marks)
            average = total / 5
            percentage = (total / 500) * 100

            if percentage >= 40:
                result = '<strong style="color:green;">Pass</strong>'
            else:
                result = '<strong style="color:red;">Fail</strong>'
    else:
        form = MarksForm()

    return render(request, 'home.html', {
        'form': form,
        'result': result,
        'total': total,
        'average': round(average, 2),
        'percentage': round(percentage, 2),
    })
