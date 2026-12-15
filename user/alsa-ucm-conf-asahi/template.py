pkgname = "alsa-ucm-conf-asahi"
pkgver = "10"
pkgrel = 0
archs = ["aarch64"]
depends = ["alsa-ucm-conf"]
pkgdesc = "Alsa UCM configuration for Asahi Linux"
license = "BSD-3-Clause"
url = "https://github.com/AsahiLinux/alsa-ucm-conf-asahi"
source = f"https://github.com/AsahiLinux/alsa-ucm-conf-asahi/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "4cbf77e7113dbe3981c1aa271bc12f30c8af1ac3326db8e261ee8aa25cf37295"


def install(self):
    self.install_files("ucm2", "usr/share/alsa")
    self.install_license("LICENSE.asahi")
