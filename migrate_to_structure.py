#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔄 AUTOMATISCHES MIGRATIONS-SKRIPT
Organisiert das Discord Bot Projekt in eine professionelle Ordnerstruktur

Author: xPerpleXz
Version: 1.0.0
"""

import os
import shutil
from pathlib import Path
import sys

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
    """Formatierter Header"""
    print(f"\n{Colors.PURPLE}{'='*70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}  {text}{Colors.END}")
    print(f"{Colors.PURPLE}{'='*70}{Colors.END}\n")

def print_success(text):
    print(f"{Colors.GREEN}✅ {text}{Colors.END}")

def print_warning(text):
    print(f"{Colors.YELLOW}⚠️  {text}{Colors.END}")

def print_error(text):
    print(f"{Colors.RED}❌ {text}{Colors.END}")

def print_info(text):
    print(f"{Colors.BLUE}ℹ️  {text}{Colors.END}")

# Ordnerstruktur Definition
STRUCTURE = {
    'src': {
        'files': [
            'bot.py',
            'admin_tools.py',
            'premium_sheets_designer.py'
        ]
    },
    'scripts': {
        'files': [
            'setup.py',
            'convert_credentials.py',
            'railway_base64_patch.py'
        ]
    },
    'docs': {
        'subdirs': {
            'guides': {
                'files': [
                    'QUICKSTART.md',
                    'RAILWAY_GUIDE.md',
                    'DOCKER_GUIDE.md',
                    'Update guide v2.1.md'
                ]
            },
            'reference': {
                'files': [
                    'FAQ.md',
                    'INDEX.md',
                    'Changelog.md'
                ]
            },
            'community': {
                'files': [
                    'CONTRIBUTING.md',
                    'CODE_OF_CONDUCT.md'
                ]
            }
        }
    },
    'config': {
        'files': [
            '.env.example',
            'requirements.txt',
            'runtime.txt'
        ]
    },
    'deployment': {
        'files': [
            'Dockerfile',
            'docker-compose.yml',
            'Procfile',
            'railway.json'
        ]
    },
    'data': {
        'files': []  # Wird für credentials.json etc. genutzt
    }
}

# Dateien die im Root bleiben
ROOT_FILES = [
    'README.md',
    'LICENSE',
    '.gitignore'
]

def create_directory_structure():
    """Erstelle die Ordnerstruktur"""
    print_header("📁 ERSTELLE ORDNERSTRUKTUR")
    
    def create_dirs(base_path, structure):
        for folder, content in structure.items():
            folder_path = base_path / folder
            folder_path.mkdir(exist_ok=True)
            print_success(f"Ordner erstellt: {folder_path}")
            
            # .gitkeep für leere Ordner
            if 'files' in content and not content['files']:
                (folder_path / '.gitkeep').touch()
                print_info(f"  .gitkeep erstellt in {folder}")
            
            # Rekursiv für Unterordner
            if 'subdirs' in content:
                create_dirs(folder_path, content['subdirs'])
    
    create_dirs(Path('.'), STRUCTURE)
    print_success("Ordnerstruktur erstellt!\n")

def move_files():
    """Verschiebe Dateien in die neue Struktur"""
    print_header("🚚 VERSCHIEBE DATEIEN")
    
    moved_count = 0
    skipped_count = 0
    
    def move_files_recursive(base_path, structure):
        nonlocal moved_count, skipped_count
        
        for folder, content in structure.items():
            if 'files' in content:
                for filename in content['files']:
                    source = Path(filename)
                    if source.exists() and source.is_file():
                        destination = base_path / folder / filename
                        
                        # Erstelle Zielordner falls nötig
                        destination.parent.mkdir(parents=True, exist_ok=True)
                        
                        try:
                            shutil.move(str(source), str(destination))
                            print_success(f"{filename} → {destination}")
                            moved_count += 1
                        except Exception as e:
                            print_error(f"Fehler beim Verschieben von {filename}: {e}")
                    else:
                        print_warning(f"Übersprungen (nicht gefunden): {filename}")
                        skipped_count += 1
            
            if 'subdirs' in content:
                move_files_recursive(base_path / folder, content['subdirs'])
    
    move_files_recursive(Path('.'), STRUCTURE)
    
    print(f"\n{Colors.BOLD}Zusammenfassung:{Colors.END}")
    print_success(f"Verschoben: {moved_count} Dateien")
    if skipped_count > 0:
        print_warning(f"Übersprungen: {skipped_count} Dateien\n")

def create_init_files():
    """Erstelle __init__.py für Python Package"""
    print_header("🐍 ERSTELLE PYTHON PACKAGES")
    
    # src/__init__.py
    src_init = Path('src/__init__.py')
    src_init.write_text('''"""
Discord Log Bot - Metallic Purple Edition
Main bot package
"""

__version__ = "2.1.0"
__author__ = "xPerpleXz"
''')
    print_success("src/__init__.py erstellt")
    
    print()

def update_gitignore():
    """Aktualisiere .gitignore"""
    print_header("📝 AKTUALISIERE .GITIGNORE")
    
    gitignore_content = '''# Sensible Daten - NIEMALS committen!
.env
config.json
data/credentials.json
data/*.json
*.json
!deployment/*.json
!package.json

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
venv/
env/
ENV/

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~
.DS_Store

# Logs
*.log
logs/

# Testing
.pytest_cache/
.coverage
htmlcov/

# Temporary files
*.tmp
*.bak
*.cache

# Backups
backup_*.csv
credentials_base64.txt

# Data directory (außer .gitkeep)
data/*
!data/.gitkeep
'''
    
    Path('.gitignore').write_text(gitignore_content)
    print_success(".gitignore aktualisiert\n")

def create_new_procfile():
    """Erstelle neues Procfile für Railway"""
    print_header("🚂 AKTUALISIERE RAILWAY CONFIG")
    
    procfile_content = "worker: python -m src.bot\n"
    Path('deployment/Procfile').write_text(procfile_content)
    print_success("deployment/Procfile aktualisiert (python -m src.bot)")
    
    # Auch ein Procfile im Root für Kompatibilität
    Path('Procfile').write_text(procfile_content)
    print_success("Procfile im Root erstellt\n")

def create_new_railway_json():
    """Aktualisiere railway.json"""
    railway_json = '''{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "python -m src.bot",
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
'''
    
    Path('deployment/railway.json').write_text(railway_json)
    print_success("deployment/railway.json aktualisiert")
    
    # Auch im Root
    Path('railway.json').write_text(railway_json)
    print_success("railway.json im Root aktualisiert\n")

def create_readme_in_dirs():
    """Erstelle README in wichtigen Ordnern"""
    print_header("📖 ERSTELLE ORDNER-READMES")
    
    readmes = {
        'src/README.md': '''# 📦 Source Code

Haupt-Quellcode des Discord Log Bots.

## Dateien

- `bot.py` - Hauptbot mit allen Commands und Features
- `admin_tools.py` - CLI Admin Tools für Statistiken & Management
- `premium_sheets_designer.py` - Google Sheets Designer für Premium-Design

## Verwendung

```bash
# Bot starten
python -m src.bot

# Admin Tools
python -m src.admin_tools

# Sheets Designer
python -m src.premium_sheets_designer
```
''',
        'scripts/README.md': '''# 🛠️ Scripts

Hilfsskripte für Setup und Deployment.

## Verfügbare Scripts

- `setup.py` - Interaktiver Setup-Assistent
- `convert_credentials.py` - Konvertiert credentials.json zu Base64
- `railway_base64_patch.py` - Zeigt Patches für Railway

## Verwendung

```bash
python scripts/setup.py
python scripts/convert_credentials.py
```
''',
        'data/README.md': '''# 🔒 Data Directory

**WICHTIG:** Dieser Ordner ist in .gitignore!

## Verwendung

Lege hier sensitive Dateien ab:
- `credentials.json` - Google Service Account Credentials
- `config.json` - Runtime Config (wird automatisch erstellt)

**NIEMALS diese Dateien zu Git hinzufügen!**
'''
    }
    
    for path, content in readmes.items():
        Path(path).write_text(content)
        print_success(f"{path} erstellt")
    
    print()

def create_quick_reference():
    """Erstelle Quick Reference im Root"""
    print_header("📋 ERSTELLE QUICK REFERENCE")
    
    quick_ref = '''# 🚀 Quick Reference

**Neu hier? Lies zuerst:** [docs/guides/QUICKSTART.md](docs/guides/QUICKSTART.md)

## 🎯 Wichtigste Commands

```bash
# Bot starten (lokal)
python -m src.bot

# Railway deployment
railway up

# Admin Tools
python -m src.admin_tools

# Sheets Designer
python -m src.premium_sheets_designer

# Setup-Assistent
python scripts/setup.py
```

## 📁 Ordnerstruktur

```
discord_log_bot/
├── src/              # Haupt-Quellcode
├── scripts/          # Hilfsskripte
├── docs/             # Dokumentation
├── config/           # Konfigurationsdateien
├── deployment/       # Deployment-Configs
└── data/             # Sensitive Daten (gitignored)
```

## 📚 Dokumentation

- **Quick Start:** [docs/guides/QUICKSTART.md](docs/guides/QUICKSTART.md)
- **Railway Guide:** [docs/guides/RAILWAY_GUIDE.md](docs/guides/RAILWAY_GUIDE.md)
- **FAQ:** [docs/reference/FAQ.md](docs/reference/FAQ.md)
- **Vollständige Docs:** [docs/reference/INDEX.md](docs/reference/INDEX.md)

## 🔧 Konfiguration

1. Kopiere `config/.env.example` zu `.env`
2. Fülle `.env` mit deinen Credentials aus
3. Lege `credentials.json` in `data/` ab

## 🚂 Railway Deployment

Die Railway-Konfiguration ist in:
- `Procfile`
- `railway.json`

**Start Command:** `python -m src.bot`

---

**Version:** 2.1.0 - Metallic Purple Edition
'''
    
    Path('QUICK_REFERENCE.md').write_text(quick_ref)
    print_success("QUICK_REFERENCE.md erstellt\n")

def show_next_steps():
    """Zeige nächste Schritte"""
    print_header("✅ MIGRATION ABGESCHLOSSEN!")
    
    print(f"{Colors.BOLD}📋 NÄCHSTE SCHRITTE:{Colors.END}\n")
    
    steps = [
        ("Verschiebe credentials.json", "mv credentials.json data/credentials.json"),
        ("Verschiebe .env", "mv .env .env (bleibt im Root)"),
        ("Teste lokal", "python -m src.bot"),
        ("Committe Änderungen", "git add . && git commit -m 'Restructure project'"),
        ("Push zu Railway", "git push railway main")
    ]
    
    for i, (step, command) in enumerate(steps, 1):
        print(f"{Colors.BLUE}{i}.{Colors.END} {Colors.BOLD}{step}{Colors.END}")
        if command:
            print(f"   {Colors.YELLOW}${Colors.END} {command}\n")
    
    print(f"\n{Colors.PURPLE}{'='*70}{Colors.END}")
    print(f"{Colors.GREEN}🎉 Dein Projekt ist jetzt professionell strukturiert!{Colors.END}")
    print(f"{Colors.PURPLE}{'='*70}{Colors.END}\n")
    
    print(f"{Colors.BOLD}📚 Dokumentation:{Colors.END}")
    print("   • Quick Reference: QUICK_REFERENCE.md")
    print("   • Vollständige Docs: docs/reference/INDEX.md")
    print("   • Railway Guide: docs/guides/RAILWAY_GUIDE.md\n")

def main():
    """Haupt-Migrationsfunktion"""
    print(f"\n{Colors.PURPLE}{'='*70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}  💜 DISCORD LOG BOT - PROJEKT MIGRATION{Colors.END}")
    print(f"{Colors.PURPLE}  Von Chaos zu Ordnung - Professional Edition{Colors.END}")
    print(f"{Colors.PURPLE}{'='*70}{Colors.END}\n")
    
    # Sicherheitsabfrage
    print(f"{Colors.YELLOW}⚠️  ACHTUNG: Diese Migration wird Dateien verschieben!{Colors.END}")
    print(f"{Colors.YELLOW}   Stelle sicher, dass du ein Backup hast.{Colors.END}\n")
    
    confirm = input(f"{Colors.BOLD}Fortfahren? (ja/nein): {Colors.END}").strip().lower()
    
    if confirm not in ['ja', 'j', 'yes', 'y']:
        print_error("Migration abgebrochen.\n")
        return
    
    try:
        # 1. Ordnerstruktur erstellen
        create_directory_structure()
        
        # 2. Dateien verschieben
        move_files()
        
        # 3. Python Packages
        create_init_files()
        
        # 4. Configs aktualisieren
        update_gitignore()
        create_new_procfile()
        create_new_railway_json()
        
        # 5. Dokumentation
        create_readme_in_dirs()
        create_quick_reference()
        
        # 6. Nächste Schritte
        show_next_steps()
        
    except Exception as e:
        print_error(f"Fehler während der Migration: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print(f"\n\n{Colors.RED}❌ Migration abgebrochen.{Colors.END}\n")
        sys.exit(1)
