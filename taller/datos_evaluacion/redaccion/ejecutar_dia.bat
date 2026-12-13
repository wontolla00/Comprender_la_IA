@echo off
rem Lanzador de un DIA de la prueba "redaccion fija frente a variable".
rem Uso:  ejecutar_dia.bat D1     (despues D2 y D3, en dias distintos)
rem Reinicia Ollama con OLLAMA_NUM_PARALLEL=1, espera a que responda y lanza, de menor a mayor modelo,
rem 2 sesiones en modo prob por modelo y 1 sesion en modo sino (solo qwen2.5:7b y qwen2.5:14b). Todo queda en logs\<dia>.log
setlocal
set DIA=%1
if "%DIA%"=="" set /p DIA=Que dia lanzas (D1, D2 o D3)? 
if /i not "%DIA%"=="D1" if /i not "%DIA%"=="D2" if /i not "%DIA%"=="D3" (
  echo Dia no valido: "%DIA%". Tiene que ser D1, D2 o D3.
  pause
  exit /b 1
)
cd /d "%~dp0"
if not exist logs mkdir logs
echo [%date% %time%] inicio %DIA% >> logs\%DIA%.log
echo Lanzando %DIA%. Tarda unas 4,5 h. No cierres esta ventana ni la de ollama-serve.
echo El progreso se ve en la ventana "progreso %DIA%" (y en logs\%DIA%.log).
start "progreso %DIA%" powershell -NoExit -Command "Get-Content -Path 'logs\%DIA%.log' -Wait -Encoding UTF8"
taskkill /IM "ollama app.exe" /F >nul 2>&1
taskkill /IM ollama.exe /F >nul 2>&1
timeout /t 5 /nobreak >nul
start "ollama-serve" /min cmd /c "set OLLAMA_NUM_PARALLEL=1&& ollama serve"
set /a N=0
:espera
curl -s http://localhost:11434/api/version >nul 2>&1 && goto listo
set /a N+=1
if %N% GTR 24 (
  echo Ollama no responde tras 2 minutos >> logs\%DIA%.log
  echo Ollama no responde tras 2 minutos
  pause
  exit /b 2
)
timeout /t 5 /nobreak >nul
goto espera
:listo
curl -s http://localhost:11434/api/version >> logs\%DIA%.log
echo.>> logs\%DIA%.log
call :corre llama3.1:8b prob 2
call :corre qwen2.5:7b prob 2
call :corre qwen2.5:14b prob 2
rem llama3.1:8b no corre en sino: rechaza W2 en ese modo (piloto 13/12/2026, desviacion en el plan)
call :corre qwen2.5:7b sino 1
call :corre qwen2.5:14b sino 1
echo [%date% %time%] FIN %DIA% >> logs\%DIA%.log
echo FIN %DIA%. Cierra la ventana de ollama-serve si no vas a usar mas Ollama hoy.
pause
exit /b 0

:corre
echo [%date% %time%] %1 %2 sesiones %3 >> logs\%DIA%.log
echo [%time%] %1 %2 (%3 sesiones)...
python test_redaccion.py --modelo %1 --modo %2 --perfil completo --sesiones %3 --dia %DIA% >> logs\%DIA%.log 2>&1
exit /b 0
