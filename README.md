
![Logo ISF](/front/static/images/LogoISF.png)

# INVENTARIO ISF

La aplicación trata de brindar una solución el problema al momento de relevar y gestionar herramientas de **Ingenieria Sin Fronteras**. 

Esto permitirá tener un mayor control sobre los elementos que se encunetren en las distintas obas y/o despositos; Registrar los movimietos de cada una de ellas por parte de la asociación civil.

## Cómo levantar la app

Con MySQL corriendo y la base cargada (`back/db/init.sql` y después `back/db/seed.sql`):

```bash
cd back && python app.py     # API en http://127.0.0.1:5001
cd front && python app.py    # páginas en http://127.0.0.1:5002
```

Los dos usan **waitress**, que mantiene abiertas las conexiones entre pedidos (el servidor de desarrollo de Flask abre una por pedido, y desde Codespaces eso se nota mucho). Mientras se edita el código conviene usar el servidor de desarrollo, que se reinicia solo al guardar:

```bash
python app.py --debug
```

Entrar por **http://127.0.0.1:5002** (no `localhost`: el back solo acepta pedidos de ese origen).

## Usuarios de prueba

`back/db/seed.sql` crea usuarios de ejemplo. **Todos tienen la contraseña `admin123`** (solo para desarrollo y tests):

- `admin@example.com`: **administrador**, nodo 1
- `tomas.gomez@example.com`: **estándar**, nodo 1
- el resto de los usuarios del seed son estándar, de los nodos 1, 2 y 3

## Roles

| | Estándar | Administrador |
|---|---|---|
| Ver y operar en su nodo (movimientos, altas, bajas) | sí | sí |
| Operar en otro nodo | — | sí: elige el nodo en el selector **Nodo** de la barra de arriba |
| Ver, editar y borrar herramientas y obras de otros nodos por id | — | sí |
| Catálogos (estados, marcas, tipos de herramientas) | solo ver | crear, editar y borrar |
| Usuarios | solo su perfil | ver todos, crear, editar, cambiar rol y desactivar (sección **Usuarios** del menú) |

- Lo que un estándar no puede hacer responde **403** en la API, aunque llame directo sin pasar por la pantalla.
- Los usuarios no se borran: se **desactivan**, porque quedan en el historial de movimientos. Un usuario desactivado no puede iniciar sesión.
- Un administrador no puede quitarse a sí mismo el rol ni desactivarse.
- **Nodo de trabajo:** todo el back trabaja sobre el `nodo_id` del token. Cuando un administrador elige otro nodo (`POST /usuarios/nodo-de-trabajo`), el back le da un token nuevo con ese nodo. Su nodo "de pertenencia" no cambia, y al volver a iniciar sesión arranca en su propio nodo.

## Tests

Los tests del back están en `back/tests/`:

- **Unitarios** (`back/tests/*.py`): simulan la base de datos, no necesitan MySQL.
- **De integración** (`back/tests/integracion/`): corren contra un MySQL real. Crean una base aparte, `inventario_test`, a partir de `back/db/init.sql` y `back/db/seed.sql`, y la borran al terminar. Usan `HOST`, `USER_DB` y `PASSWORD_DB` del `.env`. Si no hay MySQL disponible, se saltean.

```bash
cd back
python -m pytest                       # todos
python -m pytest -m "not integracion"  # solo unitarios (no necesitan MySQL)
python -m pytest -m integracion        # solo integración
```

### CI

En GitHub Actions (`.github/workflows/tests.yml`) corren todos los tests, con un MySQL 8 propio:

- en cada **pull request hacia `desarrollo`**, para ver si algo se rompe antes de mergear;
- en cada **push a `desarrollo`** (incluye los merges).
