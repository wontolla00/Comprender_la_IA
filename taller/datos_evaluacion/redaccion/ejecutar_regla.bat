@echo off
rem Lanzador de la prueba Ollama con regla fija (plan: taller\Plan_prueba_ollama_regla_fija.md).
rem Uso:  ejecutar_regla.bat piloto     (qwen2.5:7b, S1, 10 casos, 1 sesion: mide velocidad y fallos de formato)
rem       ejecutar_regla.bat completo   (3 modelos: 3 sesiones a T=0,7 y 1 sesion a T=0 cada uno; resultados_regla_*.jsonl)
rem Reinicia Ollama con OLLAMA_NUM_PARALLEL=1 y deja el progreso en logs\regla.log
setlocal
set MODO=%1
if "%MODO%"=="" set /p MODO=Que lanzas (piloto o completo)? 
if /i not "%MODO%"=="piloto" if /i not "%MODO%"=="completo" (
  echo Modo no valido: "%MODO%". Tiene que ser piloto o completo.
  pause
  exit /b 1
)
cd /d "%~dp0"
if not exist logs mkdir logs
echo [%date% %time%] inicio regla %MODO% >> logs\regla.log
start "progreso regla" powershell -NoExit -Command "Get-Content -Path 'logs\regla.log' -Wait -Encoding UTF8"
taskkill /IM "ollama app.exe" /F >nul 2>&1
taskkill /IM ollama.exe /F >nul 2>&1
timeout /t 5 /nobreak >nul
start "ollama-serve" /min cmd /c "set OLLAMA_NUM_PARALLEL=1&& ollama serve"
set /a N=0
:espera
curl -s http://localhost:11434/api/version >nul 2>&1 && goto listo
set /a N+=1
if %N% GTR 24 (
  echo Ollama no responde tras 2 minutos >> logs\regla.log
  echo Ollama no responde tras 2 minutos
  pause
  exit /b 2
)
timeout /t 5 /nobreak >nul
goto espera
:listo
curl -s http://localhost:11434/api/version >> logs\regla.log
echo.>> logs\regla.log
if /i "%MODO%"=="piloto" (
  python test_regla.py --modelo qwen2.5:7b --piloto --sesiones 1 --temperatura 0.7 --dia R0 >> logs\regla.log 2>&1
  echo [%date% %time%] FIN piloto >> logs\regla.log
  echo FIN piloto. Mira logs\regla.log y pasame el resultado.
  pause
  exit /b 0
)
call :corre llama3.1:8b
call :corre qwen2.5:7b
call :corre qwen2.5:14b
echo [%date% %time%] FIN regla completo >> logs\regla.log
echo FIN. Cierra la ventana de ollama-serve si no vas a usar mas Ollama hoy.
pause
exit /b 0

:corre
echo [%date% %time%] %1 T=0.7 x3 >> logs\regla.log
python test_regla.py --modelo %1 --sesiones 3 --temperatura 0.7 --dia R1 >> logs\regla.log 2>&1
echo [%date% %time%] %1 T=0 x1 >> logs\regla.log
python test_regla.py --modelo %1 --sesiones 1 --temperatura 0 --dia R1 >> logs\regla.log 2>&1
exit /b 0
