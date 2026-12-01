from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.core.cache import cache
from accounts.models import Profile
from .models import Trip


@receiver(post_save, sender=Trip)
@receiver(post_delete, sender=Trip)
def update_countries_visited(sender, instance, **kwargs):
    count = Trip.objects.filter(user=instance.user).values('country').distinct().count()
    Profile.objects.filter(user=instance.user).update(countries_visited=count)



@receiver([post_save, post_delete], sender=Trip)
def clear_trips_cache(**kwargs):
    cache.delete_pattern("trips:list:*")
