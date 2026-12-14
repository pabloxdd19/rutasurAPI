from rest_framework import serializers
from ApptallerRuta.models import *
import re
class usuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = usuario
        fields = '__all__'

    def validate_rut(self, value):
        if any(c.isspace() for c in value):
            raise serializers.ValidationError("El RUT no puede contener espacios.")

        rut = value.replace('.', '').upper()

        if not re.fullmatch(r'\d{7,8}-[0-9K]', rut):
            raise serializers.ValidationError(
                "Formato de RUT inválido. Debe incluir guion y dígito verificador (ej: 12345678-9)."
            )
        return rut
    def validate_correo(self, value):
        correo = value.strip().lower()
        existe = usuario.objects.filter(correo__iexact=correo)
        if self.instance:
            existe = existe.exclude(pk=self.instance.pk)
        if existe.exists():
            raise serializers.ValidationError("Ya existe un cliente con ese correo.")
        return correo

    def validate_telefono(self, value):
        existe = usuario.objects.filter(telefono=value)
        if self.instance:
            existe = existe.exclude(pk=self.instance.pk)  # permite editar sin chocar consigo mismo
        if existe.exists():
            raise serializers.ValidationError("Este número ya existe.")
        return value
class CategoriaServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = categoriaServicio
        fields = '__all__'

class VehiculoSerializer(serializers.ModelSerializer):
    propietario_nombre = serializers.CharField(source='propietario.nombre', read_only=True)

    class Meta:
        model = vehiculo
        fields = '__all__'  

    def validate_anio(self, value):
        if value < 1960 or value > 2027:
            raise serializers.ValidationError("El año debe estar entre 1960 y 2027.")
        return value

    def validate_patente(self, value):
        patente = value.strip().upper()

        if len(patente) < 6 or not patente.isalnum():
            raise serializers.ValidationError(
                "La patente debe tener al menos 6 caracteres alfanuméricos (sin espacios ni símbolos)."
            )

        existe = vehiculo.objects.filter(patente__iexact=patente)
        if self.instance:
            existe = existe.exclude(pk=self.instance.pk)
        if existe.exists():
            raise serializers.ValidationError("Ya existe un vehículo con esa patente.")

        return patente


class OrdenTrabajoSerializer(serializers.ModelSerializer):
    # Información descriptiva de lectura
    vehiculo_patente = serializers.CharField(source='vehiculo.patente', read_only=True)
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)

    class Meta:
        model = ordenTrabajo
        fields = '__all__'  

    
    def validate_costo_total(self, value):
        if value <= 0:
            raise serializers.ValidationError("El costo total debe ser mayor a 0.")
        return value

    
    def validate_categoria(self, value):
        if not value.activa:
            raise serializers.ValidationError(
                "No se puede asociar la orden a una categoría de servicio inactiva."
            )
        return value

    
    def validate(self, attrs):
        
        estado = attrs.get('estado', getattr(self.instance, 'estado', None))
        diagnostico = attrs.get('diagnostico', getattr(self.instance, 'diagnostico', '')) or ''

        if estado == 'FINALIZADA' and len(diagnostico.strip()) < 15:
            raise serializers.ValidationError({
                'diagnostico': "Para finalizar la orden el diagnóstico debe tener al menos 15 caracteres."
            })
        return attrs