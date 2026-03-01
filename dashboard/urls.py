from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.home, name='home'),
    path('api/chart-data/', views.chart_data_api, name='chart_data_api'),
    path('reports/', views.reports_view, name='reports'),
    path('reports/export-pdf/', views.export_report_pdf, name='export_report_pdf'),
]
