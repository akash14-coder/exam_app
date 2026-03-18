from rest_framework import serializers
from .models import Exam, ExamDate

class ExamDateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExamDate
        fields = ('date_type', 'date')

class ExamSerializer(serializers.ModelSerializer):
    dates = ExamDateSerializer(many=True, read_only=True)

    class Meta:
        model = Exam
        fields = '__all__'
