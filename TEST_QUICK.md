# 🧪 Test Rápido - Verificar Funcionalidad

## ✅ Verificar que el Developer Genera Archivos

### Test 1: Generación Simple

```bash
python main.py --task "Crear un archivo hello.py con una función que imprima 'Hello World'"
```

**Resultado esperado:**
```
💻 FASE 3: DESARROLLO
...
   ✅ Creado: hello.py

🔍 FASE 4: CODE REVIEW
🔧 [Diana] Leyendo 1 archivo(s) creado(s)...

📁 ARCHIVOS IMPLEMENTADOS (1 archivos):

**Archivo: `hello.py`**
```

**Verificar:**
```bash
# Debe existir el archivo
ls hello.py

# Ver contenido
cat hello.py
```

### Test 2: Múltiples Archivos

```bash
python main.py --task "Crear un módulo de calculadora con: calc.py (funciones básicas), __init__.py, y tests.py"
```

**Resultado esperado:**
```
💻 FASE 3: DESARROLLO
...
   ✅ Creado: calc.py
   ✅ Creado: __init__.py
   ✅ Creado: tests.py

🔍 FASE 4: CODE REVIEW
🔧 [Diana] Leyendo 3 archivo(s) creado(s)...
```

**Verificar:**
```bash
ls calc.py __init__.py tests.py
```

### Test 3: Con Subdirectorios

```bash
python main.py --task "Crear estructura src/utils/helpers.py con función de validación de email"
```

**Resultado esperado:**
```
💻 FASE 3: DESARROLLO
...
   ✅ Creado: src/utils/helpers.py

# El directorio src/utils/ se crea automáticamente
```

**Verificar:**
```bash
ls -la src/utils/helpers.py
```

## ✅ Verificar Ctrl+C

### Test 4: Cancelación

```bash
python main.py --task "Crear un proyecto completo de API REST"

# Espera a que empiece la fase de desarrollo
# Presiona Ctrl+C

^C
```

**Resultado esperado:**
```
================================================================================
⚠️  EJECUCIÓN INTERRUMPIDA POR EL USUARIO
================================================================================

🛑 El proceso fue cancelado con Ctrl+C
💡 Puedes reanudar la tarea más tarde ejecutando el comando nuevamente
```

**Verificar:**
- No debe mostrar traceback de Python
- Debe salir limpiamente
- Puede ejecutarse de nuevo sin problemas

## ✅ Verificar Integración con Trello

### Test 5: Flujo Completo con Trello

```bash
# Primero crea una tarjeta de prueba en Trello con:
# Título: "Test: Crear logger simple"
# Descripción: "Crear archivo logger.py con función básica de logging"

python main.py --trello-card ID_DE_TU_TARJETA
```

**Resultado esperado:**
```
🚀 Iniciando Procesamiento de Tarea de Trello
...
✅ Tarjeta cargada exitosamente

📋 Título: Test: Crear logger simple
...

💻 FASE 3: DESARROLLO
   ✅ Creado: logger.py

🔍 FASE 4: CODE REVIEW
🔧 [Diana] Leyendo 1 archivo(s) creado(s)...
...
✅ FLUJO COMPLETADO EXITOSAMENTE

📝 Actualizando Trello...
✅ Comentario agregado a la tarjeta
✅ Tarjeta movida a 'Ready to Merge'
```

**Verificar:**
- Archivo `logger.py` existe
- Comentario aparece en Trello
- Tarjeta se movió de lista

## ✅ Verificar Retry con Código Real

### Test 6: Retry Loop

Crea un archivo de configuración para simular un rechazo:

```bash
# Este test simula un código que será rechazado inicialmente
python main.py --task "Crear api.py sin manejo de errores ni validación (intencionalmente malo)"
```

**Resultado esperado:**
```
Iteración 1:
   💻 Creado: api.py
   🔍 Code Review: ❌ REJECTED
   Problemas: Falta manejo de errores...

🔄 REINTENTO 1/2
⚠️  El code review previo fue RECHAZADO. Reiniciando el flujo...

Iteración 2:
   💻 Creado: api.py (sobrescrito con mejoras)
   🔍 Code Review: ✅ APPROVED
```

**Verificar:**
- El archivo `api.py` final tiene manejo de errores
- Se ejecutaron 2 iteraciones
- El archivo fue sobrescrito con la versión mejorada

## 🐛 Troubleshooting

### Problema: No se crean archivos

**Síntomas:**
```
⚠️  No se pudieron extraer archivos. El código se retorna como texto.
```

**Solución:**
- El Developer no usó el formato correcto
- Revisa que el prompt incluye instrucciones de formato
- Puede ser que Claude generó texto sin el formato de archivo

**Workaround:**
- Ejecuta de nuevo (a veces Claude mejora)
- Intenta una tarea más específica

### Problema: Reviewer dice "no implementado"

**Síntomas:**
```
⚠️ ADVERTENCIA: No se encontró código implementado para revisar.
```

**Causas posibles:**
1. Los archivos no se crearon (ver problema anterior)
2. Error de permisos al leer archivos
3. Ruta del repo incorrecta

**Solución:**
```bash
# Verificar que los archivos existen
ls -la

# Verificar permisos
chmod 644 archivo.py
```

### Problema: Ctrl+C no funciona

**Solución:**
- En Windows, usa Ctrl+C o Ctrl+Break
- En algunos terminals, usa Ctrl+D
- Como último recurso, cierra el terminal

### Problema: Archivos en directorio incorrecto

**Causa:**
- El `repo_path` en el contexto puede ser incorrecto

**Solución:**
```bash
# Especificar repo explícitamente
python main.py --task "..." --repo /ruta/correcta
```

## ✅ Checklist de Funcionalidad

Marca los que funcionan:

- [ ] Developer crea archivos reales
- [ ] Reviewer lee archivos creados
- [ ] Ctrl+C cancela limpiamente
- [ ] Retry sobrescribe archivos con mejoras
- [ ] Integración con Trello funciona
- [ ] Se crean subdirectorios automáticamente
- [ ] Múltiples archivos se crean correctamente
- [ ] Archivos tienen encoding UTF-8

## 📊 Test de Performance

### Tiempos Esperados

| Fase | Tiempo Estimado |
|------|-----------------|
| Planificación | 30-60 seg |
| Investigación | 30-60 seg |
| Desarrollo | 60-120 seg |
| Code Review | 30-60 seg |
| **Total (1 iter)** | **2.5-5 min** |

### Con Retry

| Iteraciones | Tiempo Total |
|-------------|--------------|
| 1 (sin retry) | 2.5-5 min |
| 2 (1 retry) | 5-10 min |
| 3 (2 retries) | 7.5-15 min |

---

**¿Todo funciona?** 🎉

Si todos los tests pasan, el sistema está funcionando correctamente!

**¿Algo no funciona?** 🐛

1. Revisa el Troubleshooting arriba
2. Ejecuta `python test_setup.py` para verificar configuración
3. Revisa los logs en consola para mensajes de error
