@echo off
start cmd /k "python watchers\refresh_model_watcher.py"
start cmd /k "watchers\start_api_windows.bat"
start cmd /k "watchers\start_mlflow_windows.bat"
start cmd /k "watchers\start_runner_windows.bat"
