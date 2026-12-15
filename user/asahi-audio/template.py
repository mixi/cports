pkgname = "asahi-audio"
pkgver = "5.0"
pkgrel = 0
archs = ["aarch64"]
build_style = "makefile"
depends = [
    "alsa-ucm-conf-asahi",
    "bankstown",
    "lsp-plugins-lv2",
    "pipewire",
    "speakersafetyd",
    "triforce",
    "wireplumber",
]
pkgdesc = "Asahi Linux userspace audio configuration"
license = "GPL-2.0-only"
url = "https://github.com/AsahiLinux/asahi-audio"
source = f"https://github.com/AsahiLinux/asahi-audio/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "e3c0cf3ff4ccfd2d79260cd2d42a6ec992f3fdbf469a6dc0ecade8ade2d0c9ba"
# no tests
options = ["!check"]
