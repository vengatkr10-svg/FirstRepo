from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ADMIN = "admin"
    JOBSEEKER = "jobseeker"
    RECRUITER = "recruiter"
    ROLE_CHOICES = [
        (ADMIN, "Admin"),
        (JOBSEEKER, "Job Seeker"),
        (RECRUITER, "Recruiter"),
    ]

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=JOBSEEKER)

    def save(self, *args, **kwargs):
        if self.is_superuser:
            self.role = self.ADMIN
        super().save(*args, **kwargs)

    def _str_(self):
        return f"{self.username} ({self.role})"


class JobSeekerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="jobseeker_profile")
    phone = models.CharField(max_length=15, blank=True)
    skills = models.TextField(blank=True)
    education = models.CharField(max_length=200, blank=True)
    experience_years = models.PositiveIntegerField(default=0)
    resume = models.FileField(upload_to="resumes/", blank=True, null=True)

    def _str_(self):
        return self.user.username


class RecruiterProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="recruiter_profile")
    company_name = models.CharField(max_length=200, blank=True)
    company_website = models.URLField(blank=True)
    phone = models.CharField(max_length=15, blank=True)

    def _str_(self):
        return self.company_name or self.user.username
