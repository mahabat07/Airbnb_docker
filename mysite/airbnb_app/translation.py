from .models import (City , UserProfile, Rules,
                     Property, Booking,Review)
from modeltranslation.translator import TranslationOptions,register

@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(UserProfile)
class UserProfileTranslationOptions(TranslationOptions):
    fields = ('first_name','last_name','username')

@register(Rules)
class RulesTranslationOptions(TranslationOptions):
    fields = ('rules_name',)

@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('title','description','address','rules','owner')

@register(Booking)
class RulesTranslationOptions(TranslationOptions):
    fields = ('property',)

@register(Review)
class RulesTranslationOptions(TranslationOptions):
    fields = ('comment',)