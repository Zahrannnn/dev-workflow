: << 'CMDBLOCK'
@echo off
REM Cross-platform launcher for the hook scripts (same approach as ZCode's official plugins).
REM Windows: when sh is not on PATH (ZCode starts plugin hooks with cmd.exe), cmd.exe runs this batch
REM part, which finds Git Bash and runs the named script with it. When sh is on PATH, the shell reads
REM ":" as a no-op, skips the batch part and runs the script directly.
REM macOS and Linux: the shell always takes the second path.
REM
REM Usage: run-hook.cmd <script-name> [args...]

if "%~1"=="" exit /b 0
set "HOOK_DIR=%~dp0"
set "BASH="

if exist "%ProgramFiles%\Git\bin\bash.exe" set "BASH=%ProgramFiles%\Git\bin\bash.exe"
if not defined BASH if exist "%ProgramFiles(x86)%\Git\bin\bash.exe" set "BASH=%ProgramFiles(x86)%\Git\bin\bash.exe"
if not defined BASH if exist "%LOCALAPPDATA%\Programs\Git\bin\bash.exe" set "BASH=%LOCALAPPDATA%\Programs\Git\bin\bash.exe"
if defined BASH goto run
where bash >nul 2>nul
if errorlevel 1 exit /b 0
set "BASH=bash"

:run
"%BASH%" "%HOOK_DIR%%~1" %2 %3 %4 %5 %6 %7 %8 %9
exit /b %ERRORLEVEL%
CMDBLOCK

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd) || exit 0
script_name=$1
[ -n "$script_name" ] || exit 0
shift
exec sh "$script_dir/$script_name" "$@"
