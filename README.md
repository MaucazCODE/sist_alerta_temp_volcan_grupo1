# Sistema Distribuido de Alerta Temprana Volcánica

Proyecto 1 - Grupo 1
Simulación de Sistemas Robóticos - ESPOL

## 1. Descripción del proyecto

Sistema distribuido desarrollado en ROS 2 y C++ para simular el monitoreo de caída de ceniza volcánica. 
Permite transmitir datos de sensores, evaluar niveles de alerta, consultar el estado operativo de los nodos remotos y ejecutar acciones simuladas de diagnóstico y mantenimiento.

## 2. Requisitos y dependencias

- Ubuntu compatible con la distribución de ROS 2 instalada.
- ROS 2.
- Git.
- Colcon.
- Compilador C++.
- ament_cmake.
- rclcpp.
- rclcpp_action.
- std_msgs.
- action_msgs.
- rcl_interfaces.
- rosidl_default_generators.
- rosidl_default_runtime.
- rqt_graph.

## 3. Estructura del proyecto

    sist_alerta_temp_volcan_grupo1/
    ├── action/
    │   └── CleanSensorMemory.action
    ├── config/
    │   └── umbrales_alerta.yaml
    ├── msg/
    │   └── CustomMsg.msg
    ├── src/
    │   ├── central_alert_node.cpp
    │   ├── lectorsensor.cpp
    │   ├── sensor_cleanup_client.cpp
    │   ├── sensor_cleanup_server.cpp
    │   ├── sensorat1.cpp
    │   └── status_service_client.cpp
    ├── srv/
    │   └── CheckSensorStatus.srv
    ├── CMakeLists.txt
    └── package.xml

## 4. Instalación y compilación

Crear un workspace y clonar el repositorio:

```bash
mkdir -p ~/ros2_alerta_ws/src
cd ~/ros2_alerta_ws/src
git clone https://github.com/MaucazCODE/sist_alerta_temp_volcan_grupo1.git
```

Cargar el entorno de ROS 2. Reemplazar DISTRIBUCION por la
versión instalada (jazzy).

```bash
source /opt/ros/jazzy/setup.bash
```

Instalar las dependencias y compilar:

```bash
cd ~/ros2_alerta_ws
rosdep install --from-paths src --ignore-src -r -y
colcon build --packages-select sist_alertatemp_volcan
source install/setup.bash
```

## 5. Ejecución de nodos y tópicos

Antes de ejecutar cada nodo en una nueva terminal, cargar
el entorno de ROS 2 y del workspace.

### Terminal 1: Nodo publicador

```bash
ros2 run sist_alertatemp_volcan sensorat1
```

### Terminal 2: Nodo suscriptor

```bash
ros2 run sist_alertatemp_volcan lectorsensor
```

El publicador transmite mensajes cada segundo mediante
los tópicos std_string_topic y custom_topic.

Las políticas QoS utilizadas son Reliable, Transient Local
y KeepLast(10).

## 6. Parámetros y servicios

### Terminal 3: Nodo centralizador

```bash
ros2 run sist_alertatemp_volcan central_alert_node --ros-args --params-file $(ros2 pkg prefix sist_alertatemp_volcan)/share/sist_alertatemp_volcan/config/umbrales_alerta.yaml
```

### Parámetros iniciales

| Parámetro | Valor |
|---|---|
| umbral_advertencia | 5.0 |
| umbral_critico | 15.0 |
| timeout_sensor_seg | 5.0 s |

Los umbrales corresponden a valores de simulación.

### Modificación dinámica de parámetros

Desde una terminal adicional:

```bash
ros2 param set /central_alert_node umbral_critico 8.0
```

El cambio permite evaluar la transición de advertencia
a alerta crítica sin reiniciar el nodo centralizador.

### Consulta del estado operativo

```bash
ros2 run sist_alertatemp_volcan status_service_client 1
```

El servicio devuelve el estado operativo, nivel de alerta,
última densidad registrada y un mensaje informativo.

Para comprobar la desconexión, detener el nodo publicador,
esperar más de cinco segundos y repetir la consulta.

## 7. Acciones de mantenimiento

### Terminal 4: Servidor de acción

```bash
ros2 run sist_alertatemp_volcan sensor_cleanup_server
```

### Terminal 5: Cliente de acción

```bash
ros2 run sist_alertatemp_volcan sensor_cleanup_client
```

La acción simula cuatro etapas de mantenimiento:

1. Autodiagnóstico.
2. Limpieza de buffers.
3. Limpieza de memoria de telemetría.
4. Verificación del estado del sensor.

El servidor reporta el progreso en porcentajes de
25%, 50%, 75% y 100%.

Para solicitar la cancelación de la acción, presionar
Ctrl+C en la terminal del cliente antes de que finalice.

## 8. Visualización del sistema

Con los nodos activos, ejecutar:

```bash
ros2 run rqt_graph rqt_graph
```

Esta herramienta permite visualizar las conexiones entre
los nodos, tópicos y canales de comunicación de las acciones.

## 9. Resultados esperados

- Comunicación entre publicador y suscriptor.
- Clasificación de los niveles de alerta.
- Modificación dinámica de parámetros.
- Detección de sensores fuera de línea.
- Consulta del estado operativo mediante servicios.
- Retroalimentación y cancelación de acciones.
