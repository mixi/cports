pkgname = "skalibs"
pkgver = "2.16.0.0"
pkgrel = 0
build_style = "configure"
configure_args = [
    "--prefix=/usr",
    "--sysconfdir=/etc",
    "--libexecdir=/usr/lib",
    "--disable-rpath",
    "--enable-pkgconfig",
    # not autodetected when cross compiling
    "--with-sysdep-devurandom=yes",
    "--with-sysdep-posixspawnearlyreturn=no",
    "--with-sysdep-procselfexe=/proc/self/exe",
    "--with-sysdep-selectinfinite=yes",
]
hostmakedepends = ["pkgconf"]
pkgdesc = "Central library for all software at skarnet.org"
license = "ISC"
url = f"https://skarnet.org/software/{pkgname}"
source = f"{url}/{pkgname}-{pkgver}.tar.gz"
sha256 = "90a3deda94a40d7d6a4495fe6feaf91c0185e0428d59cbd150a1a468741269aa"
hardening = ["!vis", "!cfi"]
# no tests
options = ["!check"]


def post_install(self):
    self.install_license("COPYING")
    self.install_files("doc", f"usr/share/doc/{pkgname}", name="html")


@split("devel")
def _(self):
    return self.default_devel()
