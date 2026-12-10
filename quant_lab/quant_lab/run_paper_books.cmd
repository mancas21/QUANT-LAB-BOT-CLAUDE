@echo off
rem run_paper_books.cmd - hourly refresh of all quant_lab paper books (1h bars close at :00, we run at :05)
cd /d "C:\Users\Lenovo\Downloads\QUANT-LAB-BOT-CLAUDE\quant_lab\quant_lab"
set PY="C:\Users\Lenovo\AppData\Local\Programs\Python\Python312\python.exe"

rem rotate the log at ~5 MB
if exist paper_run.log for %%F in (paper_run.log) do if %%~zF GTR 5000000 move /y paper_run.log paper_run.old >nul

echo === %date% %time% === >> paper_run.log
%PY% -I live.py --strategy strategies/archive/atr_donchian.py --symbol BTCUSDT --tf 1h >> paper_run.log 2>&1
%PY% -I live.py --strategy strategies/archive/ts_momentum.py --symbol ETHUSDT --tf 1h >> paper_run.log 2>&1
%PY% -I live.py --strategy strategies/archive/breakout_atr.py --symbol ETHUSDT --tf 1h >> paper_run.log 2>&1
