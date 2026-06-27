from django.db import models

# Create your models here.

class Centro(models.Model):
    nit=models.CharField(max_length=16,unique=True)
    reginoal= models.CharField(max_length=100,unique=True)
    nombre_centro= models.CharField(max_length=150)
    correo_electronico=models.EmailField(max_length=100)
    telefono=models.CharField(max_length=15)
    def __str__(self):
        return f'El nombre del centro de formacion es {self.nombre_centro}'


class Sede(models.Model):
    ciudad = models.CharField(max_length=150)
    direccion = models.TextField(max_length=150)
    telefono = models.CharField(max_length=20,unique=True)
    nombre = models.CharField(max_length=150)
    centro_formacion = models.ForeignKey(Centro, on_delete=models.CASCADE, related_name='sedes')

    def __str__(self):
        return f'Sede: {self.nombre}'
   

class Ambiente(models.Model):
    num_ambiente = models.CharField(max_length=4, unique=True)
    localizacion = models.CharField(max_length=50)
    tipo_ambiente = models.CharField(max_length=30)
    nom_ambiente = models.CharField(max_length=30)
    capacidad = models.PositiveSmallIntegerField()
    sede = models.ForeignKey(Sede,on_delete=models.CASCADE, related_name='ambientes')

    def __str__(self):
        return f"{self.num_ambiente} - {self.localizacion}"
   

class Material(models.Model):
    placa = models.CharField(max_length=30, unique=True)
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(default='')
    estado = models.BooleanField(default=True)
    codigo = models. CharField(max_length=30, unique=True)
    ambiente = models.ForeignKey(Ambiente,on_delete=models.CASCADE, related_name='materiales_formacion')

    def __str__(self):
        return f'el numero de la placa es : {self.placa}'
    
    







   




