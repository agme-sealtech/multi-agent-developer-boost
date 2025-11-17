# 🤖 Claude Multi-Agent System v4.0

Sistema de agentes especializados que ejecutan un **flujo completo y automático** para desarrollo de software: Planificación → Investigación → Desarrollo → Testing → Code Review → Git Commit & Push, con **retry automático** cuando el code review falla.

## ✨ Características Principales

### 🔄 Flujo Completo Automático
- **Siempre** ejecuta las 4 fases en orden
- **Orquestación inteligente** de agentes especializados
- **Retry automático** si el code review es REJECTED
- **Feedback continuo** entre iteraciones

### 🧪 Testing Automático (NUEVO v4.0!)
- **🔍 Detecta automáticamente** el tipo de proyecto (Python, Node.js, Java, Go)
- **📦 Instala dependencias** necesarias
- **🧪 Ejecuta tests automáticos** después de generar código
- **✅ Verifica que el código funciona** antes del code review
- **📊 Reporta resultados** al Reviewer para análisis completo
- Soporta: pytest, unittest, jest, mocha, JUnit, Go tests

### 🌿 Integración Git Completa (NUEVO v4.0!)
- **🌿 Crea branch automáticamente** al inicio (feature/fix/refactor)
- **📝 Conventional Commits** con formato estándar
- **🚀 Push automático** cuando el code review aprueba
- **📌 Referencias a tickets** de Trello en commits
- **✨ Listo para Pull Request** al terminar

### 🎯 Integración con Trello (MEJORADO v3.0!)
- Lee tareas directamente desde Trello
- **📝 Actualiza en CADA fase** con comentarios
- **🔄 Mueve tarjetas automáticamente** entre listas por fase
- Registra historial completo de iteraciones
- Visibilidad en tiempo real del progreso

### ✏️ Edición Inteligente de Archivos (v3.0)
- **Detecta archivos existentes** en el proyecto
- **Lee código actual** antes de modificar
- **Crea backups automáticos** antes de editar
- **Diferencia entre crear y editar** archivos
- Preserva código no relacionado

### 🔍 Code Review Exhaustivo
- Arquitectura y diseño
- Seguridad (OWASP Top 10)
- Performance y escalabilidad
- Calidad del código
- **Resultados de tests** (v4.0)
- Mejores prácticas

## 🎭 Los 5 Agentes

| Agente | Rol | Responsabilidad |
|--------|-----|-----------------|
| **Orchestrator** 🎼 | Coordinador | Gestiona el flujo completo y decide reintentos |
| **Alice** 🎯 | Planner | Analiza, planifica y descompone tareas |
| **Bob** 🔬 | Researcher | Investiga tecnologías y mejores prácticas |
| **Charlie** 💻 | Developer | Implementa código siguiendo estándares |
| **Diana** 🔍 | Reviewer | Revisa calidad, seguridad y performance |

## 🚀 Instalación Rápida

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Configurar API key
cp .env.example .env
# Edita .env y agrega ANTHROPIC_API_KEY

# 3. Verificar instalación
python test_setup.py

# 4. ¡Listo!
python main.py --help
```

## 📋 Uso

### Procesar Tarea de Trello

```bash
# Uso básico
python main.py --trello-card ABC123

# Con más reintentos
python main.py --trello-card ABC123 --max-retries 3
```

**El sistema automáticamente:**
1. ✅ Obtiene la tarea de Trello
2. ✅ Ejecuta: Planificación → Investigación → Desarrollo → Review
3. ✅ Si falla, **reintenta automáticamente**
4. ✅ Actualiza Trello con reporte completo
5. ✅ Mueve la tarjeta según resultado

### Tarea Personalizada (Sin Trello)

```bash
python main.py --task "Implementar autenticación JWT con refresh tokens"
```

## 🔄 Flujo Completo v4.0

```
🌿 CREAR BRANCH GIT
  ↓ (feature/TRELLO-123-descripcion)

Iteración 1:
  📋 Planificación
    ↓ (actualiza Trello)
  🔬 Investigación
    ↓ (actualiza Trello)
  💻 Desarrollo
    ↓ (crea/edita archivos con backups)
  🧪 TESTING AUTOMÁTICO (v4.0)
    ↓ (instala dependencias + ejecuta tests)
  🔍 Code Review
    ↓ (analiza código + resultados de tests)
    ❌ REJECTED
      ↓
Iteración 2 (con feedback):
  📋 Planificación (mejorada)
    ↓
  🔬 Investigación (enfocada)
    ↓
  💻 Desarrollo (corregido)
    ↓
  🧪 Tests
    ↓ (✅ PASAN)
  🔍 Code Review
    ↓
    ✅ APPROVED
      ↓
📦 CONVENTIONAL COMMIT
  ↓ (feat: descripción)
🚀 PUSH A ORIGIN
  ↓
🎉 ¡LISTO PARA PR!
```

**Nuevas validaciones:**
- **Tests deben pasar** antes de aprobar
- **Código debe funcionar** correctamente
- **Dependencias instalables** sin errores

## 📊 Ejemplo de Ejecución v4.0

```bash
$ python main.py --trello-card ABC123

🚀 Iniciando Procesamiento de Tarea de Trello
================================================================================
🔍 Conectando con Trello...
✅ Tarjeta cargada exitosamente

📋 Título: Implementar sistema de caché Redis
📝 Descripción: Crear sistema de caché con TTL configurable...
📍 Lista actual: In Progress
================================================================================

🎼 ORCHESTRATOR - Coordinación Multi-Agente
================================================================================
🎯 Proyecto: Implementar sistema de caché Redis
📊 Máximo de reintentos: 2
================================================================================

🌿 CREANDO BRANCH DE GIT
================================================================================
   📋 Branch: feature/ABC123-implementar-sistema-de-cache-redis
   ✅ Branch creado exitosamente
================================================================================

📋 FASE 1: PLANIFICACIÓN
────────────────────────────────────────────────────────────────────────────────
🤖 [Alice - PLANNER] - Planificando: Implementar sistema de caché Redis
💭 [Alice] Analizando requisitos de la tarea...

[Análisis detallado de Alice...]
   📝 Trello actualizado: 🎯 Planificación Completada

🔬 FASE 2: INVESTIGACIÓN
────────────────────────────────────────────────────────────────────────────────
🤖 [Bob - RESEARCHER] - Investigando: ...
💭 [Bob] Analizando requisitos técnicos...
🔧 [Bob] Buscando documentación...

[Investigación de Bob con comparación de opciones...]
   📝 Trello actualizado: 🔬 Investigación Completada

💻 FASE 3: DESARROLLO
────────────────────────────────────────────────────────────────────────────────
🤖 [Charlie - DEVELOPER] - Desarrollando: ...
💭 [Charlie] Diseñando arquitectura...
🔧 [Charlie] Implementando funcionalidad...

[Código generado por Charlie...]

✅ 3 archivo(s) procesado(s)
   ✨ Creado: src/cache.py
   ✏️  Editado: src/config.py
   ✨ Creado: tests/test_cache.py

🧪 EJECUTANDO TESTS AUTOMÁTICOS
================================================================================
   🔧 Detectando tipo de proyecto...
   📋 Tipo de proyecto: python
   📦 Package manager: pip
   🧪 Test framework: pytest

   📦 Instalando dependencias con: pip install -r requirements.txt
   ✅ Dependencias instaladas correctamente

   🧪 Ejecutando tests con: pytest
   ✅ TODOS LOS TESTS PASARON

   🔍 Ejecutando linter...
   📋 Linter completado
================================================================================
   📝 Trello actualizado: 💻 Desarrollo Completado

🔍 FASE 4: REVISIÓN DE CÓDIGO
────────────────────────────────────────────────────────────────────────────────
🤖 [Diana - REVIEWER] - Revisando: ...
💭 [Diana] Analizando arquitectura...
🔧 [Diana] Verificando seguridad...
🧪 [Diana] Revisando resultados de tests...

[Reporte de Diana incluyendo análisis de tests...]
   📝 Trello actualizado: 🔍 Code Review Completado

✅ FLUJO COMPLETADO EXITOSAMENTE EN ITERACIÓN 1
================================================================================

📦 CREANDO COMMIT Y HACIENDO PUSH
================================================================================
   📝 Mensaje de commit: feat: Implementar sistema de caché Redis
   📂 Agregando 3 archivo(s) al staging...
   💾 Creando commit...
   ✅ Commit creado exitosamente

   🚀 Haciendo push de la rama: feature/ABC123-implementar-sistema-de-cache-redis
   ✅ Push completado exitosamente

   🎉 Rama lista para pull request!
================================================================================

✨ RESUMEN FINAL DE EJECUCIÓN
================================================================================
🎯 Proyecto: Implementar sistema de caché Redis

📊 Ejecución Final (Iteración 1):
   ✅ Planificación: Completada
   ✅ Investigación: Completada
   ✅ Desarrollo: Código generado
   ✅ Revisión de Código: APPROVED

📈 Estadísticas:
   🔢 Total de iteraciones: 1
   🔄 Reintentos realizados: 0

🎉 ESTADO FINAL: PROYECTO APROBADO
✅ El código cumple con todos los estándares de calidad
================================================================================

📝 Actualizando Trello...
✅ Comentario agregado a la tarjeta
✅ Tarjeta movida a 'Ready to Merge'

✨ PROCESO COMPLETADO
================================================================================
✅ Éxito: True
🔢 Iteraciones: 1
📊 Veredicto: APPROVED
================================================================================
```

## 🔧 Configuración

### Archivo .env

```env
# REQUERIDO
ANTHROPIC_API_KEY=sk-ant-tu-api-key-aqui

# OPCIONAL - Para integración con Trello
TRELLO_API_KEY=tu_trello_api_key
TRELLO_API_TOKEN=tu_trello_token
TRELLO_BOARD_ID=tu_board_id

# Listas de Trello (personalizables)
TRELLO_LIST_READY_TO_MERGE=Ready to Merge
TRELLO_LIST_REWORK=Rework
TRELLO_LIST_DONE=Done

# Configuración de Claude (opcional)
CLAUDE_MODEL=claude-sonnet-4-5-20250929
CLAUDE_MAX_TOKENS=4096
CLAUDE_TEMPERATURE=0.7
```

### Obtener API Keys

#### Claude (Anthropic) - REQUERIDO
1. https://console.anthropic.com/
2. Crea cuenta → API Keys → Generate Key

#### Trello - OPCIONAL
1. **API Key**: https://trello.com/power-ups/admin
2. **Token**: https://trello.com/1/authorize?expiration=never&name=ClaudeMultiAgent&scope=read,write&response_type=token&key=TU_API_KEY
3. **Board ID**: Abre tu tablero → Agrega `.json` al final de la URL → Busca "id"

## 📚 Estructura del Proyecto

```
claude-multiagent/
├── agents/
│   ├── orchestrator_agent.py  # 🎼 Coordina flujo con retry logic
│   ├── planner_agent.py       # 🎯 Alice - Planificación
│   ├── researcher_agent.py    # 🔬 Bob - Investigación
│   ├── developer_agent.py     # 💻 Charlie - Desarrollo
│   └── reviewer_agent.py      # 🔍 Diana - Code Review
├── utils/
│   ├── trello_client.py       # Cliente de Trello API
│   └── git_helper.py          # Utilidades de Git
├── main.py                    # Script principal
├── test_setup.py              # Verificar configuración
├── .env.example               # Plantilla de configuración
├── README.md                  # Esta documentación
└── USAGE.md                   # Guía de uso detallada
```

## 🎯 Casos de Uso

### 1. Desarrollo de Nueva Funcionalidad

```bash
# Crear tarjeta en Trello con requisitos
# Ejecutar:
python main.py --trello-card ABC123

# El sistema:
# ✅ Planifica la arquitectura
# ✅ Investiga mejores prácticas
# ✅ Genera el código completo
# ✅ Revisa calidad y seguridad
# ✅ Actualiza Trello automáticamente
```

### 2. Code Review Automático

```bash
# Tienes cambios sin commitear
git add .

# Ejecutar con tarjeta de Trello
python main.py --trello-card XYZ789

# El sistema:
# ✅ Obtiene git diff
# ✅ Revisa contra requisitos
# ✅ Si falla, sugiere mejoras
# ✅ Reinicia hasta aprobar
```

### 3. Investigación y Recomendación

```bash
python main.py --task "Recomendar arquitectura para microservicios con Python"

# El sistema investiga y proporciona:
# ✅ Análisis de opciones
# ✅ Comparación de frameworks
# ✅ Recomendaciones fundamentadas
# ✅ Ejemplo de implementación
```

## 📊 Actualización de Trello

Cuando usas `--trello-card`, el sistema automáticamente:

### Agrega Comentario Detallado

- Número de iteraciones y reintentos
- Resumen de cada fase
- Reporte completo de code review
- Veredicto final

### Mueve la Tarjeta

| Veredicto | Acción |
|-----------|--------|
| ✅ APPROVED | → Ready to Merge |
| ❌ REJECTED | → Rework |
| ⚠️ APPROVED WITH COMMENTS | No se mueve |

## 🔍 Criterios de Code Review

Diana (Reviewer) evalúa:

1. **Arquitectura** (⭐⭐⭐⭐⭐)
   - Diseño y patrones
   - Separación de responsabilidades
   - Escalabilidad

2. **Seguridad** (⭐⭐⭐⭐⭐)
   - OWASP Top 10
   - Validación de inputs
   - Manejo de datos sensibles

3. **Performance** (⭐⭐⭐⭐⭐)
   - Complejidad algorítmica
   - Uso eficiente de recursos
   - Optimizaciones

4. **Calidad** (⭐⭐⭐⭐⭐)
   - Legibilidad
   - Documentación
   - Type hints
   - Convenciones

5. **Mantenibilidad** (⭐⭐⭐⭐⭐)
   - DRY principle
   - Modularidad
   - Testabilidad

## ❓ FAQ

**¿Cuánto tarda una ejecución?**
- 1 iteración: ~3-5 minutos
- Con 1 retry: ~6-10 minutos

**¿Qué pasa si agoto los reintentos?**
- El sistema muestra el último reporte
- Actualiza Trello con estado "Rework"
- Proporciona feedback para corrección manual

**¿Puedo usar sin Trello?**
- Sí! Usa `--task "tu descripción"`
- Funciona completamente offline

**¿El código generado es production-ready?**
- El sistema intenta generar código de alta calidad
- Siempre revisa y testea antes de producción
- Usa el code review como guía

## 🆕 Novedades v4.0

### 🧪 Testing Automático

El Developer ahora ejecuta automáticamente:

1. **Detección de Proyecto**: Identifica si es Python, Node.js, Java o Go
2. **Instalación**: Ejecuta `pip install`, `npm install`, etc.
3. **Tests**: Ejecuta `pytest`, `npm test`, `mvn test`, etc.
4. **Linting**: Ejecuta linter si está disponible

**Frameworks Soportados:**
- Python: pytest, unittest
- Node.js: jest, mocha, vitest
- Java: JUnit (Maven/Gradle)
- Go: go test

**Si los tests fallan:**
- El Reviewer recibe los errores
- El código es marcado como REJECTED
- El retry automático corrige los problemas

### 🌿 Workflow Git Completo

**Al inicio:**
```
🌿 Crea branch: feature/TRELLO-123-descripcion
```

**Tipos de branch por palabras clave:**
- `feature/` - Nueva funcionalidad
- `fix/` - Corrección de bugs
- `refactor/` - Refactorización
- `docs/` - Documentación

**Al aprobar:**
```
📦 Conventional Commit:
   feat: Implementar sistema de caché Redis

   Archivos modificados:
   - src/cache.py
   - src/config.py
   - tests/test_cache.py

   Refs: TRELLO-123

   🤖 Generated with Claude Multi-Agent System

🚀 Push automático a origin
```

**Formato Conventional Commits:**
- `feat:` - Nueva funcionalidad
- `fix:` - Corrección de bug
- `refactor:` - Refactorización
- `docs:` - Documentación
- `test:` - Tests
- `style:` - Formato

## 📖 Documentación Adicional

- **[FEATURES_V3.md](FEATURES_V3.md)**: ⭐ Funcionalidades v3.0 (tracking Trello + edición inteligente)
- **[USAGE.md](USAGE.md)**: Guía de uso detallada con ejemplos
- **[QUICK_START.md](QUICK_START.md)**: Setup rápido en 5 minutos
- **[CHANGELOG.md](CHANGELOG.md)**: Historial de cambios
- **[TEST_QUICK.md](TEST_QUICK.md)**: Tests rápidos de funcionalidad
- **[example_usage.py](example_usage.py)**: Ejemplos programáticos

## 🤝 Contribuir

Este proyecto es extensible. Puedes:
- Agregar nuevos agentes especializados
- Integrar con GitHub/GitLab
- Mejorar los prompts de los agentes
- Agregar más fases al flujo

## 📝 Licencia

MIT License - Libre para uso personal y comercial

## 🙏 Créditos

- Powered by Claude API (Anthropic)
- Integración con Trello API
- Inspirado en sistemas multi-agente colaborativos

---

**¿Listo para empezar?**

```bash
# Setup rápido
python test_setup.py

# Primera ejecución
python main.py --task "Tu primera tarea"

# ¡Disfruta del poder de los multi-agentes! 🚀
```
