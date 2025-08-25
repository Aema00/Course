from rest_framework import serializers
from .models import User, Course, Lesson, Assignment, Exam, Certificate, Review, Strike


class StrikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Strike
        fields = ["date", "is_active"]


class StudentProfileSerializer(serializers.ModelSerializer):
    total_strikes = serializers.SerializerMethodField()
    active_days = serializers.SerializerMethodField()
    last_strike = serializers.SerializerMethodField()
    strike_history = StrikeSerializer(source="strikes", many=True)

    class Meta:
        model = User
        fields = [
            "id", "username", "first_name", "last_name", "full_name",
            "total_strikes", "active_days", "last_strike", "strike_history"
        ]

    def get_total_strikes(self, obj):
        return obj.strikes.count()

    def get_active_days(self, obj):
        return obj.strikes.filter(is_active=True).count()

    def get_last_strike(self, obj):
        last = obj.strikes.order_by('-date').first()
        return last.date if last else None
