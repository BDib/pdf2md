import shutil
import subprocess
import ctypes
import platform
import sys , os
import importlib.metadata

def check_os_compatibility():
    if platform.system() != "Windows" or not platform.version().startswith("10.0"):
        print("This script requires Windows 10 or 11.")
        sys.exit(1)

def check_python_version():
    if sys.version_info < (3, 11):
        print(f"Python 3.11+ is required. Current version: {sys.version.split()[0]}.")
        sys.exit(1)
        
def generate_requirements():
    req_file = "requirements.txt"
    if not os.path.exists(req_file):
        print("requirements.txt not found. Generating default...")
        default_reqs = ["pdf2docx", "pymupdf4llm"]
        with open(req_file, 'w') as f:
            for req in default_reqs:
                f.write(f"{req}\n")
        print("Default requirements.txt created.")

def verify_requirements():
    generate_requirements()
    req_file = "requirements.txt"
    try:
        with open(req_file, 'r') as f:
            requirements = [line.strip().split('==')[0].split('>=')[0] 
                            for line in f if line.strip() and not line.startswith('#')]
        installed = {dist.metadata['Name'].lower() for dist in importlib.metadata.distributions()}
        missing = [req for req in requirements if req.lower() not in installed]
        if missing:
            print(f"Installing missing packages: {', '.join(missing)}.")
            subprocess.check_call([sys.executable, "-m", "pip", "install", *missing])
        else:
            print("All requirements are satisfied.")
    except Exception as e:
        print(f"Error verifying requirements: {e}")
    
def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin() != 0
    except Exception:
        return False

def elevate_and_install(install_cmd):
    cmd_str = " ".join(install_cmd)
    ps_cmd = f"Start-Process {cmd_str} -Verb RunAs -Wait"
    
    try:
        subprocess.run(["powershell", "-Command", ps_cmd], check=True)
        return True
    except subprocess.CalledProcessError:
        return False

def check_and_install_pandoc():
    if shutil.which("pandoc"):
        print("Pandoc is already installed.")
        return True
    
    print("Pandoc not found. Requesting elevation for installation...")
    
    installers = {
        "winget": ["winget", "install", "--id", "JohnMacFarlane.Pandoc", "--source", "winget"],
        "choco": ["choco", "install", "pandoc", "-y"],
        "scoop": ["scoop", "install", "pandoc"]
    }
    
    for name, cmd in installers.items():
        if shutil.which(name):
            print(f"Attempting installation via {name}...")
            
            if name in ["winget", "choco"]:
                if elevate_and_install(cmd):
                    print(f"Pandoc installed successfully via {name}.")
                    return True
            else:
                try:
                    subprocess.run(cmd, check=True)
                    return True
                except subprocess.CalledProcessError:
                    continue
            
    return False