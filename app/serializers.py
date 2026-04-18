from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import *

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("username", "password")
        extra_kwargs = {
            "password": {"write_only": True}
        }

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            password=validated_data["password"],
        )
        return user










#admin
class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'


class TimeTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = TimeTable
        fields = ("id", "course", "start_time", "end_time", "week_day", "is_exam")



class EnrollStudentToCourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = EnrollStudentToCourse
        fields = ("id", "student", "course", "enrolled_at")
        read_only_fields = ("enrolled_at",)


class EnrollMentorToCourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = EnrollMentorToCourse
        fields = ("id", "mentor", "course", "created_at")
        read_only_fields = ("created_at",)


class AbsentStudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Activity
        fields = ("id", "student", "course", "comment", "created_at")







#student
class StudentAccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentAccount
        fields = ("id", "firstname", "lastname", "birth_date", "address", "avatar")


class UpdateAvatarSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentAccount
        fields = ("avatar",)


class CreateStudentAccountSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())

    class Meta:
        model = StudentAccount
        fields = ("id", "user", "firstname", "lastname", "birth_date", "address", "avatar")


class StudentMyCoursesSerializer(serializers.ModelSerializer):
    class Meta:
        model = EnrollStudentToCourse
        fields = ("id", "student", "course", "enrolled_at")











#mentor
class MentorAccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = MentorAccount
        fields = ("id", "firstname", "lastname", "birth_date", "address", "role")


class CreateMentorAccountSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())

    class Meta:
        model = MentorAccount
        fields = ("id", "user", "firstname", "lastname", "birth_date", "address", "role")


class MentorMyCoursesSerializer(serializers.ModelSerializer):
    class Meta:
        model = EnrollMentorToCourse
        fields = ("id", "mentor", "course", "created_at")


class GradeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grade
        fields = ("id", "student", "course", "grade", "created_at")
        read_only_fields = ("created_at",)

    def validate(self, data):
        user = self.context["request"].user
        mentor = MentorAccount.objects.filter(user=user).first()

        if not mentor:
            raise serializers.ValidationError("Mentor not found.")

        mentor_course = EnrollMentorToCourse.objects.filter(mentor=mentor, course=data["course"] ).exists()

        student_course = EnrollStudentToCourse.objects.filter(student=data["student"], course=data["course"] ).exists()

        if not mentor_course:
            raise serializers.ValidationError("You can create grade only for your course.")

        if not student_course:
            raise serializers.ValidationError("Student is not in this course.")

        return data


class ActivitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Activity
        fields = ("id", "course", "student", "is_absent", "late", "comment", "created_at")
        read_only_fields = ("created_at",)

    def validate(self, data):
        user = self.context["request"].user
        mentor = MentorAccount.objects.filter(user=user).first()

        if not mentor:
            raise serializers.ValidationError("Mentor not found.")

        mentor_course = EnrollMentorToCourse.objects.filter(mentor=mentor, course=data["course"] ).exists()

        student_course = EnrollStudentToCourse.objects.filter(student=data["student"], course=data["course"] ).exists()

        if not mentor_course:
            raise serializers.ValidationError("You can create activity only for your course.")

        if not student_course:
            raise serializers.ValidationError("Student is not in this course.")

        return data


class ExamGradeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExamGrade
        fields = ("id", "student", "course", "grade", "bonus", "created_at")
        read_only_fields = ("created_at",)

    def validate(self, data):
        user = self.context["request"].user
        mentor = MentorAccount.objects.filter(user=user).first()

        if not mentor:
            raise serializers.ValidationError("Mentor not found.")

        mentor_course = EnrollMentorToCourse.objects.filter(mentor=mentor, course=data["course"]).exists()

        student_course = EnrollStudentToCourse.objects.filter(student=data["student"], course=data["course"]).exists()

        if not mentor_course:
            raise serializers.ValidationError("You can create exam grade only for your course.")

        if not student_course:
            raise serializers.ValidationError("Student is not in this course.")

        return data