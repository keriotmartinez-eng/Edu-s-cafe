
# Edu's Café - Página Web y Sistema CRM

## Descripción del proyecto

Edu's Café es un emprendimiento de repostería artesanal ubicado en León, Nicaragua, que ofrece pasteles personalizados, cupcakes, brigadeiros y otros postres.

El proyecto consiste en desarrollar una página web para mostrar los productos del negocio y un sistema CRM que permita gestionar clientes potenciales, solicitudes de cotización, seguimiento comercial e interacciones con los clientes.

Nuestro objetivo es mejorar la comunicación con los clientes, facilitar la gestión de solicitudes y organizar el proceso de ventas del negocio.

## Integrantes del proyecto

### Ingeniería del Software

- Keriot Alexander Martínez Cabrera
- Leandro José Robelo Mora

### Diseño y Gestión Web II

- Laxini Berania Sediles Chavarría
- Eduardo Josué Chavarría Flores

## Docente

Ing. Freddy Alexander Mejía Quintana

## Tecnologías utilizadas

- HTML5, CSS3 y JavaScript.
- React y TypeScript.
- Vite.
- Python y Django.
- Django REST Framework.
- JWT para autenticación.
- SQLite para desarrollo local.
- PostgreSQL para producción.
- Docker.
- Swagger para documentación de la API.
- Postman para pruebas.
- Git y GitHub.
- Visual Studio Code.
- Figma.
- Trello y Miro.
- Render y Vercel.

## Funcionalidades del sistema CRM

- Inicio de sesión mediante JWT.
- Gestión de clientes potenciales.
- Registro y edición de clientes.
- Filtrado por estado y fuente.
- Asignación de clientes a vendedores.
- Seguimiento del proceso de ventas.
- Registro de interacciones.
- Historial de cambios de estado.
- Dashboard con métricas comerciales.
- Control de permisos según el rol del usuario.
- Documentación de endpoints mediante Swagger.

## Roles del sistema

### Administrador

- Visualizar todos los clientes.
- Registrar y editar clientes.
- Asignar clientes a vendedores.
- Cambiar estados y registrar interacciones.
- Consultar las métricas generales del negocio.

### Vendedor

- Visualizar sus clientes asignados y los clientes sin asignar.
- Registrar y editar clientes según sus permisos.
- Dar seguimiento a sus clientes asignados.
- Registrar interacciones.
- Consultar sus propias métricas comerciales.

## Flujo de estados

- Nuevo → Contactado o Perdido.
- Contactado → Cotizado o Perdido.
- Cotizado → Ganado o Perdido.
- Ganado y Perdido son estados finales.

El sistema valida las transiciones y registra automáticamente los cambios de estado en el historial del cliente.

## Estructura del proyecto

- `index.html`: página web principal.
- `css/`: estilos de la página web.
- `js/`: funcionalidades de JavaScript.
- `img/`: imágenes del proyecto.
- `frontend/`: aplicación CRM desarrollada con React.
- `backend/`: API desarrollada con Django REST Framework.
- `backend/crm/`: modelos, vistas, permisos y lógica del CRM.
- `backend/crm/management/commands/`: comandos de generación de datos.
- `docs/`: documentación del proyecto.
- `postman/`: colecciones de pruebas de la API.
- `.gitignore`: archivos excluidos del control de versiones.

## Sistema publicado

| Servicio | Enlace |
|---|---|
| Frontend | https://edus-cafe-crm.vercel.app |
| Backend | https://edu-s-cafe.onrender.com |
| API | https://edu-s-cafe.onrender.com/api/ |
| Swagger | https://edu-s-cafe.onrender.com/api/docs/ |
| Health Check | https://edu-s-cafe.onrender.com/api/health/ |

El frontend está publicado en Vercel y se comunica con la API real alojada en Render. Los datos se almacenan en PostgreSQL.

## Usuarios de demostración

| Usuario | Rol | Contraseña |
|---|---|---|
| admin_demo | Administrador | Solicitar al equipo |
| vendedor_demo1 | Vendedor | Solicitar al equipo |
| vendedor_demo2 | Vendedor | Solicitar al equipo |

Las contraseñas se proporcionan al docente por un medio privado.

El sistema cuenta con 20 clientes ficticios distribuidos en diferentes estados, fuentes y vendedores, incluyendo registros de interacciones.

## Instalación y ejecución local

### 1. Clonar el repositorio

```bash
git clone https://github.com/keriotmartinez-eng/Edu-s-cafe.git
cd Edu-s-cafe
```

### 2. Configurar el backend

```powershell
cd backend
python -m venv .venv
```

Activar el entorno virtual en PowerShell. Para el entorno utilizado durante el desarrollo:

```powershell
.\.venv\bin\Activate.ps1
```

En instalaciones convencionales de Python para Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

Crear un archivo `.env` dentro de `backend` con las siguientes variables:

```env
DJANGO_SECRET_KEY=clave_secreta_local
DEBUG=True
CORS_ALLOWED_ORIGINS=http://localhost:5173
```

Aplicar las migraciones:

```bash
python manage.py migrate
```

Iniciar el servidor:

```bash
python manage.py runserver
```

El backend estará disponible en:

http://localhost:8000

### 3. Configurar el frontend

Abrir una segunda terminal desde la raíz del proyecto:

```bash
cd frontend
npm install
```

Crear un archivo `.env.local` dentro de `frontend`:

```env
VITE_API_URL=http://localhost:8000/api
VITE_USE_MOCK=false
```

Iniciar el frontend:

```bash
npm run dev
```

El frontend estará disponible en:

http://localhost:5173

### 4. Generar datos de demostración

Configurar las siguientes variables en el archivo `.env` del backend, utilizando contraseñas propias para el entorno local:

```env
DEMO_ADMIN_PASSWORD=contraseña_local_administrador
DEMO_VENDOR_PASSWORD=contraseña_local_vendedor
```

Ejecutar desde la carpeta `backend`:

```bash
python manage.py seed_demo
```

Este comando genera un administrador, dos vendedores y 20 clientes ficticios sin duplicar los registros de demostración existentes.

## Seguridad

- Autenticación mediante JWT.
- Control de acceso según el rol del usuario.
- Contraseñas almacenadas mediante los mecanismos de seguridad de Django.
- Variables de entorno para las credenciales.
- DEBUG desactivado en producción.
- CORS restringido al dominio del frontend publicado.
- Comunicación mediante HTTPS.
- Archivos de configuración privados excluidos del repositorio.

## Organización del trabajo

Se utiliza Trello para organizar las historias de usuario y dar seguimiento a las tareas pendientes, en progreso y terminadas.

GitHub se utiliza para el control de versiones y la integración de los cambios desarrollados por los integrantes del equipo.

### Convenciones de Git

- La rama `main` contiene las versiones funcionales del proyecto.
- Las funcionalidades se desarrollan en ramas independientes.
- Los commits se escriben en español.
- Los cambios se integran a la rama principal después de su revisión.

## Enlaces del proyecto

### GitHub

https://github.com/keriotmartinez-eng/Edu-s-cafe

### Trello

https://trello.com/b/3rCsnbBI/edus-cafe

### Miro

https://miro.com/app/board/uXjVEMt3x74=/?share_link_id=478783106036
