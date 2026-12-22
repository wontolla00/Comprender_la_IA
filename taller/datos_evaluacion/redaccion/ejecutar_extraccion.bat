@echo off
rem Lanzador de la prueba de extraccion (plan: taller\Plan_prueba_ollama_extraccion.md).
rem Uso:  ejecutar_extraccion.bat piloto     (qwen2.5:7b, S1, 10 casos, W1 y W2)
rem       ejecutar_extraccion.bat completo   (3 modelos: W1 x3 sesiones T=0,7 y x1 T=0; W2-W8 x1 T=0,7)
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
echo [%date% %time%] inicio extraccion %MODO% >> logs\extraccion.log
start "progreso extraccion" powershell -NoExit -Command "Get-Content -Path 'logs\extraccion.log' -Wait -Encoding UTF8"
taskkill /IM "ollama app.exe" /F >nul 2>&1
taskkill /IM ollama.exe /F >nul 2>&1
timeout /t 5 /nobreak >nul
start "ollama-serve" /min cmd /c "set OLLAMA_NUM_PARALLEL=1&& ollama serve"
set /a N=0
:espera
curl -s http://localhost:11434/api/version >nul 2>&1 && goto listo
set /a N+=1
if %N% GTR 24 (
  echo Ollama no responde tras 2 minutos >> logs\extraccion.log
  echo Ollama no responde tras 2 minutos
  pause
  exit /b 2
)
timeout /t 5 /nobreak >nul
goto espera
:listo
if /i "%MODO%"=="piloto" (
  python test_extraccion.py --modelo qwen2.5:7b --piloto --temperatura 0.7 --dia R0 >> logs\extraccion.log 2>&1
  echo [%date% %time%] FIN piloto >> logs\extraccion.log
  echo FIN piloto. Mira logs\extraccion.log y pasame el resultado.
  pause
  exit /b 0
)
call :corre llama3.1:8b
call :corre qwen2.5:7b
call :corre qwen2.5:14b
python analiza_extraccion.py > informe_extraccion_R1.txt 2>&1
echo [%date% %time%] FIN extraccion completo >> logs\extraccion.log
echo FIN. El informe esta en informe_extraccion_R1.txt
pause
exit /b 0

:corre
echo [%date% %time%] %1 W1 T=0.7 x3 >> logs\extraccion.log
python test_extraccion.py --modelo %1 --redacciones W1 --sesiones 3 --temperatura 0.7 --dia R1 >> logs\extraccion.log 2>&1
echo [%date% %time%] %1 W1 T=0 x1 >> logs\extraccion.log
python test_extraccion.py --modelo %1 --redacciones W1 --sesiones 1 --temperatura 0 --dia R1 >> logs\extraccion.log 2>&1
echo [%date% %time%] %1 W2-W8 T=0.7 x1 >> logs\extraccion.log
python test_extraccion.py --modelo %1 --redacciones W2,W3,W4,W5,W6,W7,W8 --sesiones 1 --temperatura 0.7 --dia R1 >> logs\extraccion.log 2>&1
exit /b 0
