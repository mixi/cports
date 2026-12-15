pkgname = "mblaze"
pkgver = "1.4"
pkgrel = 0
build_style = "makefile"
hostmakedepends = ["perl"]  # prove for make check
pkgdesc = (
    "Set of Unix utilities for processing and interacting with mail messages"
)
license = "CC0-1.0"
url = "https://git.vuxu.org/mblaze/about"
source = f"https://git.vuxu.org/mblaze/snapshot/{pkgname}-{pkgver}.tar.gz"
sha256 = "7bb6f2b3f9e31963e3d38c3f4a0a07ae67190b131712f4f94bf37fb87f98a41b"
hardening = ["vis", "cfi"]


def post_install(self):
    self.install_license("COPYING")
