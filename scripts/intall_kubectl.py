#!/usr/bin/env python3
"""
Python script to install kubectl on Ubuntu and verify the installation.
"""

import subprocess
import sys
import os
import platform

def run_command(command, check=True):
    """Run a shell command and return the result."""
    try:
        result = subprocess.run(command, shell=True, check=check, 
                              capture_output=True, text=True)
        return result.returncode == 0, result.stdout, result.stderr
    except subprocess.CalledProcessError as e:
        return False, e.stdout, e.stderr

def check_if_kubectl_exists():
    """Check if kubectl is already installed."""
    success, stdout, stderr = run_command("kubectl version --client", check=False)
    return success

def install_kubectl():
    """Install kubectl using curl method."""
    print("Installing kubectl...")
    
    # Check if we're on Linux
    if platform.system() != "Linux":
        print("Error: This script is designed for Linux systems.")
        return False
    
    # Download kubectl
    print("Downloading kubectl...")
    success, stdout, stderr = run_command(
        'curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"'
    )
    
    if not success:
        print(f"Error downloading kubectl: {stderr}")
        return False
    
    # Make it executable
    print("Making kubectl executable...")
    success, stdout, stderr = run_command("chmod +x kubectl")
    
    if not success:
        print(f"Error making kubectl executable: {stderr}")
        return False
    
    # Move to PATH
    print("Installing kubectl to /usr/local/bin/...")
    success, stdout, stderr = run_command("sudo mv kubectl /usr/local/bin/")
    
    if not success:
        print(f"Error moving kubectl to PATH: {stderr}")
        return False
    
    print("kubectl installed successfully!")
    return True

def get_kubectl_version():
    """Get and display kubectl version."""
    print("\n" + "="*50)
    print("KUBECTL VERSION INFORMATION")
    print("="*50)
    
    success, stdout, stderr = run_command("kubectl version --client", check=False)
    
    if success:
        print("✅ kubectl is installed and working!")
        print(f"\nVersion output:\n{stdout}")
    else:
        print("❌ Error getting kubectl version:")
        print(f"Error: {stderr}")
        return False
    
    return True

def main():
    """Main function to orchestrate the installation process."""
    print("kubectl Installation Script")
    print("="*30)
    
    # Check if kubectl already exists
    if check_if_kubectl_exists():
        print("kubectl is already installed!")
        get_kubectl_version()
        return
    
    # Install kubectl
    if install_kubectl():
        # Get version information
        get_kubectl_version()
    else:
        print("Installation failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()
