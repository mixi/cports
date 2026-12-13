pkgname = "s6-linux-utils"
pkgver = "2.6.4.1"
pkgrel = 0
build_style = "configure"
configure_args = [
    "--prefix=/usr",
    "--sysconfdir=/etc",
    "--libexecdir=/usr/lib",
    "--disable-allstatic",
    "--disable-rpath",
    "--enable-pkgconfig",
    "--enable-shared",
    "--with-pkgconfig",
]
hostmakedepends = ["pkgconf"]
makedepends = ["execline-devel", "linux-headers", "skalibs-devel"]
pkgdesc = "Set of minimalistic Linux-specific system utilities"
license = "ISC"
url = f"https://skarnet.org/software/{pkgname}"
source = f"{url}/{pkgname}-{pkgver}.tar.gz"
sha256 = "16e1a5b5a2b4a98674b4a9719612adb79588e3c20c4083360278ea38f2d32129"
hardening = ["!vis", "!cfi"]
# no tests
options = ["!check"]


def post_install(self):
    self.install_license("COPYING")
    self.install_files("doc", f"usr/share/doc/{pkgname}", name="html")
