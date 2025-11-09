from rest_framework import serializers
from .models import Employee, Student

class EmployeeSerializer(serializers.ModelSerializer):
    is_senior = serializers.SerializerMethodField()

    class Meta:
        model = Employee
        fields = ['id', 'full_name', 'position', 'age', 'salary', 'is_senior']

    def get_is_senior(self, hodim):
        return hodim.age >= 40
    
    def validate_age(self, value):
        if value < 18:
            raise serializers.ValidationError("Yoshingiz 18 yoshdan katta bolishi kerak")
        return value
    

class StudentSerializer(serializers.ModelSerializer):
    grade = serializers.SerializerMethodField()

    class Meta:
        model = Student
        fields = ['id', 'name', 'subject', 'score', 'grade']


    def get_grade(self, student):
        if student.score >= 90:
            return 'A'
        elif student.score >= 80:
            return 'B'
        elif student.score >= 70:
            return 'C'
        elif student.score >= 60:
            return 'D'
        else:
            return 'F'
            
    def validate_score(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError("Baxosi 0 va 100 orasida bolishi kerak")
        return value