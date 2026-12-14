from django.shortcuts import render
from ApptallerRuta.serializers import usuarioSerializer,CategoriaServicioSerializer,VehiculoSerializer,OrdenTrabajoSerializer
from django.db.models import ProtectedError
from rest_framework import viewsets, status
from rest_framework.response import Response
from ApptallerRuta.models import usuario,categoriaServicio,vehiculo,ordenTrabajo
from django.http import JsonResponse,Http404

# Create your views here.
class EliminacionSegura:
    """Si el registro está relacionado con otros (on_delete=PROTECT),
    responde 400 con un mensaje JSON en vez de un error 500."""

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()  
        try:
            instance.delete()
        except ProtectedError:
            return Response(
                {"detail": "No se puede eliminar: tiene registros relacionados."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return Response(status=status.HTTP_204_NO_CONTENT)


class UsuarioViewSet(EliminacionSegura, viewsets.ModelViewSet):
    queryset = usuario.objects.all()
    serializer_class = usuarioSerializer



class CategoriaServicioViewSet(EliminacionSegura, viewsets.ModelViewSet):
    serializer_class = CategoriaServicioSerializer

    def get_queryset(self):
        queryset = categoriaServicio.objects.all()
        activa = self.request.query_params.get('activa')
        if activa is not None:
            queryset = queryset.filter(activa=activa.lower() in ('true', '1', 'si', 'sí'))
        return queryset


class VehiculoViewSet(EliminacionSegura, viewsets.ModelViewSet):
    queryset = vehiculo.objects.select_related('propietario')
    serializer_class = VehiculoSerializer


class OrdenTrabajoViewSet(EliminacionSegura, viewsets.ModelViewSet):
    queryset = ordenTrabajo.objects.select_related('vehiculo', 'categoria')
    serializer_class = OrdenTrabajoSerializer