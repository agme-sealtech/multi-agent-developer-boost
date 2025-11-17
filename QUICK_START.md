# 🚀 Quick Start - Claude Multi-Agent v3.0

Guía rápida para empezar a usar el sistema en 5 minutos.

## ✨ Novedades v3.0

- ✅ **Tracking de Trello por fase**: Actualiza Trello durante CADA fase
- ✅ **Edición inteligente de archivos**: Detecta y edita archivos existentes con backups
- ✅ **Visibilidad en tiempo real**: Ve el progreso mientras se ejecuta
- ✅ **Sistema de backup automático**: Backups antes de cada edición

## ⚡ Novedades v2.0

- ✅ **Developer genera archivos REALES** en tu proyecto
- ✅ **Reviewer verifica código implementado** (no solo texto)
- ✅ **Ctrl+C para cancelar** en cualquier momento

## ⚡ Setup Rápido

### Windows
```bash
# 1. Ejecutar setup
setup.bat

# 2. Editar .env y agregar tu API key de Claude
notepad .env

# 3. ¡Listo! Ejecuta tu primer comando
python main.py --help
```

### Linux/Mac
```bash
# 1. Ejecutar setup
chmod +x setup.sh
./setup.sh

# 2. Editar .env y agregar tu API key de Claude
nano .env

# 3. ¡Listo! Ejecuta tu primer comando
python3 main.py --help
```

## 🔑 Configuración Mínima

Edita `.env` y agrega como mínimo:

```env
ANTHROPIC_API_KEY=sk-ant-tu-api-key-aqui
```

Para obtener tu API key:
1. Ve a https://console.anthropic.com/
2. Crea una cuenta o inicia sesión
3. Ve a "API Keys" y genera una nueva key
4. Copia y pega en el archivo .env

## 🎯 Primeros Comandos

### 1. Tarea Simple (sin Trello)
```bash
python main.py --task "Crear una función para validar emails"

# El sistema:
# ✅ Planifica la solución
# ✅ Investiga mejores prácticas
# ✅ Genera código en archivos reales
# ✅ Hace code review automático
```

### 2. Con Tarjeta de Trello (Recomendado v3.0)
```bash
python main.py --trello-card ABC123

# El sistema:
# ✅ Ejecuta el flujo completo
# ✅ Actualiza Trello en CADA fase (v3.0)
# ✅ Mueve tarjetas entre listas (v3.0)
# ✅ Detecta y edita archivos existentes (v3.0)
# ✅ Crea backups automáticos (v3.0)
```

### 3. Ver Ayuda
```bash
python main.py --help
```

## 📋 Configuración Opcional de Trello

Solo si quieres integrar con Trello (recomendado para aprovechar v3.0):

1. **Obtener API Key de Trello**
   - Ve a: https://trello.com/power-ups/admin
   - Crea un nuevo Power-Up
   - Copia el API Key

2. **Obtener Token**
   - Ve a: https://trello.com/1/authorize?expiration=never&name=ClaudeMultiAgent&scope=read,write&response_type=token&key=TU_API_KEY
   - Reemplaza TU_API_KEY con tu API key
   - Autoriza y copia el token

3. **Obtener Board ID**
   - Abre tu tablero de Trello
   - Agrega `.json` al final de la URL
   - Busca el campo "id"

4. **Actualizar .env**
```env
TRELLO_API_KEY=tu_api_key
TRELLO_API_TOKEN=tu_token
TRELLO_BOARD_ID=tu_board_id

# NUEVO v3.0 - Listas por fase (OPCIONAL)
TRELLO_LIST_PLANNING=Planning
TRELLO_LIST_RESEARCH=Research
TRELLO_LIST_DEVELOPMENT=Development
TRELLO_LIST_REVIEW=Code Review

# Listas finales
TRELLO_LIST_READY_TO_MERGE=Ready to Merge
TRELLO_LIST_REWORK=Rework
```

5. **Crear Listas en Trello (v3.0)**
   - Crea estas listas en tu tablero para tracking automático:
     - "Planning" ← Nueva fase
     - "Research" ← Nueva fase
     - "Development" ← Nueva fase
     - "Code Review" ← Nueva fase
     - "Ready to Merge"
     - "Rework"

## 🎮 Comandos Principales

```bash
# Tarea simple sin Trello
python main.py --task "Tu descripción de tarea"

# Con tarjeta de Trello (RECOMENDADO v3.0)
python main.py --trello-card ID_TARJETA

# Con más reintentos
python main.py --trello-card ID_TARJETA --max-retries 3

# Especificar repositorio
python main.py --trello-card ID_TARJETA --repo /path/to/repo
```

## 🔍 Verificar que Funciona

```bash
# Test básico del setup
python test_setup.py

# Test rápido con tarea simple
python main.py --task "Crear función de suma"
```

Si ves el output de los agentes trabajando (Planificación → Investigación → Desarrollo → Review), ¡todo está funcionando! 🎉

## ❓ Problemas Comunes

### "ANTHROPIC_API_KEY no está configurada"
- Verifica que editaste el archivo `.env`
- Asegúrate que la API key empieza con `sk-ant-`
- No agregues comillas alrededor de la key

### "No hay cambios para revisar"
- Necesitas tener cambios sin commitear
- Haz: `echo "test" > test.txt` y luego `git add test.txt`
- O ejecuta `python main.py develop` en su lugar

### "Trello API credentials are required"
- Esto es normal si no configuraste Trello
- Trello es opcional, solo agrégalo si lo necesitas
- Puedes usar el sistema sin Trello

## 📚 Siguiente Paso

Lee la documentación completa:
- **[README.md](README.md)**: Visión general del sistema v3.0
- **[FEATURES_V3.md](FEATURES_V3.md)**: Nuevas funcionalidades v3.0 en detalle
- **[USAGE.md](USAGE.md)**: Guía de uso detallada con ejemplos
- **[CHANGELOG.md](CHANGELOG.md)**: Historial de cambios completo

## 💡 Tips v3.0

- Los agentes pueden tardar algunos segundos en responder (están pensando 🤔)
- El primer run puede ser más lento mientras cargan las librerías
- Puedes interrumpir con Ctrl+C si necesitas
- **Nuevo v3.0**: Observa tu tablero de Trello para ver el progreso en tiempo real
- **Nuevo v3.0**: Revisa `.multiagent_backups/` para recuperar versiones anteriores
- **Nuevo v3.0**: Los archivos editados se marcan con ✏️ y los nuevos con ✨

## 🎉 Funcionalidades v3.0 en Acción

Una vez configurado Trello, cuando ejecutes:

```bash
python main.py --trello-card ABC123
```

Verás en Trello:
1. 📝 Comentario agregado después de Planificación
2. 🔄 Tarjeta movida a lista "Planning"
3. 📝 Comentario agregado después de Investigación
4. 🔄 Tarjeta movida a lista "Research"
5. 📝 Comentario con lista de archivos después de Desarrollo
6. 🔄 Tarjeta movida a lista "Development"
7. 📝 Comentario con veredicto después de Code Review
8. 🔄 Tarjeta movida a lista "Code Review"
9. 📝 Comentario final con resumen
10. 🔄 Tarjeta movida a "Ready to Merge" o "Rework"

¡Disfruta usando el sistema multi-agente v3.0! 🚀
