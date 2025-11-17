# 🤖 Claude Multi-Agent System

Sistema de agentes especializados que colaboran usando Claude API para completar tareas complejas de desarrollo de software, incluyendo planificación, investigación, desarrollo y revisión de código.

## 🌟 Características

- **Sistema Multi-Agente**: 5 agentes especializados trabajando en conjunto
- **Integración con Claude API**: Usa la potencia de Claude Sonnet 4.5
- **Integración con Trello**: Obtiene y actualiza tareas automáticamente
- **Code Review Automático**: Revisión exhaustiva de código con git diff
- **Desarrollo Guiado**: Planificación, investigación e implementación coordinada

## 🎭 Agentes del Sistema

### 1. **Orchestrator** 🎼
Coordina el flujo de trabajo entre todos los agentes y gestiona la ejecución de tareas.

### 2. **Planner (Alice)** 🎯
- Analiza el alcance de proyectos
- Descompone tareas complejas en subtareas
- Identifica dependencias y riesgos
- Crea planes de ejecución detallados

### 3. **Researcher (Bob)** 🔬
- Investiga tecnologías y librerías
- Compara opciones con pros y contras
- Proporciona recomendaciones basadas en evidencia
- Analiza mejores prácticas de la industria

### 4. **Developer (Charlie)** 💻
- Implementa soluciones de código
- Sigue mejores prácticas (SOLID, DRY)
- Escribe código documentado y con type hints
- Maneja errores apropiadamente

### 5. **Reviewer (Diana)** 🔍
- Revisa código exhaustivamente
- Evalúa seguridad (OWASP Top 10)
- Analiza performance y arquitectura
- Proporciona feedback constructivo

## 📋 Requisitos

- Python 3.8+
- Git
- API Key de Anthropic (Claude)
- API Key de Trello (opcional)

## 🚀 Instalación

1. **Clonar o descargar el proyecto**

2. **Instalar dependencias**
```bash
cd claude-multiagent
pip install -r requirements.txt
```

3. **Configurar variables de entorno**

Copia el archivo de ejemplo:
```bash
cp .env.example .env
```

Edita `.env` y configura tus API keys:
```env
ANTHROPIC_API_KEY=tu_api_key_de_anthropic
TRELLO_API_KEY=tu_api_key_de_trello
TRELLO_API_TOKEN=tu_token_de_trello
TRELLO_BOARD_ID=id_de_tu_tablero
```

### Obtener API Keys

#### Claude (Anthropic)
1. Visita https://console.anthropic.com/
2. Crea una cuenta o inicia sesión
3. Ve a "API Keys" y genera una nueva key

#### Trello
1. Visita https://trello.com/power-ups/admin
2. Crea un nuevo Power-Up para obtener tu API Key
3. Genera un token en: https://trello.com/1/authorize?expiration=never&name=ClaudeMultiAgent&scope=read,write&response_type=token&key=TU_API_KEY

## 💡 Uso

### Code Review Local

Revisa cambios en tu repositorio Git local:

```bash
# Revisar todos los cambios sin commitear
python main.py code-review

# Revisar solo cambios en staging
python main.py code-review --staged-only

# Revisar cambios en un repositorio específico
python main.py code-review --repo /ruta/al/repo

# Revisar con integración de Trello
python main.py code-review --trello-card ID_DE_TARJETA
```

El sistema:
1. ✅ Obtiene el git diff de cambios locales
2. 🎯 Planifica la revisión
3. 🔬 Investiga mejores prácticas relacionadas
4. 🔍 Realiza revisión exhaustiva evaluando:
   - Arquitectura y diseño
   - Manejo de errores
   - Seguridad (OWASP Top 10)
   - Performance
   - Calidad del código
   - Mantenibilidad
5. 📊 Genera reporte detallado
6. 📝 Actualiza Trello (si está configurado)

### Desarrollo de Tareas

Ejecuta tareas de desarrollo completas:

```bash
# Desarrollar una nueva funcionalidad
python main.py develop "Crear API REST para gestión de usuarios"

# Desarrollar basado en tarjeta de Trello
python main.py develop "Implementar autenticación" --trello-card ID_DE_TARJETA
```

El sistema:
1. 🎯 Analiza y planifica la tarea
2. 🔬 Investiga tecnologías y mejores prácticas
3. 💻 Implementa el código
4. 🔍 Revisa la calidad

## 🔧 Comando de Claude CLI

También puedes usar el comando de Claude CLI:

```bash
# Desde el directorio del proyecto
/code-review
```

Este comando ejecutará la revisión de código usando el sistema multi-agente.

## 📁 Estructura del Proyecto

```
claude-multiagent/
├── agents/
│   ├── __init__.py
│   ├── base_agent.py          # Clase base para agentes
│   ├── orchestrator_agent.py  # Orquestador principal
│   ├── planner_agent.py       # Agente de planificación
│   ├── researcher_agent.py    # Agente de investigación
│   ├── developer_agent.py     # Agente de desarrollo
│   └── reviewer_agent.py      # Agente de revisión
├── utils/
│   ├── __init__.py
│   ├── trello_client.py       # Cliente de Trello API
│   └── git_helper.py          # Utilidades de Git
├── .claude/
│   └── commands/
│       └── code-review.md     # Comando de Claude CLI
├── .env.example               # Ejemplo de configuración
├── .gitignore
├── main.py                    # Script principal
├── requirements.txt           # Dependencias
└── README.md                  # Esta documentación
```

## 🎯 Casos de Uso

### 1. Code Review antes de Commit
```bash
# Hacer cambios en tu código
git add .

# Revisar antes de commitear
python main.py code-review --staged-only
```

### 2. Code Review con Trello
```bash
# Obtén el ID de la tarjeta de Trello desde la URL
# https://trello.com/c/ABC123/nombre-tarjeta
# El ID es "ABC123"

python main.py code-review --trello-card ABC123
```

El sistema:
- ✅ Obtiene requisitos de la tarjeta
- 🔍 Verifica que el código cumpla los requisitos
- 📝 Agrega comentario con el reporte en Trello
- ➡️ Mueve la tarjeta según el veredicto:
  - **APPROVED** → Ready to Merge
  - **REJECTED** → Rework
  - **APPROVED WITH COMMENTS** → Se queda en la lista actual

### 3. Desarrollo de Nueva Funcionalidad
```bash
python main.py develop "Implementar sistema de caché Redis para sesiones de usuario con TTL configurable"
```

### 4. Investigación Técnica
```bash
python main.py develop "Investigar y recomendar framework para GraphQL API en Python"
```

## 🔍 Ejemplo de Reporte de Revisión

```
📋 REPORTE DE REVISIÓN DE CÓDIGO

1. EVALUACIÓN GENERAL
   ✅ APROBADO CON COMENTARIOS
   El código es funcional y sigue buenas prácticas, pero hay algunas mejoras recomendadas.

2. ANÁLISIS POR CATEGORÍA
   - Arquitectura y Diseño: ⭐⭐⭐⭐⭐
   - Manejo de Errores: ⭐⭐⭐⭐
   - Seguridad: ⭐⭐⭐⭐
   - Performance: ⭐⭐⭐⭐⭐
   - Calidad del Código: ⭐⭐⭐⭐⭐
   - Mantenibilidad: ⭐⭐⭐⭐

3. PROBLEMAS ENCONTRADOS
   🟡 ADVERTENCIA: Falta validación de input en función login()
   🔵 SUGERENCIA: Agregar logging para debugging
   🔵 SUGERENCIA: Considerar usar dataclasses para User model

4. RECOMENDACIONES
   - Agregar validación de parámetros con type hints y validadores
   - Implementar logging con diferentes niveles (INFO, WARNING, ERROR)
   - Agregar docstrings a todas las funciones públicas
```

## ⚙️ Configuración Avanzada

### Variables de Entorno

```env
# Claude API
ANTHROPIC_API_KEY=sk-ant-...
CLAUDE_MODEL=claude-sonnet-4-5-20250929
CLAUDE_MAX_TOKENS=4096
CLAUDE_TEMPERATURE=0.7

# Trello
TRELLO_API_KEY=...
TRELLO_API_TOKEN=...
TRELLO_BOARD_ID=...

# Nombres de listas de Trello (personalizables)
TRELLO_LIST_TODO=To Do
TRELLO_LIST_IN_PROGRESS=In Progress
TRELLO_LIST_CODE_REVIEW=Code Review
TRELLO_LIST_READY_TO_MERGE=Ready to Merge
TRELLO_LIST_REWORK=Rework
TRELLO_LIST_DONE=Done
```

## 🤝 Contribuir

Este es un proyecto de ejemplo. Puedes extenderlo:

- Agregar más agentes especializados
- Integrar con GitHub/GitLab
- Agregar más comandos de CLI
- Mejorar el parsing de respuestas
- Agregar tests unitarios

## 📝 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## 🆘 Soporte

Si encuentras problemas:

1. Verifica que todas las API keys estén configuradas correctamente
2. Asegúrate de tener cambios sin commitear para code-review
3. Verifica que el ID de Trello sea correcto
4. Revisa que tengas saldo en tu cuenta de Anthropic

## 🙏 Créditos

Basado en el ejemplo de multi-agente de `F:\Developer\DeveloperBoostIA\devboost\lesson-3\multi_agent.py`

Powered by:
- 🤖 Claude API (Anthropic)
- 📋 Trello API
- 🔧 Git
