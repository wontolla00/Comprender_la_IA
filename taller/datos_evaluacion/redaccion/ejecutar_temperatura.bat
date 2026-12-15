@echo off
rem Lanzador de la CONDICION DE TEMPERATURA (extension de la prueba "redaccion fija frente a variable").
rem Uso:  ejecutar_temperatura.bat            (temperatura 0.7, 3 sesiones por modelo)
rem       ejecutar_temperatura.bat 1.0 3
rem Solo modo prob (en sino el valor sale de los logprobs y el muestreo no influye). Un solo dia, etiqueta T1.
rem Reinicia Ollama con OLLAMA_NUM_PARALLEL=1 como ejecutar_dia.bat. Todo queda en logs\T<temperatura>.log
setlocal
set TEMP_=%1
if "%TEMP_%"=="" set TEMP_=0.7
set SES=%2
if "%SES%"=="" set SES=3
set LOG=logs\T%TEMP_%.log
cd /d "%~dp0"
if not exist logs mkdir logs
echo [%date% %time%] inicio temperatura %TEMP_% sesiones %SES% >> %LOG%
echo Lanzando temperatura %TEMP_% con %SES% sesiones por modelo. Tarda unas 5 h con 3 sesiones. No cierres esta ventana ni la de ollama-serve.
echo El progreso se ve en la ventana "progreso T%TEMP_%" (y en %LOG%).
start "progreso T%TEMP_%" powershell -NoExit -Command "Get-Content -Path '%LOG%' -Wait -Encoding UTF8"
taskkill /IM "ollama app.exe" /F >nul 2>&1
taskkill /IM ollama.exe /F >nul 2>&1
timeout /t 5 /nobreak >nul
start "ollama-serve" /min cmd /c "set OLLAMA_NUM_PARALLEL=1&& ollama serve"
set /a N=0
:espera
curl -s http://localhost:11434/api/version >nul 2>&1 && goto listo
set /a N+=1
if %N% GTR 24 (
  echo Ollama no responde tras 2 minutos >> %LOG%
  echo Ollama no responde tras 2 minutos
  pause
  exit /b 2
)
timeout /t 5 /nobreak >nul
goto espera
:listo
curl -s http://localhost:11434/api/version >> %LOG%
echo.>> %LOG%
call :corre llama3.1:8b
call :corre qwen2.5:7b
call :corre qwen2.5:14b
echo [%date% %time%] FIN temperatura %TEMP_% >> %LOG%
echo FIN. Cierra la ventana de ollama-serve si no vas a usar mas Ollama hoy.
pause
exit /b 0

:corre
echo [%date% %time%] %1 prob T=%TEMP_% sesiones %SES% >> %LOG%
echo [%time%] %1 prob T=%TEMP_% (%SES% sesiones)...
python test_redaccion.py --modelo %1 --modo prob --perfil completo --sesiones %SES% --dia T1 --temperatura %TEMP_% >> %LOG% 2>&1
exit /b 0
