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

## Cultura DevOps

### Las Tres Vías (The Three Ways) aplicadas al TP
- **Primera Vía (Flujo):** Orientada a mover código de desarrollo a producción de forma rápida y segura. Implementado mediante el pipeline de CI/CD, asegurando de que la aplicación pase por filtros de compilación y pruebas; evitando así pasar defectos a la etapa de producción.
- **Segunda Vía (Feedback):** Orientada a enterarse rápido de los problemas, lo que se conoce como "Shift Left". Implementado con la alerta rápida de fallos en Pull Requests (Github Actions con `pytest`) y el sistema de monitoreo en la nube (New Relic) en caso de que algún error llegue a producción.
- **Tercera Vía (Aprendizaje Continuo):** Orientada a una cultura "blameless" (sin culpas) y a la experimentación. Los errores en desarrollo o producción son tomados como oportunidades de mejora del sistema de CI/CD agregando nuevos tests para que no vuelvan a ocurrir.

### Andon Cord y manejo de fallas
El concepto de **Andon Cord** significa darle acceso a todo el equipo para detener la cadena de desarrollo si hay una falla de calidad. 
- **En Integración Continua (CI):** Si una Pull Request rompe el código, las Github Actions automáticamente bloquean el Merge a la rama principal simulando el haber tirado del Andon Cord. Nadie puede seguir integrando cambios hasta no enviar nuevas correcciones (commits) a dicha PR.
- **En Despliegue Continuo (CD - Falla en etapa de Producción):** Si la API se llega a desplegar en Render con errores no controlados, se produce un escenario tipo "Stop the line". Se le dará máxima prioridad a arreglar la falla, y esto se puede solucionar de forma rápida con un **Rollback**, realizando un `git revert` del último commit y pusheándolo; nuestro pipeline interpretará eso como nuevo código a compilar y nos desplegará rápidamente la versión anterior limpia de nuestra API, pisando el código roto en producción.