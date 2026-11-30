
![Logo ISF](/front/static/images/LogoISF.png)

# INVENTARIO ISF

La aplicación trata de brindar una solución el problema al momento de relevar y gestionar herramientas de **Ingenieria Sin Fronteras**. 

Esto permitirá tener un mayor control sobre los elementos que se encunetren en las distintas obas y/o despositos; Registrar los movimietos de cada una de ellas por parte de la asociación civil.

## Usuarios de prueba

`back/db/seed.sql` crea usuarios de ejemplo. **Todos tienen la contraseña `admin123`** (solo para desarrollo y tests):

- `admin@example.com`: administrador, nodo 1
- `tomas.gomez@example.com`: usuario estándar, nodo 1
- el resto de los usuarios del seed son estándar, de los nodos 1, 2 y 3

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
