@echo off
REM ========================================
REM   PC OPTIMIZER PRO - COMPILATION FIX
REM ========================================

echo.
echo att un peux bg
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo [ERREUR] Python non trouvé. Installe-le et ajoute au PATH.
    pause
    exit /b 1
)

echo [✓] Python OK

pip install -r requirements.txt --quiet
pip install pyinstaller --quiet

echo [✓] Dépendances installées

echo.
echo encore un peu

pyinstaller ^
    --name="PC_Optimizer_Pro" ^
    --onefile ^
    --windowed ^
    --noconsole ^
    --clean ^
    --add-data=".;." ^
    --collect-all tkinter ^
    --collect-all psutil ^
    pc_optimizer.py

echo.
echo ========================================
echo [✓] COMPILATION TERMINÉE froo !
echo ========================================
echo L'exe est dans : dist\PC_Optimizer_Pro.exe
echo.

set /p launch="Tu veux que je le lance maintenant ? (O/N) : "
if /i "%launch%"=="O" (
    dist\PC_Optimizer_Pro.exe
)

pause