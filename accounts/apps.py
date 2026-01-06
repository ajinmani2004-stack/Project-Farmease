from django.apps import AppConfig
from django.db.models.signals import post_migrate

class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'

    def ready(self):
        # Import Group only inside a function
        def create_user_groups(sender, **kwargs):
            from django.contrib.auth.models import Group
            for group_name in ['admin', 'consultant', 'user']:
                Group.objects.get_or_create(name=group_name)

        post_migrate.connect(create_user_groups, sender=self)
