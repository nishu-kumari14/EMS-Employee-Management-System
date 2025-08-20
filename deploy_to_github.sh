#!/bin/bash

echo "🚀 Employee Management System - GitHub Deployment Script"
echo "========================================================"

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install Git first."
    exit 1
fi

# Get current directory
PROJECT_DIR=$(pwd)
echo "📁 Project Directory: $PROJECT_DIR"

# Initialize git repository if not already initialized
if [ ! -d ".git" ]; then
    echo "🔧 Initializing Git repository..."
    git init
else
    echo "✅ Git repository already initialized"
fi

# Add remote origin
echo "🔗 Adding remote origin..."
git remote remove origin 2>/dev/null || true
git remote add origin https://github.com/nishu-kumari14/EMS-Employee-Management-System.git

# Add all files
echo "📦 Adding all files..."
git add .

# Create commit
echo "💾 Creating commit..."
git commit -m "Initial commit: Complete Employee Management System with Flask

Features:
- CRUD operations for employee management
- REST API endpoints
- SQLite database integration  
- Responsive web interface with Bootstrap
- Form validation and error handling
- Comprehensive documentation

Project Structure:
- Flask web application with SQLAlchemy ORM
- Bootstrap-based responsive UI
- REST API for all CRUD operations
- Form validation with WTForms
- Error handling and flash messages
- Automated setup and deployment scripts"

# Set main branch
echo "🌿 Setting main branch..."
git branch -M main

# Push to GitHub
echo "🚀 Pushing to GitHub..."
echo "Note: You may be prompted for your GitHub credentials"
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 SUCCESS! Project successfully pushed to GitHub!"
    echo "🌐 Repository URL: https://github.com/nishu-kumari14/EMS-Employee-Management-System"
    echo ""
    echo "📋 Next Steps:"
    echo "1. Visit the GitHub repository to verify the upload"
    echo "2. Update repository description and topics on GitHub"
    echo "3. Consider adding a license file"
    echo "4. Set up GitHub Pages for documentation (optional)"
else
    echo ""
    echo "❌ Push failed. Common solutions:"
    echo "1. Check your GitHub credentials"
    echo "2. Ensure you have write access to the repository"
    echo "3. If repository exists, try: git pull origin main --allow-unrelated-histories"
    echo "4. Then run: git push -u origin main"
fi
