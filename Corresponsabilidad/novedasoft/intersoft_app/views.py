from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from intersoft_app.models import Centro
from django.contrib import messages
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required




# IMPORTS PARA LOGIN
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required




def mostrar_mensaje(request):
    return HttpResponse("Mostrando un mensaje, buenas tardes")



def mostrar_pagina_inicio(request):
    return render(request, 'inicio.html')



def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        usuario = authenticate(
            request,
            username=username,
            password=password
        )

        if usuario is not None:
            login(request, usuario)
            return redirect('menu')
        else:
            messages.error(request, "Usuario o contraseña incorrectos.")

    return render(request, 'intersoft_app/centro_formacion/login.html')



def cerrar_sesion(request):
    logout(request)
    return redirect('login')


@login_required
def insertar_centro(request):

    if request.method == 'POST':

        v_nit = request.POST.get('txt_codigo')
        v_regional = request.POST.get('txt_descripcion')
        v_nombre_centro = request.POST.get('txt_unidad')
        v_correo = request.POST.get('txt_correo')
        v_telefono = request.POST.get('txt_telefono')

        if Centro.objects.filter(nit=v_nit).exists():
            messages.error(request, f"El centro {v_nit} ya existe.")
            return render(request, 'intersoft_app/centro_formacion/insertar.html')

        if v_nit and v_regional and v_nombre_centro and v_correo and v_telefono:

            Centro.objects.create(
                nit=v_nit,
                reginoal=v_regional,
                nombre_centro=v_nombre_centro,
                correo_electronico=v_correo,
                telefono=v_telefono
            )

            messages.success(request, "Centro guardado correctamente.")

        else:
            messages.error(request, "Debe diligenciar todos los campos.")

    return render(request, 'intersoft_app/centro_formacion/insertar.html')



@login_required
def listar_centro(request):

    centro = Centro.objects.all()

    return render(
        request,
        'intersoft_app/centro_formacion/listar.html',
        {'centro': centro}
    )



@login_required
def actualizar_centro(request, nit):

    centro = get_object_or_404(Centro, nit=nit)

    if request.method == 'POST':

        centro.nit = request.POST.get('txt_nit')
        centro.reginoal = request.POST.get('txt_regional')
        centro.nombre_centro = request.POST.get('txt_nombre_centro')
        centro.correo_electronico = request.POST.get('txt_correo_electronico')
        centro.telefono = request.POST.get('txt_telefono')

        centro.save()

        messages.success(request, "Centro actualizado correctamente.")

        return redirect('listar_centro')

    return render(
        request,
        'intersoft_app/centro_formacion/actualizar.html',
        {'centro_formacion': centro}
    )



@login_required
def eliminar_centro(request, nit):

    centro = get_object_or_404(Centro, nit=nit)

    centro.delete()

    messages.success(request, "Centro eliminado correctamente.")

    return redirect('listar_centro')


def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def menu(request):
    return render(request, 'intersoft_app/centro_formacion/menu.html')
