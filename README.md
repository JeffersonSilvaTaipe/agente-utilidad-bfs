# Proyecto: Agente Inteligente Basado en Utilidad

**Curso:** Inteligencia Artificial
**Autor:** [Tu Nombre Completo]

## 📋 Descripción
Implementación de un agente autónomo capaz de navegar desde un punto **A** hasta un punto **B** en un entorno de cuadrícula (Grid World) con obstáculos (paredes). El agente utiliza un enfoque **Basado en Utilidad** donde la medida de rendimiento es minimizar el número de pasos para llegar a la meta.

## 🧠 Lógica del Agente (mi_agente.py)
El agente no solo sigue una brújula (GPS), sino que construye un **Mapa Mental** del entorno y utiliza el algoritmo de **Búsqueda en Anchura (BFS)** para encontrar la ruta óptima.

### Componentes Clave:
1.  **Percepción y Mapeo (`actualizar_mapa_mental`):** Registra `libre`, `pared`, `meta` o `borde` en un diccionario interno.
2.  **Planificación (`bfs_planificar`):** Calcula la distancia más corta en el mapa conocido para maximizar la utilidad.
3.  **Heurística de Exploración:** Si la meta no es visible o el camino está bloqueado, utiliza la dirección general (GPS) para guiar la búsqueda.

## ▶️ Cómo Ejecutar
1.  Asegúrate de tener Python 3.x y las librerías instaladas:
    ```bash
    pip install matplotlib