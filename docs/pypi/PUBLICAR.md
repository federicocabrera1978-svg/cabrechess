# Publicar CabreChess en PyPI

Objetivo: que cualquiera pueda hacer `pip install cabrechess`. El repo ya arma
el paquete (sdist + wheel con las piezas, el logo y los puzzles adentro) y trae
el workflow `.github/workflows/pypi.yml`, que **solo corre a mano** y publica con
**Trusted Publishing** (OIDC): no hace falta crear ni guardar tokens de PyPI.

Hasta que no se configure el *trusted publisher* en pypi.org, el workflow no
puede publicar nada (PyPI rechaza el upload).

> Al 2026-12-07 el nombre `cabrechess` está **libre** en PyPI y en TestPyPI
> (`https://pypi.org/pypi/cabrechess/json` devuelve 404). Se reserva recién con
> la primera publicación, así que conviene no demorar mucho.

## 1. Cuentas

1. Crear cuenta en <https://pypi.org/account/register/> y activar 2FA
   (PyPI lo exige para publicar).
2. Lo mismo en TestPyPI: <https://test.pypi.org/account/register/> (es una
   cuenta aparte; sirve para probar sin ensuciar el PyPI real).

## 2. Trusted Publisher "pendiente" (el proyecto todavía no existe)

En PyPI: **Your account → Publishing → Add a new pending publisher → GitHub**
(<https://pypi.org/manage/account/publishing/>), con estos datos exactos:

| Campo | Valor |
|---|---|
| PyPI Project Name | `cabrechess` |
| Owner | `federicocabrera1978-svg` |
| Repository name | `cabrechess` |
| Workflow name | `pypi.yml` |
| Environment name | `pypi` |

En TestPyPI (<https://test.pypi.org/manage/account/publishing/>) lo mismo, pero
con **Environment name** `testpypi`.

El proyecto se crea solo en la primera publicación y el publisher pendiente pasa
a ser el publisher normal del proyecto.

## 3. Environments en GitHub (opcional pero recomendado)

El workflow usa los environments `pypi` y `testpypi`. GitHub los crea solos la
primera vez que corre el job, pero conviene crearlos antes en
**Settings → Environments** para agregarle a `pypi` una regla de
*Required reviewers* (vos mismo) y limitarlo a la rama `master`. Así cada
publicación real pide un clic de aprobación.

## 4. Publicar

1. Primero en TestPyPI: **Actions → Publicar en PyPI → Run workflow**, rama
   `master`, destino `testpypi`.
2. Probar la instalación desde TestPyPI en un venv limpio (las dependencias
   vienen del PyPI real):

   ```
   python -m venv /tmp/cc && . /tmp/cc/bin/activate
   pip install -i https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ cabrechess
   cabrechess
   ```

3. Si anda, correr de nuevo el workflow con destino `pypi` (solo publica desde
   `master`). Después: `pip install cabrechess`.

## 5. Versiones nuevas

PyPI no deja volver a subir la misma versión. Para cada release: subir la
versión en `cabrechess/_version.py` (como siempre, con su tag y su sección del
CHANGELOG), mergear a `master` y correr el workflow (TestPyPI primero si hubo
cambios de empaquetado).

## Probar el paquete localmente (sin publicar)

```
pip install build twine
python -m build              # deja dist/cabrechess-X.Y.Z.tar.gz y .whl
twine check --strict dist/*
python -m venv /tmp/cc && /tmp/cc/bin/pip install dist/*.whl
cd /tmp && /tmp/cc/bin/cabrechess
```
