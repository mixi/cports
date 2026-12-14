pkgname = "s6-rc"
pkgver = "0.8.0.2"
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
makedepends = ["execline-devel", "s6-devel", "skalibs-devel"]
pkgdesc = "Service manager for s6-based systems"
license = "ISC"
url = f"https://skarnet.org/software/{pkgname}"
source = f"{url}/{pkgname}-{pkgver}.tar.gz"
sha256 = "2fc0fcfe1e74b404b132a978eb316668c8bcdbc1104b3b0fe702a3d2d76caef5"
hardening = ["!vis", "!cfi"]
# no tests
options = ["!check"]


def post_install(self):
    self.install_license("COPYING")
    self.install_files("doc", f"usr/share/doc/{pkgname}", name="html")
    self.install_files("examples", f"usr/share/doc/{pkgname}")


@split("devel")
def _(self):
    return self.default_devel()
