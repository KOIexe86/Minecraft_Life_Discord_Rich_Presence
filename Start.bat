@echo off
echo === Life Tracker ===
echo Please read the README.txt

:: Vérifie si Python est installé
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERREUR] Python n'est pas installe.
    echo Merci de l'installer ici : https://www.python.org/downloads/
    pause
    exit /b
)

:: Installe les librairies manquantes
pip install -r requirements.txt

:: Lance ton script
python LifeTracker.py
pause
