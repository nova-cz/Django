from django.contrib import admin
from .models import Project, Task

#registrar los modelos
admin.site.register(Project)
admin.site.register(Task)
