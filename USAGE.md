# 📖 Guía de Uso - Claude Multi-Agent System v3.0

## 🎉 Novedades v3.0

- ✅ **Tracking de Trello por fase**: Actualiza Trello durante CADA fase, no solo al final
- ✅ **Edición inteligente de archivos**: Detecta archivos existentes, lee su contenido, y crea backups automáticos
- ✅ **Visibilidad en tiempo real**: Ve el progreso en Trello mientras se ejecuta
- ✅ **Sistema de backup**: Backups automáticos antes de editar cualquier archivo

## 🎯 Flujo Completo del Sistema

El sistema ejecuta **SIEMPRE** el flujo completo de 4 fases, orquestado automáticamente:

```
┌─────────────────────────────────────────────────────────────┐
│                    🎼 ORCHESTRATOR                          │
│                   (Coordina todo el flujo)                  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────────┐
        │  📋 FASE 1: PLANIFICACIÓN               │
        │  Agent: Alice (Planner)                 │
        │  • Analiza alcance del proyecto        │
        │  • Identifica componentes clave         │
        │  • Detecta dependencias                 │
        │  • Identifica riesgos                   │
        └─────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────────┐
        │  🔬 FASE 2: INVESTIGACIÓN               │
        │  Agent: Bob (Researcher)                │
        │  • Investiga librerías y frameworks     │
        │  • Compara opciones técnicas            │
        │  • Proporciona recomendaciones          │
        │  • Analiza mejores prácticas            │
        └─────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────────┐
        │  💻 FASE 3: DESARROLLO                  │
        │  Agent: Charlie (Developer)             │
        │  • Escanea archivos existentes (v3.0)   │
        │  • Lee código actual (v3.0)             │
        │  • Crea backups automáticos (v3.0)      │
        │  • Implementa código completo           │
        │  • Sigue mejores prácticas              │
        │  • Documenta el código                  │
        │  • Maneja errores apropiadamente        │
        │  📝 Actualiza Trello (v3.0)             │
        └─────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────────┐
        │  🔍 FASE 4: CODE REVIEW                 │
        │  Agent: Diana (Reviewer)                │
        │  • Evalúa arquitectura                  │
        │  • Revisa seguridad (OWASP)             │
        │  • Analiza performance                  │
        │  • Verifica calidad del código          │
        └─────────────────────────────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │ ¿APROBADO?      │
                    └─────────────────┘
                      │            │
                ✅ SÍ          ❌ NO
                      │            │
                      ▼            ▼
                 FIN ÉXITO   🔄 RETRY
                                  │
                                  └──────┐
                                         │
                    (Vuelve a FASE 1 con feedback)
```

## 🔄 Sistema de Retry Automático

Si el code review es **RECHAZADO**, el sistema automáticamente:

1. ⚠️ Captura el feedback del code review
2. 📝 Agrega el feedback al contexto
3. 🔄 Reinicia TODO el flujo desde la Fase 1
4. 🎯 Los agentes usan el feedback para mejorar
5. 🔁 Repite hasta aprobar o alcanzar el máximo de reintentos

**Máximo de reintentos por defecto: 2** (configurable)

## 🚀 Uso Básico

### Opción 1: Con Tarjeta de Trello (Recomendado)

```bash
python main.py --trello-card ABC123
```

**¿Qué sucede?**
1. ✅ Obtiene la tarea de Trello
2. ✅ Ejecuta las 4 fases del flujo
3. ✅ Si falla, reintenta automáticamente
4. ✅ Actualiza Trello con el reporte
5. ✅ Mueve la tarjeta según el resultado:
   - `APPROVED` → Ready to Merge
   - `REJECTED` → Rework
   - `APPROVED_WITH_COMMENTS` → Se queda en la lista actual

### Opción 2: Tarea Personalizada (Sin Trello)

```bash
python main.py --task "Implementar autenticación JWT con refresh tokens"
```

**¿Qué sucede?**
1. ✅ Ejecuta las 4 fases del flujo
2. ✅ Si falla, reintenta automáticamente
3. ✅ Muestra reporte completo en consola

## ⚙️ Opciones Avanzadas

### Configurar Reintentos

```bash
# Permitir hasta 3 reintentos
python main.py --trello-card ABC123 --max-retries 3

# Sin reintentos (solo 1 intento)
python main.py --trello-card ABC123 --max-retries 0
```

### Especificar Repositorio

```bash
python main.py --trello-card ABC123 --repo /path/to/repo
```

## 📊 Ejemplos de Salida

### Ejecución Exitosa (1 iteración)

```
🎼 ORCHESTRATOR - Coordinación Multi-Agente
================================================================================
🎯 Proyecto: Implementar sistema de caché
📊 Máximo de reintentos: 2
================================================================================

📋 FASE 1: PLANIFICACIÓN
...

🔬 FASE 2: INVESTIGACIÓN
...

💻 FASE 3: DESARROLLO
...

🔍 FASE 4: REVISIÓN DE CÓDIGO
...

✅ FLUJO COMPLETADO EXITOSAMENTE EN ITERACIÓN 1

✨ RESUMEN FINAL DE EJECUCIÓN
================================================================================
🎯 Proyecto: Implementar sistema de caché

📊 Ejecución Final (Iteración 1):
   ✅ Planificación: Completada
   ✅ Investigación: Completada
   ✅ Desarrollo: Código generado
   ✅ Revisión de Código: APPROVED

🎉 ESTADO FINAL: PROYECTO APROBADO
✅ El código cumple con todos los estándares de calidad
```

### Ejecución con Retry

```
🎼 ORCHESTRATOR - Coordinación Multi-Agente
================================================================================

... (Primera iteración) ...

❌ Code Review RECHAZADO - Se requieren cambios
🔄 Preparando reintento 1/2...

################################################################################
🔄 REINTENTO 1/2
################################################################################
⚠️  El code review previo fue RECHAZADO. Reiniciando el flujo...
################################################################################

... (Segunda iteración con feedback) ...

✅ FLUJO COMPLETADO EXITOSAMENTE EN ITERACIÓN 2

✨ RESUMEN FINAL DE EJECUCIÓN
================================================================================

📊 Historial de Iteraciones:
   Iteración 1: ❌ REJECTED
   Iteración 2: ✅ APPROVED

📈 Estadísticas:
   🔢 Total de iteraciones: 2
   🔄 Reintentos realizados: 1

🎉 ESTADO FINAL: PROYECTO APROBADO
```

## 📝 Actualización de Trello (MEJORADO v3.0!)

Cuando usas `--trello-card`, el sistema automáticamente:

### ⭐ NUEVO v3.0: Actualización por Fase

El sistema ahora actualiza Trello **durante CADA FASE**, no solo al final:

**Fase 1 - Planificación:**
```markdown
### 🎯 Planificación Completada

Subtareas identificadas: 4

Iteración: 1

---
*Actualizado automáticamente por Claude Multi-Agent*
```
→ Mueve tarjeta a lista "Planning" (si está configurada)

**Fase 2 - Investigación:**
```markdown
### 🔬 Investigación Completada

Tecnologías analizadas: Redis, Memcached, In-Memory Cache

Iteración: 1

---
*Actualizado automáticamente por Claude Multi-Agent*
```
→ Mueve tarjeta a lista "Research"

**Fase 3 - Desarrollo:**
```markdown
### 💻 Desarrollo Completado

**Archivos generados:** 3
- ✨ Creado: `src/cache.py`
- ✏️ Editado: `src/config.py`
- ✨ Creado: `tests/test_cache.py`

Iteración: 1

---
*Actualizado automáticamente por Claude Multi-Agent*
```
→ Mueve tarjeta a lista "Development"

**Fase 4 - Code Review:**
```markdown
### 🔍 Code Review Completado

**Veredicto:** ✅ APPROVED

Iteración: 1

---
*Actualizado automáticamente por Claude Multi-Agent*
```
→ Mueve tarjeta a lista "Code Review"

### 1. Agrega un Comentario Final

```markdown
## 🤖 Multi-Agent System - Reporte de Ejecución

**Iteraciones totales:** 2
**Reintentos:** 1
**Veredicto final:** APPROVED

---

### 📋 Fase de Planificación
Completada por Alice (Planner)

### 🔬 Fase de Investigación
Completada por Bob (Researcher)

### 💻 Fase de Desarrollo
Completada por Charlie (Developer)

### 🔍 Fase de Code Review
[Reporte detallado del code review...]

---

*Generado automáticamente por Claude Multi-Agent System*
```

### 2. Mueve la Tarjeta

| Veredicto | Lista Destino |
|-----------|---------------|
| ✅ APPROVED | Ready to Merge |
| ❌ REJECTED | Rework |
| ⚠️ APPROVED_WITH_COMMENTS | No se mueve |

## 🎓 Casos de Uso

### Caso 1: Nueva Funcionalidad desde Cero

```bash
# Tarjeta de Trello: "Implementar sistema de notificaciones"
python main.py --trello-card XYZ789

# El sistema:
# 1. Planifica la arquitectura
# 2. Investiga librerías de notificaciones
# 3. Genera el código completo
# 4. Revisa seguridad y calidad
# 5. Actualiza Trello con el resultado
```

### Caso 2: Code Review de Cambios Existentes

```bash
# Tienes cambios en git sin commitear
git add src/auth.py

# Tarjeta de Trello: "Mejorar autenticación"
python main.py --trello-card ABC123

# El sistema:
# 1. Obtiene los cambios de git diff
# 2. Analiza los cambios vs requisitos
# 3. Ejecuta code review exhaustivo
# 4. Si falla, sugiere mejoras y reintenta
```

### Caso 3: Tarea Rápida Sin Trello

```bash
python main.py --task "Agregar validación de email en formulario de registro"

# El sistema ejecuta el flujo completo sin actualizar Trello
```

## 🔧 Configuración

### Variables de Entorno (.env)

```env
# Requerido
ANTHROPIC_API_KEY=sk-ant-tu-api-key

# Opcional (para integración con Trello)
TRELLO_API_KEY=tu-api-key
TRELLO_API_TOKEN=tu-token
TRELLO_BOARD_ID=tu-board-id

# Listas de Trello por fase (NUEVO v3.0 - OPCIONAL)
TRELLO_LIST_PLANNING=Planning
TRELLO_LIST_RESEARCH=Research
TRELLO_LIST_DEVELOPMENT=Development
TRELLO_LIST_REVIEW=Code Review

# Listas finales (personalizables)
TRELLO_LIST_READY_TO_MERGE=Ready to Merge
TRELLO_LIST_REWORK=Rework
TRELLO_LIST_DONE=Done

# Configuración de Claude (opcional)
CLAUDE_MODEL=claude-sonnet-4-5-20250929
CLAUDE_MAX_TOKENS=4096
CLAUDE_TEMPERATURE=0.7
```

**Nota v3.0:** Si no configuras las listas por fase (Planning, Research, etc.), el sistema **seguirá agregando comentarios** pero no moverá las tarjetas hasta el final.

## ❓ Preguntas Frecuentes

### ¿Puedo saltar alguna fase?

No. El sistema siempre ejecuta las 4 fases en orden. Esto garantiza:
- Planificación adecuada
- Investigación técnica sólida
- Código bien implementado
- Calidad verificada

### ¿Qué pasa si alcanzo el máximo de reintentos?

El sistema:
1. Finaliza con el último resultado
2. Muestra el reporte completo
3. Actualiza Trello como "Rework" si está REJECTED
4. Te proporciona el feedback para que corrijas manualmente

### ¿Cuánto tarda cada fase?

Tiempos aproximados (depende de la complejidad):
- Planificación: 30-60 segundos
- Investigación: 30-60 segundos
- Desarrollo: 60-120 segundos
- Code Review: 30-60 segundos

**Total por iteración: 2.5-5 minutos**

### ¿Puedo ver el progreso en tiempo real?

Sí, el sistema imprime mensajes detallados de cada fase:
- 💭 Pensamiento del agente
- 🔧 Acciones que está tomando
- ✅ Resultados de cada paso

## 💡 Tips y Mejores Prácticas

### 1. Descripciones Claras en Trello

```markdown
# Buena descripción en Trello
Implementar autenticación JWT

Requisitos:
- Login con email/password
- Generar access token (15 min) y refresh token (7 días)
- Endpoint para refresh
- Middleware de validación
- Manejo de tokens expirados

Criterios de aceptación:
- Tests unitarios
- Documentación de API
- Manejo de errores
```

### 2. Usar Git Diff para Context

Si ya tienes código escrito, agrégalo al staging antes de ejecutar:

```bash
git add .
python main.py --trello-card ABC123
```

El sistema usará el diff como contexto adicional.

### 3. Ajustar Reintentos según Complejidad

- Tareas simples: `--max-retries 1`
- Tareas medias: `--max-retries 2` (default)
- Tareas complejas: `--max-retries 3`

---

**¿Necesitas ayuda?** Consulta el [README.md](README.md) principal o ejecuta:

```bash
python main.py --help
```
