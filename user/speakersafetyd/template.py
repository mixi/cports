pkgname = "speakersafetyd"
pkgver = "3.0.0"
pkgrel = 0
archs = ["aarch64"]
build_style = "cargo"
hostmakedepends = ["cargo-auditable", "libcap-progs", "pkgconf"]
makedepends = ["alsa-lib-devel", "dinit-chimera", "rust-std"]
pkgdesc = "Asahi Linux speaker safety daemon"
license = "GPL-2.0-only"
url = "https://github.com/AsahiLinux/speakersafetyd"
source = f"https://github.com/AsahiLinux/speakersafetyd/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "f83319140e5d2d04dc33f3481bc9710d651d1e9f330512e89ee14874f3154ea0"
file_modes = {
    "usr/bin/speakersafetyd": ("root", "root", 0o755),
}
file_xattrs = {
    "usr/bin/speakersafetyd": {
        "security.capability": "cap_sys_nice+ep",
    },
}
# no tests
options = ["!check"]


def install(self):
    self.install_bin(f"target/{self.profile.triplet}/release/speakersafetyd")
    self.install_sysusers(self.files_path / "sysusers.conf")
    self.install_service(self.files_path / "speakersafetyd", enable=True)
    self.install_file("95-speakersafetyd.rules", "usr/lib/udev/rules.d")
    self.install_files("conf", "usr/share", name="speakersafetyd")
