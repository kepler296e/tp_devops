# TP DevOps

## Tema
Adivinar si una imagen aleatoria fue generada por IA o no.

<img src="https://images.newscientist.com/wp-content/uploads/2024/08/28144522/SEI_217242335.jpg" width="300"/>
<img src="https://www.arthistoryproject.com/site/assets/files/6048/claude_monet-obelisk-art-history.jpg" width="300"/>

## Endpoints
- **GET /api/next** - Devuelve una imagen aleatoria para adivinar.
- **POST /api/guess** - Recibe una respuesta del usuario y devuelve si es correcta o no.
- **GET /docs** - Documentación interactiva de FastAPI.
- **GET /api/error** - Genera un error intencional para pruebas de observabilidad.
- **GET /ping** - Healthcheck simple de la API.

## Enlaces

### Públicos:
- **API en Render** - https://tp-devops-tagname.onrender.com
- **Documentación de API en Render** - https://tp-devops-tagname.onrender.com/docs

### Privados:
- **Repositorio en GitHub** - https://github.com/kepler296e/tp_devops
- **Imagen en Docker Hub** - https://hub.docker.com/repository/docker/kepler296e/tp_devops
- **Dashboard en New Relic** - https://one.newrelic.com/nr1-core/apm/overview/ODA4NjY4NHxBUE18QVBQTElDQVRJT058MTAyMzExNDc0Mg?account=8086684
- **Dashboard en Render** - https://dashboard.render.com/web/srv-d87o0jj7uimc73anhkf0

## Cumplimiento de las cosignas

### Docker
- [x] **Dockerfile requerido (1 pt):** Archivo `Dockerfile` en el directorio principal.
- [x] **Multi stage image (1 pt):** Se usan las etapas `builder` (para instalar dependencias) y runner (imagen final).  Se usa por dos razones: **Peso y Seguridad**. En el primer `FROM` (Builder) descargo e instalo todas las dependencias. En el segundo `FROM` (Runner) copio **solo los archivos limpios ya instalados**, dejando atrás toda la basura de instalación y caché. Así la imagen final pesa mucho menos y es más segura.
- [x] **Buenas prácticas (0.5 pts):** Se ejecuta con un usuario no root (`appuser`) y se ordenan las capas para aprovechar la caché de Docker.
- [x] **Docker Compose (0.5 pts):** Archivo `docker-compose.yml` configurado con inyección de variables de entorno para monitoreo.

### CI/CD
- [x] **CI, Flujo de mergeo y Checks (1.5 pts):** Workflow `ci.yml` configurado para correr con cada Pull Request a `main`. Ejecuta validaciones y tests automáticos con `pytest`.
- [x] **CD Publicación (2 pts):** Workflow `cd.yml` que corre en cada push a `main`. Hace build de la imagen y la publica en Docker Hub asociada a su commit correspondiente.
- [x] **CD Despliegue (1 pt):** Durante el CD se dispara un webhook para alertar a Render y automatizar el despliegue de la API.

### Monitoreo
- [x] **APM / Trazas (1 pt):** Se integró el agente de New Relic a nivel de infraestructura para evitar ensuciar el código ('newrelic-admin').
- [x] **Dashboard (1.5 pts):** Panel visual creado en la plataforma para observar métricas de la API.

### Comentarios
- Cambié la API Key de New Relic, porque al hacer el repo de GitHub público, había quedado expuesta en un commit viejo.