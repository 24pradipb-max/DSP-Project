@echo off

echo ==============================
echo Activating Virtual Environment
echo ==============================

call venv\Scripts\activate

echo ==============================
echo Installing Dependencies
echo ==============================

pip install pandas flask scikit-learn

echo ==============================
echo Running Flask App
echo ==============================

python app.py

pause