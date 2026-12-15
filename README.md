# Selector de convocatorias (flujo infinito) — Haskell

Miniproyecto de programación funcional.

## ¿Qué hace?

Existe una lista **infinita** de convocatorias (cursos y hackatones), generada de forma perezosa con una fórmula.
El programa toma bajo demanda solo las primeras **N** y elige el mejor subconjunto que cumpla:

- La suma de horas semanales es **menor** al límite indicado.
- El puntaje curricular (`valorCV`) es **estrictamente creciente** en el orden del flujo.
- Entre todos los que cumplen, se queda con el de **mayor suma de puntaje**.

Gracias a la evaluación perezosa, `take n flujoEventos` nunca evalúa el elemento N+1.

## Estructura

| Archivo | Responsabilidad |
|---|---|
| `Evento.hs` | Tipo `Evento` y el flujo infinito `flujoEventos` |
| `Seleccion.hs` | `candidatos` (subconjuntos válidos con poda) y `seleccionarDeFlujo` |
| `Main.hs` | Lee N y horas por argumentos e imprime la selección |
| `gui.py` | Interfaz sencilla con tkinter (opcional) |

## Requisitos

- **GHC** (Haskell). Se probó con GHC 9.4.7. Instalación: <https://www.haskell.org/ghcup/>
- **Python 3** con tkinter (solo para la interfaz; en Windows ya viene con el instalador oficial).

## Compilar

```
ghc Main.hs -o convocatorias
```

Esto genera `convocatorias.exe` en Windows (o `convocatorias` en Linux/macOS).

## Ejecutar por terminal

```
convocatorias N HORAS
```

Ejemplo con N = 12 y 12 horas máximas:

```
convocatorias 12 12
```

Salida (una fila por convocatoria: `id horas puntos`):

```
1 3 21
5 2 25
6 3 36
10 2 40
```

Es decir, se eligen las convocatorias 1, 5, 6 y 10: 10 horas en total y 122 puntos de CV.

### Sin compilar

Si no se puede generar el ejecutable, también funciona directamente con:

```
runghc Main.hs 12 12
```

## Ejecutar con interfaz gráfica

1. Compilar primero (paso anterior), para que exista el ejecutable en la misma carpeta que `gui.py`.
2. En Windows, verificar que `gui.py` llame a `convocatorias.exe` en el `subprocess.run`.
3. Correr:

```
python gui.py
```

Escribir N y las horas máximas, y presionar **Calcular**. Se muestra una tabla con las convocatorias elegidas y un resumen con horas usadas y puntos totales.

## Notas

- Las convocatorias son **simuladas** con una fórmula, no hay base de datos:
  - horas: `i mod 5 + 2` (entre 2 y 6)
  - puntaje CV: `(i * 11) mod 40 + 10` (entre 10 y 49)
- El problema es exponencial: la cantidad de subconjuntos crece como 2ⁿ. La poda en `candidatos` descarta los inválidos desde que se construyen, pero con N y límites de horas muy grandes el tiempo sigue creciendo mucho.
- El límite de horas es **estricto** (`<`). Con `<=` los resultados pueden cambiar.

## Si falla al compilar en Windows

- `Permission denied` al enlazar: cerrar la interfaz y correr `taskkill /F /IM convocatorias.exe`, luego compilar de nuevo.
- Si el antivirus bloquea el `.exe`, agregar la carpeta a las exclusiones.