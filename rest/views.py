from django.shortcuts import render
from rest_framework import generics
from .models import Teacher,Course,Lesson,Student,Enrollment
from .serializers import TeacherSerializer,CourseSerializer,LessonSerializer,StudentSerializer,EnrollmentSerializer
class TeacherListApiView(generics.ListCreateAPIView):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
class CourseCreateApiView(generics.CreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
class LessonEditApiView(generics.UpdateAPIView):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
class StudentDeleteApiView(generics.RetrieveUpdateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
class EnrollmentDetailApiView(generics.RetrieveUpdateAPIView):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer
