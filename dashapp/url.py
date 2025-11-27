from django.urls import path
from django.contrib.auth.decorators import login_required
from . import views
# from .views import (
#     DashboardView, CalendarView, ReportEventsView,
#     ReportListView, ReportDetailView, ReportCreateView


app_name = 'dashapp'
urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('inform/', login_required(views.InformView.as_view()), name='inform'),
    path('signup/',
         views.SignUpView.as_view(),
         name='signup'),
    path('signup_success/',
         views.SignUpSuccessView.as_view(),
         name='signup_success'),
]
