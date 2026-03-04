from django.core.mail import send_mail
from django.conf import settings

def calculate_weighted_gpa(enrollment_data):
    """
    Calculates GPA based on course credits and weighted assignment scores.
    Expects a list of dicts: 
    [{'course': {'credits': 4.0}, 'grades': [{'score': 95, 'weight': 0.5}]}]
    """
    total_weighted_points = 0.0
    total_credits = 0.0

    for entry in enrollment_data:
        credits = float(entry['course']['credits'])
        grades = entry['grades']
        
        if not grades:
            continue

        # Calculate the average score for this specific course based on weights
        # Formula: Sum(Score * Weight) / Sum(Weights)
        total_weight = sum(float(g['weight']) for g in grades)
        if total_weight == 0:
            continue
            
        course_avg = sum(float(g['score']) * float(g['weight']) for g in grades) / total_weight

        # Map percentage to 4.0 scale
        if course_avg >= 90: grade_point = 4.0
        elif course_avg >= 80: grade_point = 3.0
        elif course_avg >= 70: grade_point = 2.0
        elif course_avg >= 60: grade_point = 1.0
        else: grade_point = 0.0

        total_weighted_points += (grade_point * credits)
        total_credits += credits

    if total_credits == 0:
        return 0.0
        
    return round(total_weighted_points / total_credits, 2)

def send_absence_alert(student_name, parent_email, date):
    """
    Sends an automated email to parents when a student is marked absent.
    """
    subject = f"Absence Alert: {student_name}"
    message = f"Record: {student_name} was marked absent on {date}. Please contact the office if this is an error."
    email_from = settings.DEFAULT_FROM_EMAIL
    recipient_list = [parent_email]
    
    # This will print to the console if you use the Console Email Backend
    send_mail(subject, message, email_from, recipient_list)