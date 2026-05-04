"""Fedora Linux distribution information.
Post setup for Fedora Linux distribution.
"""

import subprocess as sp
import utils


def dnf_install_package(package_name):
    print(f"Installing {package_name}...")
    sp.run(["dnf", "install", "-y", package_name], check=True)



def fedora_post_setup():
    # check the distribution 
    if not utils.get_distribution().lower() == "fedora":
        raise RuntimeError("This class is only for Fedora Linux distribution.")
    
    # setting repositories
    rpm_fusion_repositories = [
        "https://download1.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm",
        "https://download1.rpmfusion.org/nonfree/fedora/rpmfusion-nonfree-release-$(rpm -E %fedora).noarch.rpm"
    ]
    for repo in rpm_fusion_repositories:
        sp.run(["dnf", "install", "-y", repo], check=True)

    # sudo dnf config-manager setopt fedora-cisco-openh264.enabled=1
    sp.run(["dnf", "config-manager", "setopt", "fedora-cisco-openh264.enabled=1"], check=True)  


    vscode_repository = "https://packages.microsoft.com/yumrepos/vscode"
    sp.run(["rpm", "--import", "https://packages.microsoft.com/keys/microsoft.asc"], check=True)
    sp.run(["sh", "-c", f'echo -e "[code]\nname=Visual Studio Code\nbaseurl={vscode_repository}\nenabled=1\ngpgcheck=1\ngpgkey=https://packages.microsoft.com/keys/microsoft.asc" > /etc/yum.repos.d/vscode.repo'], check=True)   


    # refresh cache
    sp.run(["dnf", "update", "-y"], check=True)


    # installing ffmpeg and codecs
    dnf_install_package("intel-media-driver")
    sp.run(["dnf", "swap", "ffmpeg-free", "ffmpeg", "--allowerasing", "-y"], check=True)
    sp.run(["dnf", "update", "@multimedia", "--setopt=install_weak_deps=False", "--exclude=PackageKit-gstreamer-plugin", "-y"], check=True)

    # installing vscode
    dnf_install_package("code")