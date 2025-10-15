from django.db import models

# Create your models here.
#En este apartado se crean las nuevas tablas que queiras, asi como atributos de estas
class Project(models.Model):
    name = models.CharField(max_length=200)
    
    def __str__(self):
        return self.name

#Creamos una nueva tabla y le agregamos atributos pero ademas
#añadimos la relaicon con la clave foranea, haciendo relacion con la tabla Project
class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.title + ' - ' + self.project.name   
    
