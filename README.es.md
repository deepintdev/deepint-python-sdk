# SDK de Python de AIR-Core

*[Read in English](https://github.com/deepintdev/deepint-python-sdk/blob/master/README.md)*

`aircore` es el SDK de Python de [AIR-Core](https://app.air-core.io). Envuelve el [API de AIR-Core](https://app.air-core.io/docs/api) (v2) con objetos para organizaciones, espacios de trabajo, fuentes, modelos, visualizaciones, cuadros de mando, automatizaciones y tareas, y trabaja con DataFrames de `pandas`.

## Instalación

```bash
python3 -m pip install aircore-sdk
```

La distribución se llama `aircore-sdk` y el paquete que importas es `aircore`. Necesitas Python 3.8 o posterior.

## Credenciales

Crea un token en AIR-Core en *Cuenta → API y aplicaciones de IA → Nuevo token* (solo se muestra al crearlo: cópialo entonces) y dáselo al SDK de una de estas formas, por este orden de prioridad:

1. En el código: `Credentials.build(token='…', instance='app.air-core.io')`.
2. Con las variables de entorno `AIRCORE_TOKEN` y `AIRCORE_INSTANCE` (siguen valiendo `DEEPINT_TOKEN` y `DEEPINT_INSTANCE`).
3. Con un fichero `~/.deepint.ini` con `token` e `instance` en la sección `[DEFAULT]`.

Si no indicas la instancia, se usa `app.air-core.io`.

## Primeros pasos

```python
import pandas as pd
from aircore import Credentials, Organization

credentials = Credentials.build(token='tu token')  # o define AIRCORE_TOKEN
org = Organization.build(organization_id='id de tu organización', credentials=credentials)

ws = org.workspaces.create(name='ventas', description='Ventas de 2026')
source = ws.sources.create_and_initialize(name='pedidos', description='Pedidos',
                                          data=pd.DataFrame({'unidades': [3, 5, 2], 'precio': [9.5, 7.0, 12.0]}))
print(source.instances.fetch())

# cuadros de mando, modelos y automatizaciones del espacio de trabajo
print(ws.dashboards.fetch_all())
print(ws.models.fetch_all())
print(ws.automations.list())
```

Tienes más ejemplos (fuentes en tiempo real y externas, modelos, explicaciones, tareas, visualizaciones, cuadros de mando y automatizaciones) en el [README en inglés](https://github.com/deepintdev/deepint-python-sdk/blob/master/README.md) y en la [documentación](https://deepint-python-sdk.readthedocs.io/en/latest/index.html).

## Si venías del nombre anterior del paquete

Hasta la versión 2.0 este SDK se instalaba e importaba como `deepint`. Desde la 2.1 es `aircore-sdk` / `import aircore`, con las mismas clases, funciones y comportamiento:

1. Instala la nueva distribución: `python3 -m pip install aircore-sdk` (en tus ficheros de requisitos, cambia el nombre anterior por `aircore-sdk`). Si tienes instalada la distribución anterior, desinstálala antes (`python3 -m pip uninstall deepint`) o actualízala (`python3 -m pip install -U deepint`), que ahora instala `aircore-sdk`.
2. Cambia `import deepint` / `from deepint import ...` por `import aircore` / `from aircore import ...`.

Mientras tanto no se rompe nada: `import deepint` sigue funcionando como alias de `aircore`, devuelve exactamente los mismos objetos (`deepint.Organization is aircore.Organization`) y emite un `DeprecationWarning`. Las variables de entorno `DEEPINT_TOKEN` y `DEEPINT_INSTANCE`, el fichero `~/.deepint.ini` y las excepciones `Deepint*Error` conservan su nombre.
