from django.db import models


# Create your models here
class Home(models.Model):
    name1           = models.CharField(max_length=100, blank=True, null=True)
    description1    = models.TextField(max_length=300, blank=True, null=True)
    image1          = models.ImageField(upload_to='home/photo', blank=True, null=True)
    image2          = models.ImageField(upload_to='home/photo', blank=True, null=True)
    name2           = models.CharField(max_length=100, blank=True, null=True)
    namea           = models.CharField(max_length=100, blank=True, null=True)
    nameb           = models.CharField(max_length=100, blank=True, null=True)
    namec           = models.CharField(max_length=100, blank=True, null=True)
    description2    = models.TextField(max_length=300, blank=True, null=True)
    descriptiona    = models.TextField(max_length=300, blank=True, null=True)
    descriptionb    = models.TextField(max_length=300, blank=True, null=True)
    descriptionc    = models.TextField(max_length=300, blank=True, null=True)
    

    class Meta:
        verbose_name = ("Home")
        verbose_name_plural = ("Home")

    def __str__(self):
        return self.name1

class Portfolio(models.Model):
    title1 = models.CharField(max_length=100)
    description1 = models.TextField(max_length=300, blank=True, null=True)
    img1 = models.ImageField(upload_to='portfplio/photo', blank=True, null=True)
    title2 = models.CharField(max_length=100, blank=True, null=True)
    description2 = models.TextField(max_length=300, blank=True, null=True)
    img2 = models.ImageField(upload_to='portfplio/photo', blank=True, null=True)
    title3 = models.CharField(max_length=100, blank=True, null=True)
    description3 = models.TextField(max_length=300, blank=True, null=True)
    img3 = models.ImageField(upload_to='portfplio/photo', blank=True, null=True)
    title4 = models.CharField(max_length=100, blank=True, null=True)
    description4 = models.TextField(max_length=300, blank=True, null=True)
    img4 = models.ImageField(upload_to='portfplio/photo', blank=True, null=True)
    title5 = models.CharField(max_length=100, blank=True, null=True)
    description5 = models.TextField(max_length=300, blank=True, null=True)
    img5 = models.ImageField(upload_to='portfplio/photo', blank=True, null=True)
    title6 = models.CharField(max_length=100, blank=True, null=True)
    description6 = models.TextField(max_length=300, blank=True, null=True)
    img6 = models.ImageField(upload_to='portfplio/photo', blank=True, null=True)

    class Meta:
        verbose_name = ("Portfolio")
        verbose_name_plural = ("Portfolio")

    def __str__(self):
        return self.title1
    






class Skill(models.Model):
    name1 = models.CharField(max_length=100, blank=True, null=True)
    name2 = models.CharField(max_length=100, blank=True, null=True)
    name3 = models.CharField(max_length=100, blank=True, null=True)
    name4 = models.CharField(max_length=100, blank=True, null=True)


    class Meta:
        db_table = ''
        managed = True
        verbose_name = 'skill'
        verbose_name_plural = 'skills'

    def __str__(self):
        return self.name1

class Pricing(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)
    nam1b = models.CharField(max_length=100, blank=True, null=True)
    des1c = models.TextField(max_length=300, blank=True, null=True)
    des1s = models.TextField(max_length=300, blank=True, null=True)
    des1e = models.TextField(max_length=300, blank=True, null=True)

    nam2 = models.CharField(max_length=100, blank=True, null=True)
    nam2title = models.CharField(max_length=100, blank=True, null=True)
    des2a = models.TextField(max_length=300, blank=True, null=True)
    des2b = models.TextField(max_length=300, blank=True, null=True)
    des2c = models.TextField(max_length=300, blank=True, null=True)

    nam3a = models.CharField(max_length=100, blank=True, null=True)
    nam3b = models.CharField(max_length=100, blank=True, null=True)
    des3 = models.TextField(max_length=300, blank=True, null=True)
    video = models.FileField(upload_to='pricing/video', blank=True, null=True)

    class Meta:
        db_table = ''
        managed = True
        verbose_name = 'Pricing'
        verbose_name_plural = 'Pricing'

    def __str__(self):
        return self.name
    


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()

    class Meta:
        verbose_name = 'Contact Information'

    def __str__(self):
        return f"{self.name} - {self.email}"