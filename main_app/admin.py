from django.contrib import admin
from .models import Home, Portfolio, Skill, Pricing

# Register your models here.
admin.site.register(Home)
# class HomeAdmin(admin.ModelAdmin):
#     list_display = ('name1', 'description1', 'name2', 'description2')

# admin.site.register(Home, HomeAdmin)

admin.site.register(Portfolio)
admin.site.register(Skill)

admin.site.register(Pricing)




# _______________________________for contact
from .models import Contact
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'message')
    search_fields = ('name', 'email')
