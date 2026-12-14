---Endpoints---

Todos los recursos soportan GET, POST, PUT, PATCH y DELETE.
---router---
Recurso	Lista / Crear	Detalle / Editar / Eliminar
Clientes	/api/clientes/	/api/clientes/<id>/
Categorías	/api/categorias/	/api/categorias/<id>/
Vehículos	/api/vehiculos/	/api/vehiculos/<id>/
Órdenes	/api/ordenes/	/api/ordenes/<id>/

Las URLs deben terminar con /.

Filtro opcional en categorías: /api/categorias/?activa=true o ?activa=false.

Métodos HTTP
Método	Acción
GET	Listar todos o consultar uno por id
POST	Crear un registro
PUT	Reemplazar un registro (todos los campos)
PATCH	Modificar solo algunos campos
DELETE	Eliminar un registro
Códigos de respuesta
Código	Significado
200 OK	Consulta o actualización exitosa
201 Created	Registro creado
204 No Content	Registro eliminado
400 Bad Request	Datos inválidos (el JSON explica qué campo falla)
404 Not Found	El registro no existe
Validaciones de negocio
Cliente
rut: sin espacios y con guion verificador (ej: 12345678-9). Se normaliza antes de guardar (sin puntos y con K mayúscula).
correo: no puede repetirse.
telefono: no puede repetirse.
Vehículo
anio: entre 1960 y 2027.
patente: se guarda en mayúsculas, con al menos 6 caracteres alfanuméricos y sin duplicados.
Orden de trabajo
costo_total: debe ser mayor a 0.
No se puede crear ni actualizar una orden asociada a una categoría con activa = false.
No se puede registrar ni actualizar una orden en estado FINALIZADA si el diagnostico tiene menos de 15 caracteres.
Representación relacional

Al consultar (GET):

Vehículo: incluye el id del propietario (propietario) y su nombre (propietario_nombre).
Orden de trabajo: incluye los ids de vehiculo y categoria, además de vehiculo_patente y categoria_nombre.