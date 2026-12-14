pkgname = "s6-linux-init"
pkgver = "1.2.0.2"
pkgrel = 0
build_style = "configure"
configure_args = [
    "--prefix=/usr",
    "--sysconfdir=/etc",
    "--libexecdir=/usr/lib",
    f"--skeldir=/usr/share/{pkgname}/skel",
    "--disable-allstatic",
    "--disable-rpath",
    "--enable-pkgconfig",
    "--enable-shared",
    "--with-pkgconfig",
]
hostmakedepends = ["pkgconf"]
makedepends = ["execline-devel", "linux-headers", "s6-devel", "skalibs-devel"]
pkgdesc = "Set of minimalistic tools used to create a s6-based init system"
license = "ISC"
url = f"https://skarnet.org/software/{pkgname}"
source = f"{url}/{pkgname}-{pkgver}.tar.gz"
sha256 = "6fad014da162c0c81924197c57d16e1a75c133b34a20e423431a1b741e907b1d"
hardening = ["!vis", "!cfi"]
# no tests
options = ["!check"]


def post_install(self):
    self.install_license("COPYING")
    self.install_files("doc", f"usr/share/doc/{pkgname}", name="html")


@split("devel")
def _(self):
    return self.default_devel()
