from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)
from .views import *

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('adminn/create-student/', CreateStudentAccountView.as_view()),
    path('adminn/create-mentor/', CreateMentorAccountView.as_view()),


    path('adminn/courses/', CourseListCreateView.as_view()),
    path('adminn/courses/<int:pk>/', CourseDetailView.as_view()),

    path('adminn/students/', StudentListCreateView.as_view()),
    path('adminn/students/<int:pk>/', StudentDetailView.as_view()),

    path('adminn/mentors/', MentorListCreateView.as_view()),
    path('adminn/mentors/<int:pk>/', MentorDetailView.as_view()),


    path('adminn/enroll-student/', EnrollStudentToCourseView.as_view()),
    path('adminn/enroll-mentor/', EnrollMentorToCourseView.as_view()),


    path('adminn/add-timetable/', AddTimeTableView.as_view()),
    path('adminn/absent-students/', AbsentStudentsByDayView.as_view()),



    path('student/my-courses/', StudentMyCoursesView.as_view()),
    path('student/my-courses/<int:pk>/', StudentMyCourseDetailView.as_view()),
    path('student/update-avatar/<int:pk>/', UpdateAvatarView.as_view()),
    path('student/list-students/', StudentListStudentsView.as_view()),


    path('mentor/my-courses/', MentorMyCoursesView.as_view()),
    path('mentor/my-courses/<int:pk>/', MentorMyCourseDetailView.as_view()),
    path('mentor/create-grade/', CreateGradeView.as_view()),
    path('mentor/create-activity/', CreateActivityView.as_view()),
    path('mentor/create-exam-grade/', CreateExamGradeView.as_view()),
    path('mentor/list-students/', MentorListStudentsView.as_view()),
    path('mentor/student/<int:pk>/', MentorStudentDetailView.as_view()),
]
