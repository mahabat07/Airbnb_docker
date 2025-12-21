from django.db import models
from django.contrib.auth.models import  AbstractUser
from django.core.validators import  MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField


class City(models.Model):
    city_name = models.CharField(max_length= 40, unique= True)

    def __str__(self):
        return self.city_name


class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators= [MinValueValidator(18),
                                                        MaxValueValidator(60)],
                                           null=True ,blank =True)
    avatar = models.ImageField(upload_to= 'user_images',null= True , blank= True)
    city_name = models.ForeignKey(City, on_delete= models.CASCADE , null= True , blank= True)
    ROLE_CHOICES = (
        ('guest','guest'),
        ('host','host'))
    user_role = models.CharField(choices=ROLE_CHOICES,max_length= 16,default='guest')
    phone_number = PhoneNumberField(null= True , blank= True)
    date_register = models.DateField(auto_now_add= True)

    def __str__(self):
        return f'{self.first_name},{self.last_name}'


class Rules(models.Model):
    rules_image = models.ImageField(upload_to='rules_images')
    rules_name = models.CharField(max_length= 50, unique= True)

    def __str__(self):
        return f'{self.rules_image},{self.rules_name}'


class Property(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    address = models.CharField(max_length=100)
    postal_code = models.PositiveIntegerField(unique= True, verbose_name= 'Почта номери')
    city = models.ForeignKey(City, on_delete= models.CASCADE,related_name= 'property')
    PROPERTY_CHOICES = (
        ('apartment','apartment'),
        ('house','house'),
        ('studio','studio'))
    property_role = models.CharField(choices=PROPERTY_CHOICES,max_length=30)
    rules = models.ManyToManyField(Rules)
    max_guests = models.PositiveIntegerField()
    bedrooms = models.PositiveIntegerField()
    bathrooms = models.PositiveIntegerField()
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    property_video = models.FileField(upload_to= 'property_videos',
                                      null= True , blank= True)


    def __str__(self):
        return self.title


    def get_avg_rating(self):
        rating = self.reviews.all()
        if rating.exists():
            return round(sum([i.rating for i in rating]) /rating.count(),1)

        return 0

    def get_count_people(self):
        return self.reviews.count()



class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE,related_name= 'property_image')
    image = models.ImageField()

    def __str__(self):
        return f'{self.property},{self.image}'

class Booking(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name= 'booking_property')
    guest = models.ForeignKey(UserProfile, on_delete= models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    STATUS_CHOICES = (
        ('pending','pending'),
        ('approved','approved'),
        ('rejected','rejected'),
        ('cancelled','cancelled'))
    status = models.CharField(choices= STATUS_CHOICES, max_length=25)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.property},{self.guest}'

class Review(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE,related_name= 'reviews')
    guest = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1),
                                                          MaxValueValidator(5)])
    comment = models.TextField(null= True , blank= True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.property},{self.guest},{self.rating}'









