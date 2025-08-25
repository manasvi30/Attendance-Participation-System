from django.urls import path
from . import views

urlpatterns = [
    path("predict/", views.grade_prediction, name="grade_prediction"),
    path("performance/", views.performance_analysis, name="performance_analysis"),
    path("recommendations/", views.recommendations, name="recommendations"),
]
