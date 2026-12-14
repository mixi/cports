pkgname = "tipidee"
pkgver = "0.0.8.0"
pkgrel = 0
build_style = "configure"
configure_args = [
    "--prefix=/usr",
    "--libexecdir=/usr/lib",
    "--sysconfdir=/etc",
    "--disable-allstatic",
    "--disable-rpath",
    "--enable-pkgconfig",
    "--enable-shared",
    "--with-pkgconfig",
]
hostmakedepends = ["pkgconf"]
makedepends = ["skalibs-devel"]
pkgdesc = "Web server supporting HTTP 1.0 and 1.1"
license = "ISC"
url = f"https://skarnet.org/software/{pkgname}"
source = f"{url}/{pkgname}-{pkgver}.tar.gz"
sha256 = "1a396533662ac70bc2b0a0b8c65616ffa7fa201508859300ebb9ad33cda6102d"
hardening = ["!vis", "!cfi"]
# no tests
options = ["!check"]


def post_install(self):
    self.install_license("COPYING")
    self.install_files("doc", f"usr/share/doc/{pkgname}", name="html")
    self.install_files("examples", f"usr/share/doc/{pkgname}")


@split("devel")
def _(self):
    # tipidee-config must remain in the main package
    return [
        "usr/include",
        "usr/lib/pkgconfig",
        "usr/lib/*.a",
        "usr/lib/*.so",
    ]
