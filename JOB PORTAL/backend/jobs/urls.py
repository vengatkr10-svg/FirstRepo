# from django.urls import path
# from .views import JobListCreateView, JobDetailView

# urlpatterns = [
#     path("", JobListCreateView.as_view()),
#     path("<int:pk>/", JobDetailView.as_view()),
# ]
from django.urls import path
from .views import (
    JobListCreateView,
    JobDetailView,
    ApplyJobView,
    MyApplicationsView,
    JobApplicantsView,
    ApplicationStatusView,
    DashboardStatsView,
)

urlpatterns = [
    path("", JobListCreateView.as_view()),
    path("<int:pk>/", JobDetailView.as_view()),
    path("<int:pk>/apply/", ApplyJobView.as_view()),
    path("<int:pk>/applicants/",JobApplicantsView.as_view()),
    path("my-applications/", MyApplicationsView.as_view()),
    path("applications/<int:pk>/status/",ApplicationStatusView.as_view()),
    path("dashboard/",DashboardStatsView.as_view()),
]