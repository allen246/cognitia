from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('core', '0002_demo_data'),
    ]

    operations = [
        migrations.AddField(
            model_name='homesection',
            name='background_image',
            field=models.ImageField(blank=True, null=True, upload_to='home_sections/'),
        ),
        migrations.AddField(
            model_name='programpillar',
            name='image',
            field=models.ImageField(blank=True, null=True, upload_to='pillars/'),
        ),
        migrations.AddField(
            model_name='service',
            name='image',
            field=models.ImageField(blank=True, null=True, upload_to='services/'),
        ),
        migrations.CreateModel(
            name='ContactMessage',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('name', models.CharField(max_length=200)),
                ('email', models.EmailField(max_length=254)),
                ('message', models.TextField()),
            ],
            options={
                'ordering': ['-created_at'],
            },
        ),
    ]
