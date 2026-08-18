from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Profile
# Register your models here.

class CustomUserAdmin(UserAdmin):
  model = User
  list_display = ('email', 'is_superuser', 'is_active')
  list_filter = ('email', 'is_superuser', 'is_active')
  search_fields = ('email',)
  ordering = ('email',) # باید از , استفاده کنیم چوا اگر استفاده نکنیم جنگو فکر میکنه تاپله در حالی که ما به دنبال استرینگ هستیم
  # برای نشان دادن فیلد ها درون پنل ادمینمون استفاده میشه
  fieldsets = [('authentication',{"fields": ('email', 'password'),}),
               ('permission',{"fields": ('is_staff', 'is_active', 'is_superuser'),}),
               ('group permission',{"fields": ("groups", "user permission", ),}),
               ('importent date',{"fields": ("last_login", ),}),]
  # برای نشان اضافه کردن یکسری فیلد ها است. مثلا اگر بخوایم یوزر اضافه کنیم باید بگیم که چه فیلد هایی را باید از کاربر دریافت کنه
  add_fieldsets = [
        (
            None,
            {
                "classes": ["wide"],
                "fields": ["email", "password1", "password2", 'is_staff', 'is_active', 'is_superuser'],
            },
        ),
    ]


admin.site.register(Profile)
admin.site.register(User,CustomUserAdmin) # ارگومان دوم در واقع اشاره دارد که مدل یوزر باید در ارگومان دوم فیلرت شود