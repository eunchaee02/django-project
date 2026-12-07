
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.core.paginator import Paginator

from .models import Student, Teacher
from .forms import StudentForm, TeacherForm


# STUDENT VIEWS

def student_create(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm()

    return render(
        request,
        'students/student_form.html',
        {
            'form': form,
            'title': 'Add Student',
        }
    )


def student_list(request):

    modal_form = StudentForm()
    modal_action = ''
    modal_record_id = ''
    show_modal = False

    # HANDLE MODAL ACTIONS

    if request.method == 'POST':

        modal_action = request.POST.get('modal_action')

        if modal_action == 'add':

            modal_form = StudentForm(request.POST)

            if modal_form.is_valid():
                modal_form.save()
                return redirect('student_list')

            show_modal = True

        elif modal_action == 'edit':

            modal_record_id = request.POST.get('record_id')

            student = get_object_or_404(
                Student,
                id=modal_record_id
            )

            modal_form = StudentForm(
                request.POST,
                instance=student
            )

            if modal_form.is_valid():
                modal_form.save()
                return redirect('student_list')

            show_modal = True

        elif modal_action == 'delete':

            student_id = request.POST.get('record_id')

            student = get_object_or_404(
                Student,
                id=student_id
            )

            student.delete()

            return redirect('student_list')


    # GET STUDENTS

    students = Student.objects.all().order_by('id')


    # SEARCH

    search = request.GET.get('search', '')

    if search:
        students = students.filter(
            Q(first_name__icontains=search) |
            Q(middle_name__icontains=search) |
            Q(last_name__icontains=search) |
            Q(student_id__icontains=search) |
            Q(email__icontains=search)
        )


    # FILTER BY COURSE

    course = request.GET.get('course', '')

    if course:
        students = students.filter(course=course)


    # FILTER BY YEAR LEVEL

    year_level = request.GET.get('year_level', '')

    if year_level:
        students = students.filter(year_level=year_level)


    # PAGINATION

    paginator = Paginator(students, 5)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)


    # GET COURSES

    courses = Student.objects.values_list(
        'course',
        flat=True
    ).distinct()


    # GET YEAR LEVELS

    year_levels = Student.objects.values_list(
        'year_level',
        flat=True
    ).distinct().order_by('year_level')


    return render(
        request,
        'students/student_list.html',
        {
            'students': page_obj,
            'page_obj': page_obj,
            'search': search,
            'selected_course': course,
            'selected_year_level': year_level,
            'courses': courses,
            'year_levels': year_levels,

            # MODAL DATA
            'modal_form': modal_form,
            'modal_action': modal_action,
            'modal_record_id': modal_record_id,
            'show_modal': show_modal,
        }
    )


def student_update(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':

        form = StudentForm(
            request.POST,
            instance=student
        )

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'students/student_form.html',
        {
            'form': form,
            'title': 'Update Student'
        }
    )


def student_delete(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(
        request,
        'students/student_confirm_delete.html',
        {'student': student}
    )


# TEACHER VIEWS

def teacher_list(request):

    modal_form = TeacherForm()
    modal_action = ''
    modal_record_id = ''
    show_modal = False

    # HANDLE MODAL ACTIONS

    if request.method == 'POST':

        modal_action = request.POST.get('modal_action')

        if modal_action == 'add':

            modal_form = TeacherForm(request.POST)

            if modal_form.is_valid():
                modal_form.save()
                return redirect('teacher_list')

            show_modal = True

        elif modal_action == 'edit':

            modal_record_id = request.POST.get('record_id')

            teacher = get_object_or_404(
                Teacher,
                id=modal_record_id
            )

            modal_form = TeacherForm(
                request.POST,
                instance=teacher
            )

            if modal_form.is_valid():
                modal_form.save()
                return redirect('teacher_list')

            show_modal = True

        elif modal_action == 'delete':

            teacher_id = request.POST.get('record_id')

            teacher = get_object_or_404(
                Teacher,
                id=teacher_id
            )

            teacher.delete()

            return redirect('teacher_list')


    # GET TEACHERS

    teachers = Teacher.objects.all().order_by('id')


    # SEARCH

    search = request.GET.get('search', '')

    if search:
        teachers = teachers.filter(
            Q(first_name__icontains=search) |
            Q(middle_name__icontains=search) |
            Q(last_name__icontains=search) |
            Q(teacher_id__icontains=search) |
            Q(email__icontains=search)
        )


    # FILTER BY SUBJECT

    subject = request.GET.get('subject', '')

    if subject:
        teachers = teachers.filter(subject=subject)


    # PAGINATION

    paginator = Paginator(teachers, 5)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)


    # GET SUBJECTS

    subjects = Teacher.objects.values_list(
        'subject',
        flat=True
    ).distinct()


    return render(
        request,
        'students/teacher_list.html',
        {
            'teachers': page_obj,
            'page_obj': page_obj,
            'search': search,
            'selected_subject': subject,
            'subjects': subjects,

            # MODAL DATA
            'modal_form': modal_form,
            'modal_action': modal_action,
            'modal_record_id': modal_record_id,
            'show_modal': show_modal,
        }
    )


def teacher_add(request):

    if request.method == 'POST':

        form = TeacherForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('teacher_list')

    else:
        form = TeacherForm()

    return render(
        request,
        'students/teacher_form.html',
        {
            'form': form,
            'title': 'Add Teacher'
        }
    )


def teacher_edit(request, id):

    teacher = get_object_or_404(Teacher, id=id)

    if request.method == 'POST':

        form = TeacherForm(
            request.POST,
            instance=teacher
        )

        if form.is_valid():
            form.save()
            return redirect('teacher_list')

    else:
        form = TeacherForm(instance=teacher)

    return render(
        request,
        'students/teacher_form.html',
        {
            'form': form,
            'title': 'Edit Teacher'
        }
    )


def teacher_delete(request, id):

    teacher = get_object_or_404(Teacher, id=id)

    if request.method == 'POST':
        teacher.delete()
        return redirect('teacher_list')

    return render(
        request,
        'students/teacher_confirm_delete.html',
        {'teacher': teacher}
    )


# DASHBOARD

def dashboard(request):

    student_count = Student.objects.count()
    teacher_count = Teacher.objects.count()

    recent_students = Student.objects.order_by('-id')[:5]
    recent_teachers = Teacher.objects.order_by('-id')[:5]

    return render(
        request,
        'students/dashboard.html',
        {
            'student_count': student_count,
            'teacher_count': teacher_count,
            'recent_students': recent_students,
            'recent_teachers': recent_teachers,
        }
    )
def home(request):
    return render(request, 'students/home.html')