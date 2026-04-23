# 🧾 Sistema de Inventario - MOTCOM

Aplicación de consola desarrollada en Python para la gestión de productos, que permite realizar operaciones CRUD (Crear, Leer, Actualizar y Eliminar) utilizando una base de datos SQLite.

---

## 🚀 Funcionalidades

* ➕ Agregar productos
* 📋 Listar todos los productos
* 🔍 Buscar productos por nombre
* ✏️ Actualizar información de productos
* ❌ Eliminar productos
* ⚠️ Reporte de cantidad 
* 💾 Persistencia de datos con SQLite

---

## 🛠️ Tecnologías utilizadas

* Python 3
* SQLite3
* Colorama (para interfaz en consola)

---

## 📂 Estructura del proyecto

```
inventario/
│
├── main.py             # Punto de entrada del programa
├── funciones.py        # Lógica del sistema (CRUD)
├── inventario_db.py    # Conexión y configuración de base de datos
└── inventario.db       # Base de datos (se crea automáticamente)
```

---

## ⚙️ Instalación y ejecución

1. Clonar el repositorio:

```bash
git clone https://github.com/daviperron-stack/inventario-python.git
cd inventario-python
```

2. Instalar dependencias:

```bash
pip install colorama
```

3. Ejecutar el programa:

```bash
python main.py
```

---

## 🖥️ Ejemplo de uso

```
===== INVENTARIO =====
1. Agregar producto
2. Mostrar productos
3. Buscar producto
4. Eliminar producto
5. Actualizar producto
6. Reporte por cantidad
7. Salir
```

---

## 📸 Capturas

### Menu principal

![Menu](screenshots/menu.png)

### Agregar productos

![Agregar](screenshots/agregar-producto.png)

### Listado de productos

![Listado](screenshots/listado-productos.png)

---

## 💡 Aprendizajes

Este proyecto fue desarrollado con el objetivo de:

* Practicar lógica de programación en Python
* Implementar un sistema CRUD completo
* Trabajar con bases de datos (SQLite)
* Mejorar la organización del código en múltiples archivos

---

## 🚧 Mejoras futuras

* Interfaz gráfica (Tkinter o web)
* Sistema de usuarios / login
* Exportación de datos (CSV / Excel)
* API REST con Flask

---

## 👤 Autor

**Santellan Perron David**

* GitHub: https://github.com/daviperron-stack
* LinkedIn: www.linkedin.com/in/davi-perron

---

## 📌 Estado del proyecto

🟢 Proyecto funcional y en mejora continua

---
