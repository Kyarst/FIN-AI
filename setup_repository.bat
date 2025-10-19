@echo off
echo ========================================
echo  Setup Financial Assistant Chatbot
echo  Repository untuk GitHub
echo ========================================
echo.

echo 1. Initializing Git repository...
git init

echo.
echo 2. Adding all files to Git...
git add .

echo.
echo 3. Making initial commit...
git commit -m "Initial commit: Financial Assistant Chatbot with Google Gemini AI"

echo.
echo 4. Repository setup complete!
echo.
echo Next steps:
echo 1. Create repository on GitHub: financial-assistant-chatbot
echo 2. Run these commands:
echo    git remote add origin https://github.com/YOUR_USERNAME/financial-assistant-chatbot.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo ========================================
echo  Setup Complete!
echo ========================================
pause
