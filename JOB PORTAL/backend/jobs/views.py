from accounts.models import User
from django.db.models import Q
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Job, Application
from .permissions import IsRecruiter, IsJobSeeker
from .serializers import (
    JobSerializer,
    ApplicationSerializer,
    ApplicationStatusSerializer,
)


class JobListCreateView(generics.ListCreateAPIView):
    serializer_class = JobSerializer

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsRecruiter()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        user = self.request.user
        params = self.request.query_params
        qs = Job.objects.select_related("recruiter")

        if params.get("mine") == "true" and user.role == "recruiter":
            qs = qs.filter(recruiter=user)
        elif user.role != "admin":
            qs = qs.filter(status=Job.OPEN)

        search = params.get("search")
        if search:
            qs = qs.filter(
                Q(title__icontains=search)
                | Q(description__icontains=search)
                | Q(recruiter__recruiter__profilecompany__name__icontains=search)
            )

        location = params.get("location")
        if location:
            qs = qs.filter(location__icontains=location)

        job_type = params.get("job_type")
        if job_type:
            qs = qs.filter(job_type=job_type)

        return qs

    def perform_create(self, serializer):
        serializer.save(recruiter=self.request.user)


class JobDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = JobSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if self.request.method in permissions.SAFE_METHODS or user.role == "admin":
            return Job.objects.all()
        if user.role == "recruiter":
            return Job.objects.filter(recruiter=user)
        return Job.objects.none()


class ApplyJobView(APIView):
    permission_classes = [IsJobSeeker]

    def post(self, request, pk):
        try:
            job = Job.objects.get(pk=pk, status=Job.OPEN)
        except Job.DoesNotExist:
            return Response(
                {"detail": "Job not found or closed."},
                status=status.HTTP_404_NOT_FOUND,
            )

        if Application.objects.filter(job=job, jobseeker=request.user).exists():
            return Response(
                {"detail": "You already applied for this job."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        application = Application.objects.create(job=job, jobseeker=request.user)
        data = ApplicationSerializer(application, context={"request": request}).data
        return Response(data, status=status.HTTP_201_CREATED)


class MyApplicationsView(generics.ListAPIView):
    serializer_class = ApplicationSerializer
    permission_classes = [IsJobSeeker]

    def get_queryset(self):
        return Application.objects.filter(jobseeker=self.request.user).select_related("job")


class JobApplicantsView(generics.ListAPIView):
    serializer_class = ApplicationSerializer
    permission_classes = [IsRecruiter]

    def get_queryset(self):
        return Application.objects.filter(
            job_id=self.kwargs["pk"], job__recruiter=self.request.user
        ).select_related("job", "jobseeker")


class ApplicationStatusView(generics.UpdateAPIView):
    serializer_class = ApplicationStatusSerializer
    permission_classes = [IsRecruiter]
    http_method_names = ["patch", "put"]

    def get_queryset(self):
        return Application.objects.filter(job__recruiter=self.request.user)

class DashboardStatsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user = request.user

        if user.role == "admin":
            data = {
                "total_users": User.objects.count(),
                "total_jobseekers": User.objects.filter(role="jobseeker").count(),
                "total_recruiters": User.objects.filter(role="recruiter").count(),
                "total_jobs": Job.objects.count(),
                "open_jobs": Job.objects.filter(status=Job.OPEN).count(),
                "total_applications": Application.objects.count(),
            }
        elif user.role == "recruiter":
            apps = Application.objects.filter(job__recruiter=user)
            data = {
                "total_jobs": Job.objects.filter(recruiter=user).count(),
                "open_jobs": Job.objects.filter(recruiter=user, status=Job.OPEN).count(),
                "total_applications": apps.count(),
                "applied": apps.filter(status=Application.APPLIED).count(),
                "shortlisted": apps.filter(status=Application.SHORTLISTED).count(),
                "rejected": apps.filter(status=Application.REJECTED).count(),
            }
        else:
            apps = Application.objects.filter(jobseeker=user)
            data = {
                "total_applications": apps.count(),
                "applied": apps.filter(status=Application.APPLIED).count(),
                "shortlisted": apps.filter(status=Application.SHORTLISTED).count(),
                "rejected": apps.filter(status=Application.REJECTED).count(),
            }

        return Response(data)