from django.contrib.auth.decorators import user_passes_test


def is_staff_user(user):
    return user.is_active and user.is_staff


def is_super_user(user):
    return user.is_active and user.is_superuser


staff_required = user_passes_test(is_staff_user)
superuser_required = user_passes_test(is_super_user)
