from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.contrib.auth import get_user_model

# The dot (.) means "this current folder"
from .models import Enrollment, Classroom, StudentProfile, Attendance
from .services import calculate_weighted_gpa # <--- Check your spelling in services.py!

# This gets the model defined in AUTH_USER_MODEL
User = get_user_model()

@login_required
def dashboard(request):
    user = request.user
    context = {'user': user}

    if user.role == 'ADMIN':
        q = request.GET.get('q', '')
        # We use .select_related to avoid errors if profiles aren't fully set up
        context['search_results'] = StudentProfile.objects.filter(
            Q(user__first_name__icontains=q) | Q(user__last_name__icontains=q)
        ).select_related('user')

    elif user.role == 'TEACHER':
        context['teacher_classes'] = Classroom.objects.filter(teacher=user)

    else: # Student/Parent logic
        target = user
        if user.role == 'PARENT':
            target = User.objects.filter(student_profile__parent=user).first()
        
        if target:
            enrollments = Enrollment.objects.filter(student=target)
            context['enrollments'] = enrollments
            
            # Formatting data for the service function
            data = []
            for e in enrollments:
                data.append({
                    'course': {'credits': float(e.classroom.course.credits)},
                    'grades': [{'score': float(g.score), 'weight': float(g.weight)} for g in e.grades.all()]
                })
            context['gpa'] = calculate_weighted_gpa(data)
        else:
            context['gpa'] = "N/A"

    return render(request, 'dashboard.html', context)