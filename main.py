#!/usr/bin/env python3

import os

from linux import *




def install_packages():
    print("Installing necessary packages...")

    # common packages for all distributions
    print("Installing common packages...")
    Installer(package_names=[
        "git",
        "curl",
        "vim",
        "vlc",
        "easyeffects",
        "vlc",
    ]).install()
    
    # define fedora specific rpmfusion packages
    if get_distribution() == "Fedora":
        print("Setting dnf configuration for Fedora...")
        setup_dnf()

        print("Installing Fedora specific packages...")
        print("Setting up RPM Fusion repositories...")
        rpmfusion_repo_setup = """
        sudo dnf install https://mirrors.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm https://mirrors.rpmfusion.org/nonfree/fedora/rpmfusion-nonfree-release-$(rpm -E %fedora).noarch.rpm
        """
        subprocess.run(rpmfusion_repo_setup, check=True, shell=True)

        # install ffmpeg and other multimedia packages from rpmfusion
        Installer(package_names=[
            "ffmpeg",
            "intel-media-driver"
        ]).install()

    # Example: os.system("apt-get update && apt-get install -y package-name")
    # You can add actual package installation commands here based on your requirements.
    print("Packages installed successfully!")


basic_packages = [
    "code",
    "ffmpeg",
    "gstreamer1.0-plugins-bad",
    "gstreamer1.0-plugins-ugly",
    "gstreamer1.0-libav",
    "libavcodec-extra",
    "libavformat-extra",
    "libavutil-extra",
    "libavfilter-extra",
    "libavresample-extra",
    "vlc",
    "easyeffects",
    "lsp-plugins",
    "calf"
]

def main():
    print("Running post-installation script for Linux...")
    install_packages()
    print("Post-installation tasks completed successfully!")




if __name__ == "__main__":
    # getting root privileges for installation
    if os.geteuid() != 0:
        print("This script requires root privileges. Please run with sudo.")
        exit(1)
        
    main()

