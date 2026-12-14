pkgname = "s6-networking"
pkgver = "2.8.0.1"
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
makedepends = ["libretls-devel", "s6-devel", "s6-dns-devel", "skalibs-devel"]
pkgdesc = "Suite of small networking utilities for Unix systems"
license = "ISC"
url = f"https://skarnet.org/software/{pkgname}"
source = f"{url}/{pkgname}-{pkgver}.tar.gz"
sha256 = "6f011c33ba0586ce58feee0cf854a0b087e9082fdbd24abb786148463830f341"
hardening = ["!vis", "!cfi"]
# no tests
options = ["!check"]


def post_install(self):
    self.install_license("COPYING")
    self.install_files("doc", f"usr/share/doc/{pkgname}", name="html")


@split("devel")
def _(self):
    return self.default_devel()
