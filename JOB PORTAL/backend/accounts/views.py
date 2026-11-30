from rest_framework import generics, permissions
from rest_framework.exceptions import PermissionDenied
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.permissions import BasePermission
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import User, JobSeekerProfile, RecruiterProfile
from .serializers import (
    RegisterSerializer,
    UserSerializer,
    CustomTokenSerializer,
    JobSeekerProfileSerializer,
    RecruiterProfileSerializer,
    AdminUserSerializer,
)


class IsAdminRole(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "admin"


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class LoginView(TokenObtainPairView):
    serializer_class = CustomTokenSerializer


class MeView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user


class ProfileView(generics.RetrieveUpdateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_serializer_class(self):
        if self.request.user.role == "recruiter":
            return RecruiterProfileSerializer
        return JobSeekerProfileSerializer

    def get_object(self):
        user = self.request.user
        if user.role == "recruiter":
            profile, _ = RecruiterProfile.objects.get_or_create(user=user)
        elif user.role == "jobseeker":
            profile, _ = JobSeekerProfile.objects.get_or_create(user=user)
        else:
            raise PermissionDenied("Admin has no profile.")
        return profile


class AdminUserListView(generics.ListAPIView):
    serializer_class = AdminUserSerializer
    permission_classes = [IsAdminRole]

    def get_queryset(self):
        qs = User.objects.all().order_by("-date_joined")
        role = self.request.query_params.get("role")
        if role:
            qs = qs.filter(role=role)
        return qs


class AdminUserDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = AdminUserSerializer
    permission_classes = [IsAdminRole]
    queryset = User.objects.all()

    def perform_destroy(self, instance):
        if instance == self.request.user:
            raise PermissionDenied("You cannot delete yourself.")
        instance.delete()