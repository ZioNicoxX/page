# Manual de Usuario - Sistema de Control de Mantenimiento

Este documento explica el funcionamiento detallado del sistema de gestión de mantenimiento de flota.

## 1. Introducción
El sistema permite llevar un control de los mantenimientos preventivos de una flota de camiones. Funciona en base a **Planes de Mantenimiento** personalizados por tiempo (días) para cada vehículo.

## 2. Acceso al Sistema
### Dashboard (Panel Principal)
*   **URL**: `http://127.0.0.1:8000/`
*   **Función**: Muestra el estado actual de la flota.
*   **Alertas**: Si un camión tiene un mantenimiento vencido, aparecerá en rojo en la lista de "Alertas de Mantenimiento".
*   **Acciones Rápidas**: En la barra lateral derecha hay botones para ir directamente a registrar camiones, planes o mantenimientos.

### Administración (Panel de Control)
*   **URL**: `http://127.0.0.1:8000/admin/`
*   **Acceso**: Requiere usuario y contraseña (ej: `admin` / `admin`).
*   **Función**: Aquí es donde se crean, editan y borran todos los datos del sistema.

---

## 3. Flujo de Trabajo Paso a Paso

### Paso 1: Registrar un Nuevo Camión
1.  Ingresa al **Admin** o usa el botón "Registrar Nuevo Camión" en el Dashboard.
2.  Ve a la sección **Core > Camiones**.
3.  Haz clic en **"Agregar camión"**.
4.  Completa los datos:
    *   **Patente**: Identificador único del vehículo.
    *   **Modelo**: Descripción del camión.
5.  Guarda los cambios.

### Paso 2: Crear un Plan de Mantenimiento
Cada camión necesita sus propias reglas.
1.  Ve a **Core > Planes de Mantenimiento**.
2.  Haz clic en **"Agregar plan de mantenimiento"**.
3.  Completa los datos:
    *   **Camión**: Selecciona el camión al que aplica este plan.
    *   **Nombre del Plan**: Ej: "Cambio de Aceite", "Rotación de Neumáticos".
    *   **Intervalo (Días)**: Cada cuántos días se debe hacer (ej: `30` para mensual, `3` para cada 3 días).
4.  Guarda.

### Paso 3: Monitoreo (Dashboard)
El sistema calcula automáticamente si toca mantenimiento.
*   **Fórmula**: `Días transcurridos desde el último registro` vs `Intervalo del plan`.
*   **Alerta**: Si nunca se ha hecho, o si han pasado más días de los permitidos, aparecerá una alerta en el Dashboard indicando "Vencido por X días" o "Nunca realizado".

### Paso 4: Registrar un Mantenimiento Realizado
Cuando el mecánico realiza el trabajo, debe registrarse para reiniciar el contador.
1.  Desde el Dashboard, puedes hacer clic en el botón **"Registrar"** al lado de la alerta.
2.  O ir al Admin > **Registros de Mantenimiento** > Agregar.
3.  Completa los datos:
    *   **Plan**: Selecciona qué trabajo se hizo (ej: "Cambio de Aceite (Patente X)").
    *   **Fecha Realizada**: Cuándo se hizo el trabajo (por defecto es hoy).
    *   **Notas**: Cualquier observación adicional.
4.  Al guardar, la alerta desaparecerá del Dashboard hasta que se cumpla el nuevo ciclo de días.

---

## 4. Gestión de Usuarios
Para agregar más personas al sistema:
1.  Ve al Admin > **Autenticación y autorización > Usuarios**.
2.  Agrega un usuario.
3.  **Importante**: Para que pueda entrar al panel de administración, debes marcar la casilla **"Estado de staff"**.
4.  **Permisos**: Puedes asignar permisos específicos (ej: solo "Puede agregar registro de mantenimiento") si no quieres que tengan control total.
