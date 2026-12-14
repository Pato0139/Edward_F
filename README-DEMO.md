# Demostración de despliegue automático de Constru-Trans

Esta copia usa Docker, SQLite y el plan Free de Render. Incluye una base local nueva, `db.sqlite3`, con las migraciones aplicadas y sin cuentas ni registros del proyecto original.
El archivo `db.sqlite3` está excluido de Git y de la imagen. Docker y Render crean su propia base vacía al arrancar. En Render Free, los datos de esa base se pueden perder al reiniciar o desplegar.

## GitHub

Crea un repositorio vacío en GitHub. Desde la carpeta **Constru-Trans-Demo-SQLite** en PowerShell. Abre esa carpeta directamente en VS Code antes de subirla. GitHub debe mostrar `Dockerfile`, `render.yaml` y `manage.py` juntos en la raíz:

```powershell
git remote add origin https://github.com/TU_USUARIO/TU_REPOSITORIO.git
git push -u origin main
```

La carpeta incluye un repositorio Git local con un commit inicial y sin remoto.

## Render

1. En Render selecciona **New → Blueprint** y conecta tu repositorio de GitHub.
2. Selecciona **main** y acepta el servicio gratuito definido en `render.yaml`.
3. Espera que esté **Live**. Abre la página principal y agrega `/demo-version/` a la URL.

Render genera la clave del servicio y proporciona su dominio y puerto. No hace falta crear una base externa ni introducir variables a mano.

## Probar el despliegue automático

Edita `VERSION_DEMO.txt`, cambia `version 1` a `version 2` y ejecuta:

```powershell
git add -- VERSION_DEMO.txt
git commit -m "Demostrar despliegue automático"
git push
```

En **Deploys**, espera que el commit nuevo quede **Live**. Recarga `/demo-version/` para ver el texto actualizado.

## Docker local

Desde esta carpeta y con Docker Desktop abierto:

```powershell
docker compose up --build
```

Abre http://127.0.0.1:8000 y http://127.0.0.1:8000/demo-version/.

## Workflow de GitHub

Solo se usa `.github/workflows/docker-demo.yml`. Verifica que Docker construya
la imagen y que respondan la portada y `/demo-version/`. El despliegue
automático lo activa Render al recibir cada commit en `main`.

## Usar el archivo SQLite del Escritorio

Con las dependencias de Python instaladas, ejecuta desde la raíz:

```powershell
python manage.py migrate --settings=config.settings.demo --noinput
python manage.py collectstatic --settings=config.settings.demo --noinput
python -m django runserver --settings=config.settings.demo
```

Esta ejecución usa el archivo `db.sqlite3` de la carpeta. El contenedor local
y el de Render usan su propio archivo.
