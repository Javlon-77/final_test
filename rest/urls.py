from django.urls import path
from .views import TeacherListApiView,CourseCreateApiView,LessonEditApiView,StudentDeleteApiView,EnrollmentDetailApiView

urlpatterns = [
    path('teachers/',TeacherListApiView.as_view(), name='teacherlist'),
    path('courses/',CourseCreateApiView.as_view(), name='coursecreate'),
    path('lessons/<int:pk>/',LessonEditApiView.as_view(), name='lessonedit'),
    path('students/<int:pk>/',StudentDeleteApiView.as_view(), name='studentdelete'),
    path('enrollments/<int:pk>',EnrollmentDetailApiView.as_view(), name='enrollmentdetail'),
]