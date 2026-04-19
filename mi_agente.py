"""
mi_agente.py — Agente Basado en Utilidad con BFS Completo
Autor: [Jefferson Jhosep]
Descripción: Agente que encuentra SIEMPRE el camino más corto a la meta,
rodeando obstáculos en cualquier dirección necesaria.
"""

from entorno import Agente
from collections import deque

class MiAgente(Agente):
    """
    Agente que usa BFS completo para encontrar la ruta óptima.
    """

    def __init__(self):
        super().__init__(nombre="Agente Utilidad BFS")
        self.mapa_mental = {}
        self.posicion_meta_conocida = None
        self.plan_actual = []
        self.visitadas = set()
        self.ultima_posicion = None
        self.contador_estancado = 0

    def al_iniciar(self):
        print(f"[{self.nombre}] Iniciando navegación con BFS completo...")
        self.mapa_mental = {}
        self.plan_actual = []
        self.posicion_meta_conocida = None
        self.visitadas = set()
        self.ultima_posicion = None
        self.contador_estancado = 0

    def actualizar_mapa_mental(self, percepcion):
        """Registra el entorno inmediato en el mapa mental."""
        pos = percepcion['posicion']
        r, c = pos
        
        self.mapa_mental[(r, c)] = 'libre'
        self.visitadas.add((r, c))
        
        for direccion in ['arriba', 'abajo', 'izquierda', 'derecha']:
            estado = percepcion[direccion]
            dr, dc = self.DELTAS[direccion]
            nr, nc = r + dr, c + dc
            
            if estado == 'meta':
                self.mapa_mental[(nr, nc)] = 'meta'
                self.posicion_meta_conocida = (nr, nc)
            elif estado == 'pared':
                self.mapa_mental[(nr, nc)] = 'pared'
            elif estado == 'libre':
                if self.mapa_mental.get((nr, nc)) != 'meta':
                    self.mapa_mental[(nr, nc)] = 'libre'
            elif estado is None:
                self.mapa_mental[(nr, nc)] = 'borde'

    def bfs_completo(self, inicio, objetivo):
        """
        BFS COMPLETO que busca en TODAS direcciones para encontrar la meta.
        No tiene restricciones de dirección.
        """
        if inicio == objetivo:
            return []

        cola = deque()
        cola.append(inicio)
        visitados_bfs = set([inicio])
        came_from = {}
        
        while cola:
            actual = cola.popleft()
            r, c = actual
            
            # Explorar en las 4 direcciones
            for direccion in ['arriba', 'abajo', 'izquierda', 'derecha']:
                dr, dc = self.DELTAS[direccion]
                nr, nc = r + dr, c + dc
                vecino = (nr, nc)
                
                # Obtener el estado de la celda vecina
                estado_vecino = self.mapa_mental.get(vecino, 'desconocido')
                
                # Consideramos transitable: 'libre', 'meta', o 'desconocido'
                # (asumimos que lo desconocido es libre para poder explorar)
                es_transitable = estado_vecino in ['libre', 'meta', 'desconocido']
                
                if es_transitable and vecino not in visitados_bfs:
                    visitados_bfs.add(vecino)
                    came_from[vecino] = (actual, direccion)
                    cola.append(vecino)
                    
                    # Si encontramos el objetivo, reconstruimos el camino
                    if vecino == objetivo:
                        camino_acciones = []
                        nodo = objetivo
                        while nodo != inicio:
                            nodo_prev, accion = came_from[nodo]
                            camino_acciones.append(accion)
                            nodo = nodo_prev
                        camino_acciones.reverse()
                        return camino_acciones
        
        return None

    def bfs_explorar_para_encontrar_meta(self, inicio):
        """
        BFS que busca activamente la meta en el mapa conocido.
        Si no encuentra la meta, busca la frontera desconocida más cercana.
        """
        cola = deque()
        cola.append(inicio)
        visitados_bfs = set([inicio])
        came_from = {}
        
        while cola:
            actual = cola.popleft()
            r, c = actual
            
            for direccion in ['arriba', 'abajo', 'izquierda', 'derecha']:
                dr, dc = self.DELTAS[direccion]
                nr, nc = r + dr, c + dc
                vecino = (nr, nc)
                
                estado_vecino = self.mapa_mental.get(vecino, 'desconocido')
                
                if vecino not in visitados_bfs:
                    if estado_vecino == 'meta':
                        # ¡Encontramos la meta!
                        camino_acciones = []
                        nodo = actual
                        while nodo != inicio:
                            nodo_prev, accion = came_from[nodo]
                            camino_acciones.append(accion)
                            nodo = nodo_prev
                        camino_acciones.reverse()
                        camino_acciones.append(direccion)
                        return camino_acciones
                        
                    elif estado_vecino == 'desconocido':
                        # Frontera desconocida - exploramos aquí
                        camino_acciones = []
                        nodo = actual
                        while nodo != inicio:
                            nodo_prev, accion = came_from[nodo]
                            camino_acciones.append(accion)
                            nodo = nodo_prev
                        camino_acciones.reverse()
                        camino_acciones.append(direccion)
                        return camino_acciones
                        
                    elif estado_vecino == 'libre':
                        visitados_bfs.add(vecino)
                        came_from[vecino] = (actual, direccion)
                        cola.append(vecino)
        
        return None

    def decidir(self, percepcion):
        """Toma de decisión principal."""
        
        # 1. Actualizar mapa mental
        self.actualizar_mapa_mental(percepcion)
        pos_actual = percepcion['posicion']
        
        # Detectar estancamiento (misma posición que el paso anterior)
        if pos_actual == self.ultima_posicion:
            self.contador_estancado += 1
        else:
            self.contador_estancado = 0
        self.ultima_posicion = pos_actual
        
        # Si estamos muy estancados, forzar exploración
        if self.contador_estancado > 3:
            print(f"[{self.nombre}] ¡Estancado! Forzando exploración...")
            self.plan_actual = []
            self.contador_estancado = 0
        
        # 2. PRIORIDAD ABSOLUTA: Si vemos la meta, ir directamente
        for direccion in self.ACCIONES:
            if percepcion[direccion] == 'meta':
                print(f"[{self.nombre}] ¡Meta visible! Yendo {direccion}")
                return direccion
        
        # 3. Ejecutar plan existente si es válido
        if self.plan_actual:
            siguiente_accion = self.plan_actual.pop(0)
            if percepcion[siguiente_accion] in ['libre', 'meta']:
                return siguiente_accion
            else:
                # El plan falló (encontramos una pared inesperada)
                self.plan_actual = []
        
        # 4. Si conocemos la posición exacta de la meta, planificar hacia ella
        if self.posicion_meta_conocida is not None:
            plan = self.bfs_completo(pos_actual, self.posicion_meta_conocida)
            if plan is not None and len(plan) > 0:
                self.plan_actual = plan[1:]
                return plan[0]
        
        # 5. Si no conocemos la meta, usar el GPS como guía
        vert, horiz = percepcion['direccion_meta']
        
        # Intentar movernos en la dirección del GPS
        if vert != 'ninguna' and percepcion[vert] == 'libre':
            return vert
        if horiz != 'ninguna' and percepcion[horiz] == 'libre':
            return horiz
        
        # 6. Si el GPS está bloqueado, explorar para encontrar la meta
        plan_exploracion = self.bfs_explorar_para_encontrar_meta(pos_actual)
        if plan_exploracion is not None and len(plan_exploracion) > 0:
            self.plan_actual = plan_exploracion[1:]
            if percepcion[plan_exploracion[0]] in ['libre', 'meta', 'desconocido']:
                return plan_exploracion[0]
        
        # 7. Fallback: Moverse a cualquier celda libre no visitada
        for direccion in self.ACCIONES:
            if percepcion[direccion] == 'libre':
                dr, dc = self.DELTAS[direccion]
                nr, nc = pos_actual[0] + dr, pos_actual[1] + dc
                # Preferir celdas no visitadas para evitar ciclos
                if (nr, nc) not in self.visitadas:
                    return direccion
        
        # 8. Último recurso: cualquier celda libre
        for direccion in self.ACCIONES:
            if percepcion[direccion] == 'libre':
                return direccion
                
        # 9. Si todo falla, intentar moverse aunque sea a una pared (no se moverá)
        return 'abajo'