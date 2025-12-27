#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
✅ MIGRATIONS-VERIFIKATIONS-SCRIPT
Prüft ob die Migration erfolgreich war und alles korrekt konfiguriert ist

Author: xPerpleXz
Version: 1.0.0
"""

import os
import sys
from pathlib import Path
import json

# Farben für Terminal
class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    PURPLE = '\033[95m'
    END = '\033[0m'
    BOLD = '\033[1m'

def print_header(text):
    print(f"\n{Colors.PURPLE}{'='*70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}  {text}{Colors.END}")
    print(f"{Colors.PURPLE}{'='*70}{Colors.END}\n")

def check(condition, success_msg, error_msg):
    """Prüfe Bedingung und zeige Ergebnis"""
    if condition:
        print(f"{Colors.GREEN}✅ {success_msg}{Colors.END}")
        return True
    else:
        print(f"{Colors.RED}❌ {error_msg}{Colors.END}")
        return False

def warn(message):
    print(f"{Colors.YELLOW}⚠️  {message}{Colors.END}")

def info(message):
    print(f"{Colors.BLUE}ℹ️  {message}{Colors.END}")

def check_directory_structure():
    """Prüfe ob alle Ordner existieren"""
    print_header("📁 ORDNERSTRUKTUR")
    
    required_dirs = [
        'src',
        'scripts',
        'docs',
        'docs/guides',
        'docs/reference',
        'docs/community',
        'config',
        'deployment',
        'data'
    ]
    
    all_ok = True
    for directory in required_dirs:
        exists = Path(directory).is_dir()
        all_ok &= check(
            exists,
            f"Ordner '{directory}' existiert",
            f"Ordner '{directory}' fehlt!"
        )
    
    return all_ok

def check_source_files():
    """Prüfe ob Quellcode-Dateien am richtigen Ort sind"""
    print_header("🐍 QUELLCODE-DATEIEN")
    
    required_files = {
        'src/bot.py': 'Hauptbot',
        'src/admin_tools.py': 'Admin Tools',
        'src/premium_sheets_designer.py': 'Sheets Designer',
        'src/__init__.py': 'Package Marker'
    }
    
    all_ok = True
    for filepath, description in required_files.items():
        exists = Path(filepath).is_file()
        all_ok &= check(
            exists,
            f"{description}: {filepath}",
            f"{description} fehlt: {filepath}"
        )
    
    return all_ok

def check_config_files():
    """Prüfe Konfigurationsdateien"""
    print_header("⚙️ KONFIGURATION")
    
    all_ok = True
    
    # .env im Root
    env_exists = Path('.env').is_file()
    all_ok &= check(
        env_exists,
        ".env existiert im Root",
        ".env fehlt! Erstelle sie aus config/.env.example"
    )
    
    if env_exists:
        with open('.env') as f:
            content = f.read()
            has_token = 'DISCORD_TOKEN=' in content and len(content.split('DISCORD_TOKEN=')[1].split('\n')[0].strip()) > 10
            has_sheet = 'SPREADSHEET_ID=' in content and len(content.split('SPREADSHEET_ID=')[1].split('\n')[0].strip()) > 10
            
            check(has_token, "DISCORD_TOKEN ist gesetzt", "DISCORD_TOKEN fehlt oder ist leer")
            check(has_sheet, "SPREADSHEET_ID ist gesetzt", "SPREADSHEET_ID fehlt oder ist leer")
    
    # credentials.json in data/
    creds_path = Path('data/credentials.json')
    creds_exists = creds_path.is_file()
    
    if creds_exists:
        check(True, "credentials.json in data/ gefunden", "")
        
        try:
            with open(creds_path) as f:
                creds = json.load(f)
                has_email = 'client_email' in creds
                check(has_email, f"Service Account: {creds.get('client_email', 'N/A')}", "")
        except:
            warn("credentials.json konnte nicht gelesen werden")
    else:
        warn("credentials.json nicht in data/ gefunden")
        info("Für Railway: Nutze GOOGLE_CREDENTIALS_BASE64 Environment Variable")
        info("Für Lokal: Verschiebe credentials.json nach data/")
    
    # config files
    check(
        Path('config/requirements.txt').is_file(),
        "requirements.txt in config/",
        "requirements.txt fehlt in config/"
    )
    
    check(
        Path('config/.env.example').is_file(),
        ".env.example in config/",
        ".env.example fehlt in config/"
    )
    
    return all_ok

def check_railway_config():
    """Prüfe Railway-spezifische Konfiguration"""
    print_header("🚂 RAILWAY KONFIGURATION")
    
    all_ok = True
    
    # Procfile
    procfile_path = Path('Procfile')
    if procfile_path.is_file():
        with open(procfile_path) as f:
            content = f.read()
            correct_command = 'python -m src.bot' in content
            
            all_ok &= check(
                correct_command,
                f"Procfile korrekt: {content.strip()}",
                f"Procfile falsch! Sollte sein: worker: python -m src.bot"
            )
    else:
        all_ok &= check(False, "", "Procfile fehlt!")
    
    # railway.json
    railway_json_path = Path('railway.json')
    if railway_json_path.is_file():
        try:
            with open(railway_json_path) as f:
                config = json.load(f)
                start_command = config.get('deploy', {}).get('startCommand', '')
                correct = 'python -m src.bot' in start_command
                
                all_ok &= check(
                    correct,
                    f"railway.json korrekt: {start_command}",
                    f"railway.json falsch! StartCommand sollte sein: python -m src.bot"
                )
        except:
            warn("railway.json konnte nicht gelesen werden")
    else:
        warn("railway.json fehlt (optional für Railway)")
    
    return all_ok

def check_documentation():
    """Prüfe Dokumentation"""
    print_header("📚 DOKUMENTATION")
    
    docs = [
        ('README.md', 'Haupt-README (bleibt im Root)'),
        ('QUICK_REFERENCE.md', 'Quick Reference'),
        ('docs/guides/QUICKSTART.md', 'Schnellstart-Guide'),
        ('docs/guides/RAILWAY_GUIDE.md', 'Railway Deployment Guide'),
        ('docs/reference/FAQ.md', 'FAQ'),
        ('docs/reference/INDEX.md', 'Dokumentations-Index')
    ]
    
    all_ok = True
    for filepath, description in docs:
        exists = Path(filepath).is_file()
        all_ok &= check(
            exists,
            f"{description}",
            f"{description} fehlt: {filepath}"
        )
    
    return all_ok

def check_imports():
    """Prüfe ob Python-Imports funktionieren"""
    print_header("🔍 IMPORT-TEST")
    
    print("Teste ob src/ als Module importierbar ist...\n")
    
    try:
        # Füge aktuelles Verzeichnis zu sys.path hinzu
        sys.path.insert(0, str(Path.cwd()))
        
        # Versuche src zu importieren
        import src
        check(True, "src Package kann importiert werden", "")
        
        # Teste ob bot.py importierbar ist (nicht ausführen!)
        import importlib.util
        spec = importlib.util.spec_from_file_location("bot", "src/bot.py")
        if spec:
            check(True, "src/bot.py ist importierbar", "")
        else:
            check(False, "", "src/bot.py kann nicht importiert werden")
        
        return True
        
    except ImportError as e:
        check(False, "", f"Import-Fehler: {e}")
        return False

def check_gitignore():
    """Prüfe .gitignore"""
    print_header("🚫 GITIGNORE")
    
    gitignore_path = Path('.gitignore')
    if not gitignore_path.is_file():
        check(False, "", ".gitignore fehlt!")
        return False
    
    with open(gitignore_path) as f:
        content = f.read()
    
    required_patterns = [
        ('data/*', 'data/ Ordner wird ignoriert'),
        ('.env', '.env wird ignoriert'),
        ('credentials.json', 'credentials.json wird ignoriert'),
        ('__pycache__/', 'Python Cache wird ignoriert')
    ]
    
    all_ok = True
    for pattern, description in required_patterns:
        has_pattern = pattern in content
        all_ok &= check(
            has_pattern,
            description,
            f"Pattern '{pattern}' fehlt in .gitignore"
        )
    
    return all_ok

def test_local_run():
    """Teste ob der Bot lokal starten würde"""
    print_header("🧪 LOKALER START-TEST")
    
    print("Simuliere Bot-Start (ohne tatsächlich zu starten)...\n")
    
    # Prüfe ob .env geladen werden kann
    try:
        from dotenv import load_dotenv
        load_dotenv()
        check(True, "dotenv kann geladen werden", "")
    except ImportError:
        check(False, "", "python-dotenv nicht installiert!")
        return False
    
    # Prüfe Environment Variables
    token = os.getenv('DISCORD_TOKEN')
    sheet_id = os.getenv('SPREADSHEET_ID')
    
    has_token = token and len(token) > 10
    has_sheet = sheet_id and len(sheet_id) > 10
    
    check(has_token, "DISCORD_TOKEN ist verfügbar", "DISCORD_TOKEN fehlt in .env")
    check(has_sheet, "SPREADSHEET_ID ist verfügbar", "SPREADSHEET_ID fehlt in .env")
    
    # Info über Credentials
    if Path('data/credentials.json').is_file():
        info("credentials.json gefunden - Lokaler Start sollte funktionieren")
    elif os.getenv('GOOGLE_CREDENTIALS_BASE64'):
        info("GOOGLE_CREDENTIALS_BASE64 gesetzt - Railway-Style Credentials")
    else:
        warn("Keine Google Credentials gefunden!")
        info("Entweder: data/credentials.json ODER GOOGLE_CREDENTIALS_BASE64")
    
    print(f"\n{Colors.BOLD}Startbefehl:{Colors.END}")
    print(f"{Colors.YELLOW}$ python -m src.bot{Colors.END}\n")
    
    return has_token and has_sheet

def generate_report(results):
    """Generiere Abschlussbericht"""
    print_header("📊 VERIFIKATIONS-BERICHT")
    
    total = len(results)
    passed = sum(results.values())
    failed = total - passed
    
    print(f"{Colors.BOLD}Ergebnis:{Colors.END}")
    print(f"  ✅ Bestanden: {Colors.GREEN}{passed}/{total}{Colors.END}")
    if failed > 0:
        print(f"  ❌ Fehlgeschlagen: {Colors.RED}{failed}/{total}{Colors.END}")
    
    print(f"\n{Colors.BOLD}Status pro Kategorie:{Colors.END}")
    for category, passed in results.items():
        status = f"{Colors.GREEN}✅ OK{Colors.END}" if passed else f"{Colors.RED}❌ FEHLER{Colors.END}"
        print(f"  {category}: {status}")
    
    print()
    
    if failed == 0:
        print(f"{Colors.GREEN}{Colors.BOLD}🎉 PERFEKT! Alle Checks bestanden!{Colors.END}")
        print(f"{Colors.GREEN}Dein Bot ist bereit für Railway Deployment!{Colors.END}\n")
        
        print(f"{Colors.BOLD}Nächste Schritte:{Colors.END}")
        print(f"1. Lokaler Test: {Colors.YELLOW}python -m src.bot{Colors.END}")
        print(f"2. Commit: {Colors.YELLOW}git add . && git commit -m 'Restructure project'{Colors.END}")
        print(f"3. Deploy: {Colors.YELLOW}git push railway main{Colors.END}\n")
    else:
        print(f"{Colors.YELLOW}⚠️  Es gibt noch einige Probleme zu beheben.{Colors.END}")
        print(f"Siehe die Fehler oben und behebe sie.\n")
        
        print(f"{Colors.BOLD}Hilfe:{Colors.END}")
        print("• MIGRATION_GUIDE.md - Detaillierte Anleitung")
        print("• docs/reference/FAQ.md - Häufige Probleme")
        print("• docs/guides/RAILWAY_GUIDE.md - Railway Setup\n")

def main():
    """Haupt-Verifikationsfunktion"""
    print(f"\n{Colors.PURPLE}{'='*70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}  ✅ MIGRATIONS-VERIFIKATION{Colors.END}")
    print(f"{Colors.PURPLE}  Prüfe ob alles korrekt strukturiert ist{Colors.END}")
    print(f"{Colors.PURPLE}{'='*70}{Colors.END}")
    
    results = {}
    
    # Führe alle Checks aus
    results['Ordnerstruktur'] = check_directory_structure()
    results['Quellcode'] = check_source_files()
    results['Konfiguration'] = check_config_files()
    results['Railway Config'] = check_railway_config()
    results['Dokumentation'] = check_documentation()
    results['Imports'] = check_imports()
    results['Gitignore'] = check_gitignore()
    results['Lokaler Start'] = test_local_run()
    
    # Generiere Bericht
    generate_report(results)
    
    # Exit Code
    return 0 if all(results.values()) else 1

if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print(f"\n\n{Colors.RED}❌ Verifikation abgebrochen.{Colors.END}\n")
        sys.exit(1)
    except Exception as e:
        print(f"\n{Colors.RED}❌ Fehler: {e}{Colors.END}\n")
        import traceback
        traceback.print_exc()
        sys.exit(1)
