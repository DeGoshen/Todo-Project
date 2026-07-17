from django.contrib import admin
from .models import Task       #The period (.) is to import from the current tasks

# Register your models here.
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'title',  'due_time')
    search_fields = ('id', 'title')
    list_filter = ('due_time',)
    # ordering = ('-created_at',)
admin.site.register(Task, TaskAdmin)
