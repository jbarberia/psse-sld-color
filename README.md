# PSSE SLD Color

Herramientas modulares para inspeccionar y colorear componentes de un diagrama
unifilar (SLD) en PSSE. La implementación inicial se basaba en un único script
que mezclaba la lectura del diagrama, la selección de equipos, la topología y
los colores; este repositorio separa esas responsabilidades y permite probar
la lógica sin tener PSSE instalado.

## Funcionalidades

- Colorear los equipos conectados a uno o más buses.
- Limitar el coloreado a códigos de equipo del SLD, como `LII`, `TR`, `ME` o
  `LO`.
- Listar los componentes dibujados y filtrarlos por código de equipo, por
  ejemplo `ME` para generadores.
- Colorear un único componente por su `MapString` completo. Si ese identificador
  no es único en el diagrama, se informa el error en lugar de colorear varios.
- Obtener buses de influencia a cierta cantidad de saltos usando la topología
  de PSSE.
- Mantener el núcleo compatible con la sintaxis de Python 2.7 utilizada por
  PSSE 34.

## Estructura

```text
psse_sld_color/
  coloring.py       Adaptador para el diagrama SLD y sus componentes
  map_strings.py    Interpretación de MapStrings y tipos de equipo
  topology.py       Recorrido de topología por niveles
tests/              Pruebas que no requieren PSSE
examples/           Ejemplo ejecutable dentro del entorno PSSE
Makefile            Tareas de prueba e instalación
pyproject.toml      Configuración del backend de empaquetado
```

El proyecto no requiere dependencias de ejecución fuera de PSSE. `setup.py`
mantiene la metadata compatible con Python 2.7; `pyproject.toml` declara el
backend de construcción para instalaciones modernas.

## Uso en PSSE

Agrega la raíz del repositorio al `PYTHONPATH` de la instalación de Python que
usa PSSE. Ejecuta este código dentro de la sesión/entorno compatible con PSSE
34. El paquete importa internamente `psse34`, `psspy` y `sliderPy` desde la
instalación local de PSSE; por sus licencias, esos módulos no se distribuyen
con este repositorio.

```python
from psse_sld_color import SLDColorer, get_influence_buses, initialize_psse

initialize_psse()
colorer = SLDColorer()

# Listar los generadores dibujados, con su MapString y buses asociados.
for generator in colorer.list_sld_components(component_type="ME"):
    print("{} | buses {}".format(generator.map_string, generator.buses))

# Colorear solo líneas conectadas a los buses indicados.
colorer.color_by_buses(
    [2272, 2356, 2228],
    color=(255, 0, 0),
    equipment_types=("LII",),
)

# Reemplazar por el MapString exacto de un componente del diagrama.
colorer.color_component("LII 2272 2356 1", color=(0, 255, 0))

influence = get_influence_buses([2272], levels=2)
colorer.color_by_buses(influence, color=(0, 0, 255))
```

Los códigos y campos interpretados proceden del script original: `BU` y
`SWS` identifican un bus en el segundo campo; para los demás tipos soportados,
los campos de bus son los que están entre el código del equipo y el último
campo. `color_by_buses` colorea también los links de un componente cuando
`sliderPy` los expone.

## Instalación y pruebas

Con GNU Make y Python disponibles en el `PATH`, desde la raíz del repositorio:

```powershell
make test
make install
make clean
```

El `Makefile` apunta a `C:/python27/python.exe`, el intérprete de PSSE 34. Si
Python 2.7 está instalado en otra ruta, ajusta la variable `PYTHON` allí. Las
pruebas usan dobles simples para `sliderPy` y `psspy`; no necesitan una licencia
ni una instalación de PSSE.

`make clean` elimina los archivos `.pyc` generados en el paquete, las pruebas y
los ejemplos.

## Licencia

Este proyecto se distribuye bajo la licencia MIT. Consulta [LICENSE](./LICENSE).
