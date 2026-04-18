chcp 65001
echo  # 初始化git
echo.

set /p confirm=Run git_init.py? (Y/N): 
if /i "%confirm%"=="Y" (
    python git_init.py
) else (
    echo Cancelled.
)
pause