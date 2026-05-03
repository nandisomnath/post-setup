import os
import sys



def is_linux():
    # Check if the current platform is Linux
    return sys.platform.startswith('linux')

def get_distribution():
    # Get the Linux distribution information
    try:
        with open('/etc/os-release') as f:
            lines = f.readlines()
            for line in lines:
                if line.startswith('PRETTY_NAME'):
                    return line.split('=')[1].strip().strip('"')
    except Exception as e:
        print(f"Error reading distribution information: {e}")
        return "Unknown"
    

def get_architecture():
    # Get the system architecture
    return os.uname().machine


package_managers = {
    'debian': 'apt',
    'ubuntu': 'apt',
    'fedora': 'dnf',
    'centos': 'yum',
    'arch': 'pacman',
    'manjaro': 'pacman',
    'opensuse': 'zypper',
    'alpine': 'apk',
}

def get_package_manager(distribution):
    # Determine the package manager based on the distribution
    for key in package_managers:
        if key in distribution.lower():
            return package_managers[key]
    return "Unknown"
