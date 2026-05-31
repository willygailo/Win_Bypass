@echo off
title Win_Bypass Launcher v2.0
color 0B
cls

echo ============================================
echo    WIN_BYPASS - PENTEST TOOLKIT v2.0
echo ============================================
echo.
echo  [!] Authorized testing lab only
echo.
echo ============================================
echo.

:: Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python not found. Install Python 3.8+
    echo         https://www.python.org/downloads/
    pause
    exit /b 1
)

:: Check Windows version (10 or 11 only)
for /f "tokens=4-5 delims=. " %%i in ('ver') do set VERSION=%%i.%%j
if "%VERSION%"=="10.0" (
    echo [OK] Windows 10/11 detected
) else (
    echo [ERROR] This toolkit only supports Windows 10/11
    echo         Detected: Windows %VERSION%
    pause
    exit /b 1
)

:: Check dependencies
python -c "import cryptography" >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] cryptography not installed
    echo     Run: pip install cryptography
    set /p install="    Install now? (y/n): "
    if /i "%install%"=="y" pip install cryptography
)

echo.
echo ============================================
echo  Select tool to run:
echo ============================================
echo.
echo  --- OFFENSIVE ---
echo  [1]  pentest_file_encryptor.py     File encryption/decryption
echo  [3]  lab_ransomware_sim.py         Ransomware simulator
echo  [4]  authorized_se_framework.py    Social engineering framework
echo  [5]  Windows_Defender_bypass.py    Defender status ^& bypass
echo.
echo  --- DEFENSIVE ---
echo  [2]  access_protector.py           Password-gated access
echo  [7]  priv_esc_checker.py           Privilege escalation checker
echo  [10] persistence_checker.py        Persistence checker
echo  [11] password_audit.py             Password policy ^& strength
echo.
echo  --- RECONNAISSANCE ---
echo  [6]  system_recon.py               System reconnaissance
echo  [8]  credential_harvester.py       Credential harvester (lab)
echo  [9]  network_scanner.py            Port scanner ^& service detection
echo.
echo  --- OTHER ---
echo  [A]  RUN ALL TOOLS
echo  [0]  Exit
echo.
echo ============================================
echo.

set /p choice="Enter choice: "

if "%choice%"=="1" goto tool1
if "%choice%"=="2" goto tool2
if "%choice%"=="3" goto tool3
if "%choice%"=="4" goto tool4
if "%choice%"=="5" goto tool5
if "%choice%"=="6" goto tool6
if "%choice%"=="7" goto tool7
if "%choice%"=="8" goto tool8
if "%choice%"=="9" goto tool9
if "%choice%"=="10" goto tool10
if "%choice%"=="11" goto tool11
if /i "%choice%"=="A" goto runall
if "%choice%"=="0" goto end
echo [ERROR] Invalid choice
pause
goto end

:tool1
echo.
echo [*] Running pentest_file_encryptor.py ...
echo.
python tools\offensive\pentest_file_encryptor.py
pause
goto end

:tool2
echo.
echo [*] Running access_protector.py ...
echo.
python tools\defensive\access_protector.py
pause
goto end

:tool3
echo.
echo [*] Running lab_ransomware_sim.py ...
echo.
python tools\offensive\lab_ransomware_sim.py
pause
goto end

:tool4
echo.
echo [*] Running authorized_se_framework.py ...
echo.
python tools\offensive\authorized_se_framework.py
pause
goto end

:tool5
echo.
echo [*] Running Windows_Defender_bypass.py ...
echo.
python tools\offensive\Windows_Defender_bypass.py
pause
goto end

:tool6
echo.
echo [*] Running system_recon.py ...
echo.
python tools\recon\system_recon.py
pause
goto end

:tool7
echo.
echo [*] Running priv_esc_checker.py ...
echo.
python tools\defensive\priv_esc_checker.py
pause
goto end

:tool8
echo.
echo [*] Running credential_harvester.py ...
echo.
python tools\recon\credential_harvester.py
pause
goto end

:tool9
echo.
echo [*] Running network_scanner.py ...
echo.
python tools\recon\network_scanner.py
pause
goto end

:tool10
echo.
echo [*] Running persistence_checker.py ...
echo.
python tools\defensive\persistence_checker.py
pause
goto end

:tool11
echo.
echo [*] Running password_audit.py ...
echo.
python tools\defensive\password_audit.py
pause
goto end

:runall
echo.
echo [*] Running all tools...
echo.

echo ============================================
echo  [1/11] pentest_file_encryptor.py
echo ============================================
python tools\offensive\pentest_file_encryptor.py
echo.

echo ============================================
echo  [2/11] access_protector.py
echo ============================================
python tools\defensive\access_protector.py LabAccess2026!
echo.

echo ============================================
echo  [3/11] lab_ransomware_sim.py
echo ============================================
python tools\offensive\lab_ransomware_sim.py
echo.

echo ============================================
echo  [4/11] authorized_se_framework.py
echo ============================================
python tools\offensive\authorized_se_framework.py
echo.

echo ============================================
echo  [5/11] Windows_Defender_bypass.py
echo ============================================
python tools\offensive\Windows_Defender_bypass.py
echo.

echo ============================================
echo  [6/11] system_recon.py
echo ============================================
python tools\recon\system_recon.py
echo.

echo ============================================
echo  [7/11] priv_esc_checker.py
echo ============================================
python tools\defensive\priv_esc_checker.py
echo.

echo ============================================
echo  [8/11] credential_harvester.py
echo ============================================
python tools\recon\credential_harvester.py
echo.

echo ============================================
echo  [9/11] network_scanner.py
echo ============================================
python tools\recon\network_scanner.py
echo.

echo ============================================
echo  [10/11] persistence_checker.py
echo ============================================
python tools\defensive\persistence_checker.py
echo.

echo ============================================
echo  [11/11] password_audit.py
echo ============================================
python tools\defensive\password_audit.py
echo.

echo ============================================
echo  All tools executed.
echo ============================================
pause

:end
