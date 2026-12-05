from django.db import models



# Create your models here.
# class CategoryChoices(models.TextChoices):

#     BIRTHDAY_CAKES = 'Birthday cakes' , 'brthday cakes '

#     WEDDING_CAKES ='Wedding cakes', 'Wedding cakes'

# class ShapeChoices(models.TextChoices):

#     RECTANGLE = 'rectangle' , 'rectangle'

#     ROUND = 'round' , 'round'

# class WeightChoices(models.TextChoices):

#     HALF_KG ='1/2 KG' , '1/2 KG'
#     ONE_KG = '1KG' , '1KG'
#     TWO_KG = '2KG' , '2KG'

class Category (models.Model):

    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

    class Meta :

        verbose_name = 'categories'

        verbose_name_plural = 'categories'

class Shape (models.Model):

    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

    class Meta :

        verbose_name = 'shapes'

        verbose_name_plural = 'shapes'

class Weight (models.Model):

    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

    class Meta :

        verbose_name = 'weights'

        verbose_name_plural = 'weights'

class Cake(models.Model):

    name = models.CharField(max_length=50)

    description = models.TextField()

    photo = models.ImageField(upload_to='cake_images')

    category = models.ForeignKey('category',on_delete=models.PROTECT)

    shape = models.ForeignKey('shape',on_delete=models.PROTECT)

    weight = models.ForeignKey('weight',on_delete=models.PROTECT)

    price = models.FloatField() 

    def __str__(self):

        return self.name

    class Meta :

        verbose_name = 'cakes'

        verbose_name_plural = 'cakes'


