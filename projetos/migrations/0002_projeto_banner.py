

import django.core.validators
import projetos.validators
from django.db import migrations, models
from django.conf import settings
from django.core.validators import FileExtensionValidator



class Migration(migrations.Migration):

    dependencies = [
        ('projetos', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='projeto',
            name='banner',
            field=models.ImageField(blank=True, null=True, upload_to='banners/', 
                                    validators=[django.core.validators.FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png']),
                                                projetos.validators.valida_tamanho_arquivo], verbose_name='banner'),
        ),
    ]
