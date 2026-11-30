from rest_framework import serializers
from .models import Job, Application


class JobSerializer(serializers.ModelSerializer):
    recruiter_name = serializers.CharField(source="recruiter.username", read_only=True)
    company_name = serializers.SerializerMethodField()
    applications_count = serializers.IntegerField(source="applications.count", read_only=True)

    class Meta:
        model = Job
        fields = [
            "id", "title", "description", "location", "salary",
            "job_type", "status", "created_at",
            "recruiter_name", "company_name", "applications_count",
        ]
        read_only_fields = ["created_at"]

    def get_company_name(self, obj):
        profile = getattr(obj.recruiter, "recruiter_profile", None)
        return profile.company_name if profile else ""


class ApplicationSerializer(serializers.ModelSerializer):
    job_title = serializers.CharField(source="job.title", read_only=True)
    job_location = serializers.CharField(source="job.location", read_only=True)
    jobseeker_name = serializers.CharField(source="jobseeker.username", read_only=True)
    jobseeker_email = serializers.CharField(source="jobseeker.email", read_only=True)
    resume = serializers.SerializerMethodField()

    class Meta:
        model = Application
        fields = [
            "id", "job", "job_title", "job_location",
            "jobseeker_name", "jobseeker_email", "resume",
            "status", "applied_at",
        ]
        read_only_fields = ["job", "status", "applied_at"]

    def get_resume(self, obj):
        profile = getattr(obj.jobseeker, "jobseeker_profile", None)
        if profile and profile.resume:
            request = self.context.get("request")
            url = profile.resume.url
            return request.build_absolute_uri(url) if request else url
        return None


class ApplicationStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = ["status"]