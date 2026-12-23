@echo off
rem Lanzador de la prueba de textos dificiles (plan: taller\Plan_prueba_extraccion_textos_dificiles.md).
rem Uso:  ejecutar_dificil.bat desarrollo ^| piloto ^| fase1 ^| fase2
setlocal
set MODO=%1
if "%MODO%"=="" set /p MODO=Que lanzas (desarrollo, piloto, fase1 o fase2)? 
for %%m in (desarrollo piloto fase1 fase2) do if /i "%MODO%"=="%%m" goto ok
echo Modo no valido: "%MODO%".
pause
exit /b 1
:ok
cd /d "%~dp0"
if not exist logs mkdir logs
echo [%date% %time%] inicio dificil %MODO% >> logs\dificil.log
start "progreso dificil" powershell -NoExit -Command "Get-Content -Path 'logs\dificil.log' -Wait -Encoding UTF8"
taskkill /IM "ollama app.exe" /F >nul 2>&1
taskkill /IM ollama.exe /F >nul 2>&1
timeout /t 5 /nobreak >nul
start "ollama-serve" /min cmd /c "set OLLAMA_NUM_PARALLEL=1&& ollama serve"
set /a N=0
:espera
curl -s http://localhost:11434/api/version >nul 2>&1 && goto listo
set /a N+=1
if %N% GTR 24 (
  echo Ollama no responde tras 2 minutos >> logs\dificil.log
  echo Ollama no responde tras 2 minutos
  pause
  exit /b 2
)
timeout /t 5 /nobreak >nul
goto espera
:listo
python -u test_dificil.py --modo %MODO% >> logs\dificil.log 2>&1
if errorlevel 1 (
  echo [%date% %time%] ERROR en %MODO% >> logs\dificil.log
  echo Ha habido un error. Mira logs\dificil.log y pasame el final. Al relanzar continua donde iba.
  pause
  exit /b 1
)
echo [%date% %time%] FIN %MODO% >> logs\dificil.log
echo FIN %MODO%. Mira logs\dificil.log y avisame.
pause
exit /b 0
