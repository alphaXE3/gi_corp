from django.db import models

class UserImportBatch(models.Model):
    batch_id = models.CharField(max_length=100, unique=True)
    url = models.URLField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'users_batch'

    def __str__(self):
        return self.batch_id


class UserModel(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
    batch = models.ForeignKey(
        UserImportBatch,
        on_delete=models.CASCADE,
        related_name='users',
        default=1
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'users'

    def __str__(self):
        return self.name