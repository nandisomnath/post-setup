import subprocess

from info import *



command_mapping = {
    'apt': {
        'install': ["sudo", "apt-get", "install", "-y"],
        'update': ["sudo", "apt-get", "update"],
    },
    'dnf': {
        'install': ["sudo", "dnf", "install", "-y"],
        'update': ["sudo", "dnf", "makecache"],
    },
    'yum': {
        'install': ["sudo", "yum", "install", "-y"],
        'update': ["sudo", "yum", "makecache"],
    },

    'pacman': {
        'install': ["sudo", "pacman", "-S", "--noconfirm"],
        'update': ["sudo", "pacman", "-Sy"],
    },
    'zypper': {
        'install': ["sudo", "zypper", "install", "-y"],
        'update': ["sudo", "zypper", "refresh"],
    }
}


def apt_install(package_name):
    subprocess.run(command_mapping["apt"]["install"].append(package_name), check=True)

def dnf_install(package_name):
    subprocess.run(command_mapping["dnf"]["install"].append(package_name), check=True)

def yum_install(package_name):
    subprocess.run(command_mapping["yum"]["install"].append(package_name), check=True)

def pacman_install(package_name):
    subprocess.run(command_mapping["pacman"]["install"].append(package_name), check=True)

def zypper_install(package_name):
    subprocess.run(command_mapping["zypper"]["install"].append(package_name), check=True)




# running to setup vscode installation and dnf config for fedora
def vscode_setup():
    vscode_repo_setup = """
    sudo rpm --import https://packages.microsoft.com/keys/microsoft.asc &&
    echo -e "[code]\nname=Visual Studio Code\nbaseurl=https://packages.microsoft.com/yumrepos/vscode\nenabled=1\nautorefresh=1\ntype=rpm-md\ngpgcheck=1\ngpgkey=https://packages.microsoft.com/keys/microsoft.asc" | sudo tee /etc/yum.repos.d/vscode.repo > /dev/null
    """
    subprocess.run(vscode_repo_setup, shell=True, check=True)

    print("Setting up Visual Studio Code installation...")
    installer = Installer(package_names=["code"])
    installer.install()
    setup_dnf()



class Installer:

    def update_repositories(self):
        if self.package_manager == 'apt':
            subprocess.run(command_mapping["apt"]["update"], check=True)
        elif self.package_manager == 'dnf':
            subprocess.run(command_mapping["dnf"]["update"], check=True)
        elif self.package_manager == 'yum':
            subprocess.run(command_mapping["yum"]["update"], check=True)
        elif self.package_manager == 'pacman':
            subprocess.run(command_mapping["pacman"]["update"], check=True)
        elif self.package_manager == 'zypper':
            subprocess.run(command_mapping["zypper"]["update"], check=True)
        else:
            print(f"Unsupported package manager: {self.package_manager}")
    

    def check_environment(self):
        if not self.package_manager:
            print(f"Unsupported distribution: {self.distribution}")
            return False
        return True
    

    def install(self):
        if not self.check_environment():
            return
        
        for package in self.package_names:
            print(f"Installing {package} using {self.package_manager}...")
            try:
                if self.package_manager == 'apt':
                    apt_install(package)
                elif self.package_manager == 'dnf':
                    dnf_install(package)
                elif self.package_manager == 'yum':
                    yum_install(package)
                elif self.package_manager == 'pacman':
                    pacman_install(package)
                elif self.package_manager == 'zypper':
                    zypper_install(package)
                else:
                    print(f"Unsupported package manager: {self.package_manager}")
            except subprocess.CalledProcessError as e:
                print(f"Failed to install {package}: {e}")


    def __init__(self, package_names: list[str]):
        
        #check if linux or not
        if not is_linux():
            print("This script is designed to run on Linux.")
            exit(1)

        self.package_names = package_names
        self.distribution = get_distribution()
        self.package_manager = get_package_manager(self.distribution)
        



# dnf config setup for fedora, faster downloads and better mirrors
def setup_dnf():
    print("Setting up DNF configuration for Fedora...")
    dnf_config = """
[main]
fastestmirror=True
max_parallel_downloads=10
defaultyes=True
"""
    try:
        with open('/etc/dnf/dnf.conf', 'w') as f:
            f.write(dnf_config)
        print("DNF configuration updated successfully.")
    except Exception as e:
        print(f"Error updating DNF configuration: {e}")

