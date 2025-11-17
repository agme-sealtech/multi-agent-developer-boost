# Code Review Local con Multi-Agente

Ejecutar revisión de código usando el sistema multi-agente de Claude.

## Proceso

1. **Obtener cambios locales**: Usar `git diff` para obtener los cambios en el repositorio local
2. **Análisis del código**: Revisar el diff identificando:
   - Malas prácticas de programación
   - Problemas de performance potenciales
   - Aspectos de seguridad (OWASP Top 10)
   - Violaciones de principios SOLID
   - Code smells
   - Falta de documentación

3. **Evaluación de requisitos**: Si hay una tarjeta de Trello asociada, verificar que el código cumpla con los requisitos

4. **Generar reporte**: Crear un reporte detallado que incluya:
   - Evaluación general (APROBADO / APROBADO CON COMENTARIOS / RECHAZADO)
   - Problemas encontrados clasificados por severidad:
     - 🔴 CRÍTICO: Debe corregirse
     - 🟡 ADVERTENCIA: Debería corregirse
     - 🔵 SUGERENCIA: Mejora opcional
   - Recomendaciones específicas
   - Código mejorado cuando sea aplicable

5. **Puntuación por categorías** (⭐⭐⭐⭐⭐):
   - Arquitectura y Diseño
   - Manejo de Errores
   - Seguridad
   - Performance
   - Calidad del Código
   - Mantenibilidad

## Instrucciones

Ejecuta el sistema multi-agente con los siguientes agentes:

- **Planner (Alice)**: Analiza el scope de los cambios y crea un plan de revisión
- **Researcher (Bob)**: Investiga mejores prácticas relacionadas con los cambios
- **Developer (Charlie)**: Evalúa la implementación técnica (si es necesario)
- **Reviewer (Diana)**: Realiza la revisión exhaustiva de código

El proceso debe ser completamente local, usando `git diff` para obtener los cambios y proporcionando un reporte detallado al final.
