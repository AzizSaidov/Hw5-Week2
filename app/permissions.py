from rest_framework.permissions import BasePermission
from .models import MentorAccount, StudentAccount


class AdminPermission(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False

        return MentorAccount.objects.filter(user=request.user, role="admin").exists()


class StudentPermission(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        print(StudentAccount.objects.filter(user=request.user).exists())
        return StudentAccount.objects.filter(user=request.user).exists()


class MentorPermission(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False

        return MentorAccount.objects.filter(user=request.user).exists()
