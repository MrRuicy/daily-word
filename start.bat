@echo off
chcp 65001 >nul
echo ========================================
echo    每日背单词应用 - 快速启动
echo ========================================
echo.

cd /d "%~dp0"

echo [1/2] 检查端口 8000...
netstat -ano | findstr ":8000" >nul
if %errorlevel%==0 (
    echo ✓ 服务器已在运行
) else (
    echo [2/2] 启动 HTTP 服务器...
    start /min python -m http.server 8000
    timeout /t 2 /nobreak >nul
    echo ✓ 服务器已启动
)

echo.
echo ========================================
echo 访问地址: http://localhost:8000
echo 调试工具: http://localhost:8000/check-setup.html
echo 进度查看: http://localhost:8000/test.html
echo ========================================
echo.
echo 正在打开浏览器...

start http://localhost:8000

echo.
echo 按任意键关闭此窗口（服务器将继续运行）
pause >nul
