#!/usr/bin/env python3
"""
Quick deployment script for Currency Chest MIS
This script helps you deploy your project to various platforms
"""

import os
import subprocess
import sys

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e.stderr}")
        return False

def check_git():
    """Check if git is installed and repository is initialized"""
    if not run_command("git --version", "Checking Git installation"):
        print("Please install Git first: https://git-scm.com/downloads")
        return False
    
    if not os.path.exists('.git'):
        print("🔄 Initializing Git repository...")
        run_command("git init", "Initializing Git")
        run_command("git add .", "Adding files to Git")
        run_command('git commit -m "🎉 Initial commit - Currency Chest MIS"', "Creating initial commit")
    
    return True

def deploy_to_github():
    """Deploy to GitHub"""
    print("\n🚀 GitHub Deployment")
    print("=" * 50)
    
    if not check_git():
        return False
    
    # Get repository URL
    repo_url = input("Enter your GitHub repository URL (e.g., https://github.com/username/currency-chest-mis.git): ")
    if not repo_url:
        print("❌ Repository URL is required!")
        return False
    
    # Add remote and push
    run_command(f"git remote add origin {repo_url}", "Adding GitHub remote")
    run_command("git branch -M main", "Setting main branch")
    run_command("git push -u origin main", "Pushing to GitHub")
    
    print("\n🎉 GitHub deployment completed!")
    print(f"📂 Repository: {repo_url}")
    print(f"🌐 GitHub Pages: {repo_url.replace('.git', '').replace('github.com', 'github.io')}")
    
    return True

def deploy_to_heroku():
    """Deploy to Heroku"""
    print("\n🚀 Heroku Deployment")
    print("=" * 50)
    
    if not check_git():
        return False
    
    # Check Heroku CLI
    if not run_command("heroku --version", "Checking Heroku CLI"):
        print("Please install Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli")
        return False
    
    # Login to Heroku
    run_command("heroku login", "Logging into Heroku")
    
    # Create app
    app_name = input("Enter your Heroku app name (or press Enter for auto-generated): ")
    if app_name:
        run_command(f"heroku create {app_name}", f"Creating Heroku app: {app_name}")
    else:
        run_command("heroku create", "Creating Heroku app")
    
    # Deploy
    run_command("git push heroku main", "Deploying to Heroku")
    run_command("heroku open", "Opening deployed app")
    
    print("\n🎉 Heroku deployment completed!")
    return True

def create_demo_data():
    """Create demo data for static hosting"""
    print("\n📊 Creating demo data...")
    
    # Run the app to generate database
    run_command("python app.py &", "Starting app to generate database")
    
    print("✅ Demo data created!")

def main():
    """Main deployment menu"""
    print("🏦 Currency Chest MIS - Deployment Tool")
    print("=" * 50)
    print("Choose your deployment option:")
    print("1. 🐙 GitHub (Free, Static)")
    print("2. 🟣 Heroku (Free, Full Flask App)")
    print("3. 📊 Generate Demo Data")
    print("4. ❌ Exit")
    
    choice = input("\nEnter your choice (1-4): ")
    
    if choice == "1":
        deploy_to_github()
    elif choice == "2":
        deploy_to_heroku()
    elif choice == "3":
        create_demo_data()
    elif choice == "4":
        print("👋 Goodbye!")
        sys.exit(0)
    else:
        print("❌ Invalid choice!")
        main()

if __name__ == "__main__":
    main()
