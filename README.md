# Aplicación de Login con Streamlit

Una aplicación web simple construida con Streamlit que implementa un sistema de inicio de sesión con validación de usuarios y una interfaz de panel de control.

## Características

- Sistema de autenticación de usuarios
- Validación de contraseñas
- Gestión segura de sesiones
- Interfaz de panel de control para usuarios autenticados
- Pruebas unitarias para funciones de validación

## Estructura del Proyecto

```
├── app.py                 # Punto de entrada de la aplicación
├── pages/                 # Páginas de Streamlit
│   └── dashboard.py       # Interfaz del panel de control
├── src/                   # Código fuente
│   ├── my_library.py     # Funciones auxiliares
│   └── validez.py        # Funciones de validación
├── tests/                 # Directorio de pruebas
│   ├── test_saludar/
│   ├── test_validar_pass/
│   ├── test_validar_user_pass/
│   └── test_validar_usuario/
└── requirements.txt       # Dependencias del proyecto
```

## Requisitos

El proyecto requiere Python y los siguientes paquetes:
- streamlit==1.51.0
- pytest (para ejecutar pruebas)
- Otras dependencias listadas en `requirements.txt`

## Instalación

1. Clonar el repositorio:
```bash
git clone https://github.com/renzoC18/ejercicio-streamlit-lorenzo-cadenas.git
cd ejercicio-streamlit-lorenzo-cadenas
```

2. Crear y activar un entorno virtual:
```bash
python -m venv env
# En Windows
env\Scripts\activate
# En Unix o MacOS
source env/bin/activate
```

3. Instalar los paquetes requeridos:
```bash
pip install -r requirements.txt
```

## Uso

1. Iniciar la aplicación Streamlit:
```bash
streamlit run app.py
```

2. Abrir el navegador web y navegar a la URL mostrada en la terminal (típicamente http://localhost:8501)

3. Usar las siguientes credenciales para iniciar sesión:
   - Usuario: Admin
   - Contraseña: admin2024

## Pruebas

Para ejecutar las pruebas:
```bash
pytest
```

## Contribuir

1. Hacer un fork del repositorio
2. Crear una nueva rama para tu funcionalidad
3. Hacer commit de tus cambios
4. Hacer push a tu rama
5. Crear un Pull Request

## Licencia

Este proyecto está licenciado bajo la Licencia MIT - ver el archivo LICENSE para más detalles.

## Autor

- Lorenzo Cadenas
- GitHub: [@renzoC18](https://github.com/renzoC18)