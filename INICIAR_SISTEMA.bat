@echo off
echo.
echo ====================================================
echo   INICIANDO GERENCIADOR DE LICENCAS (VIEMAR V2)
echo ====================================================
echo.
echo [INFO] O servidor fechara automaticamente ao fechar o App.
echo.

python main_app.py

echo.
echo [INFO] App encerrado.
timeout /t 3
exit
