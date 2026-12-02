# Caso Práctico: Memoria Compartida Distribuida (DSM)
**Materia:** Sistemas Distribuidos – Ingeniería en Sistemas de Información (UTN – FRCU)

## Desarrollo de los Ejercicios
### 1. Nivel Hardware – Arquitectura NUMA
Se inspeccionó la topología de memoria y CPU del entorno Linux mediante `lscpu` y `numactl --hardware`, compilando y ejecutando el programa de prueba en C (`test_mem.c`) con optimización `-O2` sobre el nodo local (`node 0`). En esta ejecución no fue posible contrastar la penalización por acceso remoto (30%–60% mayor en sistemas multi-nodo) debido a que el entorno expone un único nodo NUMA (`node 0`), comportándose en la práctica de manera uniforme similar a un sistema **UMA** con un tiempo base de ejecución de **1.75 segundos**.

### 2. Nivel Sistema Operativo – DSM en Máquinas Homogéneas
Se simuló un espacio de memoria compartida por software conectando dos contenedores Docker homogéneos (`nodo1` y `nodo2`) a la red interna `dsmnet`. El contenedor `nodo1` alojó una variable compartida en memoria expuesta mediante una API REST en Flask (`GET /valor`, `POST /valor` y `POST /incrementar`) protegida con un `Lock`, mientras que `nodo2` realizó lecturas, asignaciones directas e incrementos concurrentes con múltiples hilos para verificar la sincronización entre nodos y comprobar que el estado en memoria se pierde al reiniciar el contenedor.

### 3. Nivel Sistema Distribuido – Máquinas Heterogéneas
Se desplegó un contenedor de **Redis** (`redis-shared`) como middleware de memoria compartida lógica accesible por red en el puerto `6379`, operando sobre las mismas claves desde dos entornos distintos: **Ubuntu (WSL2)** y **Windows**. Mediante scripts en Python se escribieron valores iniciales desde Linux y se leyeron y actualizaron desde Windows utilizando operaciones atómicas nativas (`SET` e `INCR`), verificando que el middleware abstrae las diferencias de entorno y mantiene un estado compartido consistente.

## Conclusión General
A través de los tres niveles se comprobó que la memoria compartida distribuida puede implementarse desde el hardware hasta la capa de aplicación, intercambiando transparencia y rendimiento físico por flexibilidad e interoperabilidad. Mientras que a nivel de hardware (NUMA) la proximidad física determina la latencia y la coherencia es transparente, en entornos homogéneos y heterogéneos sobre red la memoria compartida se construye como una abstracción lógica que requiere mecanismos explícitos de sincronización (como bloqueos o operaciones atómicas en un middleware como Redis) y contempla la dependencia de la red y la persistencia del estado.