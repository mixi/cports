pkgname = "s6"
pkgver = "2.15.1.1"
pkgrel = 0
build_style = "configure"
configure_args = [
    "--prefix=/usr",
    "--sysconfdir=/etc",
    "--libexecdir=/usr/lib",
    "--disable-allstatic",
    "--disable-rpath",
    "--enable-execline",
    "--enable-pkgconfig",
    "--enable-shared",
    "--with-pkgconfig",
]
hostmakedepends = ["pkgconf"]
makedepends = ["execline-devel", "skalibs-devel"]
pkgdesc = "Suite of programs for process supervision"
license = "ISC"
url = f"https://skarnet.org/software/{pkgname}"
source = f"{url}/{pkgname}-{pkgver}.tar.gz"
sha256 = "62080839eb5b04d51efd4ef6e7b43e29b5d0576efce9eb319ace32ea90c05931"
hardening = ["!vis", "!cfi"]
# no tests
options = ["!check"]


def post_install(self):
    self.install_license("COPYING")
    self.install_files("doc", f"usr/share/doc/{pkgname}", name="html")


@split("devel")
def _(self):
    return self.default_devel()
