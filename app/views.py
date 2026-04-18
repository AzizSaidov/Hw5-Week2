from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.http import Http404
from django.utils import timezone

from rest_framework_simplejwt.tokens import RefreshToken

from .permissions import AdminPermission, MentorPermission, StudentPermission
from .models import *
from .serializers import *

from rest_framework.generics import (
    CreateAPIView,
    ListAPIView,
    ListCreateAPIView,
    RetrieveAPIView,
    RetrieveUpdateDestroyAPIView,
    UpdateAPIView,
)


class RegisterView(CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class LogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(
                {"detail": "Logout successful"},
                status=status.HTTP_205_RESET_CONTENT
            )
        except Exception:
            return Response(
                {"detail": "Invalid token"},
                status=status.HTTP_400_BAD_REQUEST
            )









#admin
class CreateStudentAccountView(CreateAPIView):
    serializer_class = CreateStudentAccountSerializer
    permission_classes = [AdminPermission]


class CreateMentorAccountView(CreateAPIView):
    serializer_class = CreateMentorAccountSerializer
    permission_classes = [AdminPermission]





class CourseListCreateView(ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [AdminPermission]

class CourseDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [AdminPermission]



class StudentListCreateView(ListCreateAPIView):
    queryset = StudentAccount.objects.all()
    serializer_class = CreateStudentAccountSerializer
    permission_classes = [AdminPermission]


class StudentDetailView(RetrieveUpdateDestroyAPIView):
    queryset = StudentAccount.objects.all()
    serializer_class = CreateStudentAccountSerializer
    permission_classes = [AdminPermission]



class MentorListCreateView(ListCreateAPIView):
    queryset = MentorAccount.objects.all()
    serializer_class = CreateMentorAccountSerializer
    permission_classes = [AdminPermission]


class MentorDetailView(RetrieveUpdateDestroyAPIView):
    queryset = MentorAccount.objects.all()
    serializer_class = CreateMentorAccountSerializer
    permission_classes = [AdminPermission]







class EnrollStudentToCourseView(CreateAPIView):
    serializer_class = EnrollStudentToCourseSerializer
    permission_classes = [AdminPermission]

class EnrollMentorToCourseView(CreateAPIView):
    serializer_class = EnrollMentorToCourseSerializer
    permission_classes = [AdminPermission]





class AddTimeTableView(CreateAPIView):
    serializer_class = TimeTableSerializer
    permission_classes = [AdminPermission]



class AbsentStudentsByDayView(ListAPIView):
    serializer_class = AbsentStudentSerializer
    permission_classes = [AdminPermission]

    def get_queryset(self):
        today = timezone.localdate()
        return Activity.objects.filter(is_absent=True, created_at__date=today)









#student
class StudentMyCoursesView(ListAPIView):
    serializer_class = StudentMyCoursesSerializer
    permission_classes = [StudentPermission]

    def get_queryset(self):
        student = StudentAccount.objects.filter(user=self.request.user).first()

        if not student:
            return EnrollStudentToCourse.objects.none()

        return EnrollStudentToCourse.objects.filter(student=student)



class StudentMyCourseDetailView(RetrieveAPIView):
    queryset = EnrollStudentToCourse.objects.all()
    serializer_class = StudentMyCoursesSerializer
    permission_classes = [StudentPermission]

    def get_object(self):
        obj = EnrollStudentToCourse.objects.filter(pk=self.kwargs["pk"]).first()

        if not obj:
            raise Http404

        if obj.student.user != self.request.user:
            raise Http404

        return obj



class UpdateAvatarView(UpdateAPIView):
    queryset = StudentAccount.objects.all()
    serializer_class = UpdateAvatarSerializer
    permission_classes = [StudentPermission]

    def get_object(self):
        obj = StudentAccount.objects.filter(pk=self.kwargs["pk"]).first()

        if not obj:
            raise Http404

        if obj.user != self.request.user:
            raise Http404

        return obj



class StudentListStudentsView(ListAPIView):
    serializer_class = StudentAccountSerializer
    permission_classes = [StudentPermission]

    def get_queryset(self):
        student = StudentAccount.objects.filter(user=self.request.user).first()
    
        if not student:
            return StudentAccount.objects.none()
    
        my_courses = EnrollStudentToCourse.objects.filter(student=student)
        return StudentAccount.objects.filter(enrollments__in=my_courses).distinct()














#mentor
class MentorMyCoursesView(ListAPIView):
    serializer_class = MentorMyCoursesSerializer
    permission_classes = [MentorPermission]

    def get_queryset(self):
        mentor = MentorAccount.objects.filter(user=self.request.user).first()

        if not mentor:
            return EnrollMentorToCourse.objects.none()

        return EnrollMentorToCourse.objects.filter(mentor=mentor)



class MentorMyCourseDetailView(RetrieveAPIView):
    queryset = EnrollMentorToCourse.objects.all()
    serializer_class = MentorMyCoursesSerializer
    permission_classes = [MentorPermission]

    def get_object(self):
        obj = EnrollMentorToCourse.objects.filter(pk=self.kwargs["pk"]).first()

        if not obj:
            raise Http404

        if obj.mentor.user != self.request.user:
            raise Http404

        return obj



class CreateGradeView(CreateAPIView):
    serializer_class = GradeSerializer
    permission_classes = [MentorPermission]
    queryset = Grade.objects.all()



class CreateActivityView(CreateAPIView):
    serializer_class = ActivitySerializer
    permission_classes = [MentorPermission]
    queryset = Activity.objects.all()



class CreateExamGradeView(CreateAPIView):
    serializer_class = ExamGradeSerializer
    permission_classes = [MentorPermission]
    queryset = ExamGrade.objects.all()



class MentorListStudentsView(ListAPIView):
    serializer_class = StudentAccountSerializer
    permission_classes = [MentorPermission]

    def get_queryset(self):
        mentor = MentorAccount.objects.filter(user=self.request.user).first()

        if not mentor:
            return StudentAccount.objects.none()

        my_courses = EnrollMentorToCourse.objects.filter(mentor=mentor)
        return StudentAccount.objects.filter(enrollments__course__mentor_enrollments__in=my_courses).distinct()



class MentorStudentDetailView(RetrieveAPIView):
    queryset = StudentAccount.objects.all()
    serializer_class = StudentAccountSerializer
    permission_classes = [MentorPermission]

    def get_object(self):
        obj = StudentAccount.objects.filter(pk=self.kwargs["pk"]).first()

        if not obj:
            raise Http404

        mentor = MentorAccount.objects.filter(user=self.request.user).first()

        if not mentor:
            raise Http404

        my_courses = EnrollMentorToCourse.objects.filter(mentor=mentor)
        student_courses = EnrollStudentToCourse.objects.filter(student=obj)

        for i in my_courses:
            for j in student_courses:
                if i.course == j.course:
                    return obj

        raise Http404
