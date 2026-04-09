# Buscaminas en Python

Implementación completa del clásico juego Buscaminas desarrollada en Python, con separación clara entre lógica del juego e interfaz gráfica (tkinter), persistencia de partidas y suite de tests unitarios.

## Características

- Tablero de 10x10 con 15 minas (configurable desde el código)
- Generación aleatoria de minas garantizando posiciones únicas
- Expansión automática en cascada al descubrir zonas vacías (BFS)
- Sistema de banderas para marcar celdas sospechosas (clic derecho)
- Detección automática de victoria y derrota
- Guardado y carga de partidas en curso desde archivos de texto
- Reinicio del juego con un tablero nuevo y diferente al anterior
- Interfaz gráfica con colores por número (estilo clásico del Buscaminas)
- Suite de tests unitarios con `unittest`

## Estructura del proyecto

```
buscaminas/
├── buscaminas.py           # Lógica del juego (tablero, minas, reglas, guardado)
├── interfaz_buscaminas.py  # Interfaz gráfica con tkinter
├── tests_propios.py        # Tests unitarios de la lógica
└── README.md
```

### `buscaminas.py`

Contiene toda la lógica independiente de la interfaz:

| Función | Descripción |
|---|---|
| `crear_juego` | Inicializa el estado completo del juego |
| `descubrir_celda` | Lógica del clic: revela celda, activa cascada o termina el juego |
| `marcar_celda` | Coloca o quita una bandera en una celda |
| `verificar_victoria` | Comprueba si todas las celdas seguras están descubiertas |
| `reiniciar_juego` | Genera un nuevo tablero distinto al actual |
| `guardar_estado` | Persiste el tablero lógico y visible en `tablero.txt` / `tablero_visible.txt` |
| `cargar_estado` | Carga y valida un estado guardado desde archivos |

El estado del juego es un diccionario (`EstadoJuego`) con las claves:
- `tablero`: matriz de enteros (`-1` = mina, `0-8` = minas adyacentes)
- `tablero_visible`: lo que ve el jugador (vacío, bandera, número o bomba)
- `filas`, `columnas`, `minas`, `juego_terminado`

### `interfaz_buscaminas.py`

Interfaz gráfica construida con `tkinter`. Cada celda es un botón:
- **Clic izquierdo**: descubrir celda
- **Clic derecho** (Button-2): colocar/quitar bandera

Colores por número al estilo clásico: 1=azul, 2=verde, 3=rojo, 4=azul oscuro, etc.

### `tests_propios.py`

Tests unitarios organizados por módulo de la lógica:
- `colocar_minasTest`: verifica dimensiones, cantidad y unicidad de minas
- `calcular_numerosTest`: verifica el cálculo de minas adyacentes
- `crear_juegoTest`: verifica el estado inicial del juego
- Tests de marcado, descubrimiento, cascada, victoria, reinicio, guardado y carga

## Requisitos

- Python 3.10+
- `tkinter` (incluido en la mayoría de instalaciones de Python)

Si no tenés tkinter instalado:

```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# Windows (con Chocolatey)
choco install python-tk
```

## Cómo ejecutar

```bash
# Iniciar el juego con interfaz gráfica
python interfaz_buscaminas.py

# Correr los tests
python -m unittest tests_propios.py
```

## Formato de guardado

El estado se guarda en dos archivos en el directorio de trabajo:

- `tablero.txt`: matriz lógica separada por comas (`-1` para minas)
- `tablero_visible.txt`: estado visible (`?` = oculto, `*` = bandera, dígitos = descubierto)

Al cargar, se validan dimensiones, cantidad de minas y caracteres permitidos antes de restaurar el estado.
