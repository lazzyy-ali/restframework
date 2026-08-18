from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser, PermissionsMixin
from django.utils.translation import gettext_lazy as _ # از اینجا میاد نشون دادن ارور
from django.db.models.signals import post_save
from django.dispatch import receiver
# Create your models here.

class UserManager(BaseUserManager):
    """
    Custom user model manager where email is the unique identifiers
    for authentication instead of usernames.
    """
    def create_user(self,email,password,**extra_fields):
      """
      Create and save a user with the given email and password.
      """
      if not email:
          raise ValueError(_("the email must be set!")) # valueerror برای این است که ارور مورد نظر راه نشون دهیم
      email = self.normalize_email(email) # نورمالایز ایمیل متدی است که با استفاده از اون ایمیل ورودی رو نگاه میکنه جنگو و میبینه درسته یا نه
      user = self.model(email=email, **extra_fields)# هر ورودی رو برابر مقدار خودش قرار میدهد. مثلا ایمیل را مساوی ایمیل ورودی میکند یا یوزرنیم را به همین شکل
      user.set_password(password)
      user.save()
      return user

    def create_superuser(self,email,password,**extra_fields):
        """
        Create and save a SuperUser with the given email and password.
        """
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser',True)
        extra_fields.setdefault('is_active',True)# این متد زمانی است که این کوئری خالی باشد و مقدار پیش فرضی که به ان میگوییم را قرار دهد مثلا اینجا TRUE قرار میدهد
        if extra_fields.get('is_staff') is not True:
            raise ValueError(_("Superuser must have is_staff=True."))
        if extra_fields.get("is_superuser") is not True:
            raise ValueError(_("Superuser must have is_superuser=True."))
        return self.create_user(email, password, **extra_fields)


class User (AbstractBaseUser, PermissionsMixin):
    '''
    custom user model for our app
    '''
    email = models.EmailField(max_length=255, unique= True)
    is_superuser = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    # is_verified = models.BooleanField(default=False)
    first_name = models.CharField(max_length=255)

    USERNAME_FIELD = "email" # جای یوزرنیم فیلد ایمیل رو میگیره
    REQUIRED_FIELDS = [] # میشه گفت که یکسری فیلد هایی که درون [] قرار میدهی به صورت اجباری کاربر بید پر کند

    created_date= models.DateTimeField(auto_now_add=True)
    updated_date= models.DateTimeField(auto_now=True)

    objects = UserManager() # اشاره به کلاس مورد نظر 
    
    def __str__(self):
        return self.email

class Profile(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    First_name = models.CharField(max_length=255)
    LAst_name = models.CharField(max_length=255)
    image = models.ImageField(blank=True, null=True)
    description = models.TextField()
    created_date= models.DateTimeField(auto_now_add=True)
    updated_date= models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.email
'''
receiver: در واقع کار دریافت رو انجام میده و میگه که خب ما یه پیامی رو میخوایم دریافت کنیم
post_save: بعد از سیو شدن یکسری کار ها باید بکنه که این درون تابع انجام میشه
sender: میپرسه که کی داره اینو میفرسته
instance: اون پستی که میخواید لینکش کنید. مثلا اگیر ایمیل و میخواید وصل کنید یا یوزر رو به اون اشاره میکند.
created: میپرسه که تازه ساخته شده یا اپدیت شده، مقدار ان بولین است
'''
@receiver(post_save,sender=User)
def profile_update(sender,instance,created,**kwargs):
  if created:
    Profile.objects.create(user=instance)