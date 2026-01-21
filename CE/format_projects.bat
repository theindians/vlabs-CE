@echo off
setlocal enabledelayedexpansion

echo Starting Formatter for CE4 to CE11...

for %%I in (4 5 6 7 8 9 10 11) do (
    echo Formatting CE%%I...
    npx -y prettier --write "CE%%I/**/*.{html,css,js}"
)

echo.
echo Formatting process finished!
pause
