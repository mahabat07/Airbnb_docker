from django.contrib.auth import authenticate

from .models import (City,UserProfile,Rules,Property,
                     PropertyImage,Booking,Review)
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken


class UserProfileRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name',
                  'age', 'phone_number', )
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

class UserProfileLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id','city_name']


class CitySimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']


class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = ['image']


class ReviewSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['comment','created_at']


class PropertyListSerializer(serializers.ModelSerializer):
    property_image = PropertyImageSerializer(many=True, read_only=True)
    city = CitySimpleSerializer()
    get_avg_rating = serializers.SerializerMethodField()
    get_count_people = serializers.SerializerMethodField()
    reviews = ReviewSimpleSerializer()
    class Meta:
        model = Property
        fields = ['id','city','reviews','property_image','property_role','price','get_avg_rating','get_count_people']

    def get_avg_rating(self,obj):
        return obj.get_avg_rating()

    def get_count_people(self,obj):
        return obj.get_count_people()


class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id','avatar','first_name','last_name','user_role']

class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class RulesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rules
        fields = ['rules_image','rules_name']


class UserSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name','user_role']

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['check_in','check_out','status','created_at']



class PropertyDetailSerializer(serializers.ModelSerializer):
    property_image = PropertyImageSerializer(many=True, read_only= True)
    city = CitySimpleSerializer()
    owner = UserSimpleSerializer()
    rules = RulesSerializer(many= True , read_only= True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_people = serializers.SerializerMethodField()
    reviews = ReviewSimpleSerializer()
    booking_property = BookingSerializer(many= True)

    class Meta:
        model = Property
        fields = ['city','title','property_image','address','postal_code',
                  'property_role','max_guests','bedrooms','bathrooms','rules',
                  'owner','price','get_avg_rating','get_count_people',
                  'is_active','description','reviews','booking_property','property_video']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_people(self,obj):
        return obj.get_count_people()



class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

