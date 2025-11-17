#!/usr/bin/env python3
"""
Script de verificación de configuración
Verifica que todo esté correctamente configurado antes de usar el sistema
"""

import os
import sys
from pathlib import Path


def check_python_version():
    """Verifica la versión de Python"""
    print("🐍 Verificando versión de Python...")

    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"   ❌ Python {version.major}.{version.minor} es muy antiguo")
        print(f"   Se requiere Python 3.8 o superior")
        return False

    print(f"   ✅ Python {version.major}.{version.minor}.{version.micro}")
    return True


def check_dependencies():
    """Verifica que las dependencias estén instaladas"""
    print("\n📦 Verificando dependencias...")

    dependencies = {
        'anthropic': 'anthropic',
        'requests': 'requests',
        'dotenv': 'python-dotenv'
    }

    all_installed = True

    for module, package in dependencies.items():
        try:
            __import__(module)
            print(f"   ✅ {package}")
        except ImportError:
            print(f"   ❌ {package} no instalado")
            all_installed = False

    if not all_installed:
        print("\n   💡 Ejecuta: pip install -r requirements.txt")

    return all_installed


def check_env_file():
    """Verifica que el archivo .env exista"""
    print("\n⚙️  Verificando configuración...")

    if not Path('.env').exists():
        print("   ❌ Archivo .env no encontrado")
        print("   💡 Ejecuta: copy .env.example .env (Windows)")
        print("   💡 o: cp .env.example .env (Linux/Mac)")
        return False

    print("   ✅ Archivo .env encontrado")
    return True


def check_api_keys():
    """Verifica que las API keys estén configuradas"""
    from dotenv import load_dotenv
    load_dotenv()

    print("\n🔑 Verificando API keys...")

    anthropic_key = os.getenv('ANTHROPIC_API_KEY')

    if not anthropic_key:
        print("   ❌ ANTHROPIC_API_KEY no configurada")
        print("   💡 Edita .env y agrega tu API key de Claude")
        print("   💡 Obtén una en: https://console.anthropic.com/")
        return False

    if anthropic_key == 'your_anthropic_api_key_here':
        print("   ❌ ANTHROPIC_API_KEY no ha sido reemplazada")
        print("   💡 Edita .env y reemplaza con tu API key real")
        return False

    print(f"   ✅ ANTHROPIC_API_KEY configurada ({anthropic_key[:10]}...)")

    # Trello es opcional
    trello_key = os.getenv('TRELLO_API_KEY')
    if trello_key and trello_key != 'your_trello_api_key_here':
        print(f"   ✅ TRELLO_API_KEY configurada (opcional)")
    else:
        print(f"   ⚠️  TRELLO_API_KEY no configurada (opcional)")

    return True


def check_structure():
    """Verifica la estructura de directorios"""
    print("\n📁 Verificando estructura del proyecto...")

    required_dirs = ['agents', 'utils', '.claude']
    required_files = [
        'main.py',
        'requirements.txt',
        'agents/__init__.py',
        'agents/base_agent.py',
        'agents/orchestrator_agent.py',
        'utils/__init__.py',
        'utils/trello_client.py',
        'utils/git_helper.py'
    ]

    all_exists = True

    for dir_name in required_dirs:
        if Path(dir_name).is_dir():
            print(f"   ✅ {dir_name}/")
        else:
            print(f"   ❌ {dir_name}/ no encontrado")
            all_exists = False

    for file_name in required_files:
        if Path(file_name).is_file():
            print(f"   ✅ {file_name}")
        else:
            print(f"   ❌ {file_name} no encontrado")
            all_exists = False

    return all_exists


def test_api_connection():
    """Prueba la conexión con Claude API"""
    print("\n🔌 Probando conexión con Claude API...")

    try:
        from dotenv import load_dotenv
        load_dotenv()

        import anthropic

        api_key = os.getenv('ANTHROPIC_API_KEY')
        if not api_key or api_key == 'your_anthropic_api_key_here':
            print("   ⚠️  No se puede probar: API key no configurada")
            return False

        client = anthropic.Anthropic(api_key=api_key)

        # Hacer una llamada simple para verificar
        response = client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=50,
            messages=[
                {"role": "user", "content": "Responde solo con 'OK'"}
            ]
        )

        if response.content[0].text:
            print("   ✅ Conexión exitosa con Claude API")
            print(f"   📝 Respuesta: {response.content[0].text[:50]}")
            return True

    except anthropic.AuthenticationError:
        print("   ❌ Error de autenticación: API key inválida")
        print("   💡 Verifica tu ANTHROPIC_API_KEY en .env")
        return False
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
        return False


def main():
    """Ejecuta todas las verificaciones"""
    print("\n" + "="*60)
    print("🔍 VERIFICACIÓN DE CONFIGURACIÓN - CLAUDE MULTI-AGENT")
    print("="*60)

    checks = [
        ("Versión de Python", check_python_version),
        ("Dependencias", check_dependencies),
        ("Archivo .env", check_env_file),
        ("API Keys", check_api_keys),
        ("Estructura", check_structure),
    ]

    results = []

    for name, check_func in checks:
        result = check_func()
        results.append((name, result))

    # Test de conexión opcional (solo si todo lo demás está OK)
    if all(r[1] for r in results):
        result = test_api_connection()
        results.append(("Conexión API", result))

    # Resumen
    print("\n" + "="*60)
    print("📊 RESUMEN")
    print("="*60)

    all_passed = True
    for name, passed in results:
        status = "✅" if passed else "❌"
        print(f"{status} {name}")
        if not passed:
            all_passed = False

    print("\n" + "="*60)

    if all_passed:
        print("🎉 ¡TODO LISTO! El sistema está correctamente configurado.")
        print("\n💡 Próximos pasos:")
        print("   python main.py --help")
        print("   python main.py code-review")
        print("   python example_usage.py")
    else:
        print("⚠️  Hay problemas que necesitan ser corregidos.")
        print("\n💡 Revisa los errores arriba y:")
        print("   1. Instala dependencias: pip install -r requirements.txt")
        print("   2. Configura .env con tu ANTHROPIC_API_KEY")
        print("   3. Ejecuta este script nuevamente: python test_setup.py")

    print("="*60 + "\n")

    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
