# devops-pipeline-compose

Pipeline CI/CD con GitHub Actions y Docker Compose. Con cada `push` a `main`, el pipeline valida la configuración, construye la imagen, levanta una API en Python, ejecuta las pruebas y guarda un reporte.

Práctica de laboratorio de la asignatura Desarrollo y Operaciones de Software (DevOps).

**Autor:** Daniel Quiguiri

## Arquitectura

GitHub → GitHub Actions → Docker Compose → Backend + Cliente de pruebas → Reporte

| Servicio | Función |
| --- | --- |
| `backend` | API HTTP en Python, puerto interno 5000 |
| `pruebas` | Contenedor que consulta la API y comprueba sus respuestas |

## Rutas de la API

| Ruta | Código | Respuesta |
| --- | --- | --- |
| `/` | 200 | `{"aplicacion": "DevOps Demo", "estado": "funcionando"}` |
| `/health` | 200 | `{"status": "ok"}` |
| Cualquier otra | 404 | `{"error": "Recurso no encontrado"}` |

## Estructura

```text
.
├── .github/workflows/ci-cd.yml   Pipeline de GitHub Actions
├── backend/
│   ├── app.py                    Código de la API
│   └── Dockerfile                Imagen del backend
├── tests/test_api.py             Pruebas automatizadas
├── reports/                      Resultados de las pruebas
└── compose.yaml                  Servicios y red de Docker
```

## Ejecución manual

Requiere Docker y Docker Compose.

```bash
docker compose config -q
docker compose up -d --build backend
docker compose run --rm pruebas
cat reports/resultados.txt
docker compose down
```

## Pipeline

El workflow `Pipeline CI-CD Docker Compose` se activa con cada `push` a `main` o manualmente desde la pestaña **Actions**. Si una prueba falla, el job termina en rojo. El reporte se descarga desde la sección **Artifacts** con el nombre `reporte-pruebas`.

El despliegue se realiza en un ambiente temporal de GitHub Actions; no se publica en producción.
