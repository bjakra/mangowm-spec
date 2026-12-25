# RPM packaging for mango, written from upstream meson.build.
# This spec file is licensed under MIT (see LICENSE in this repository).

%global forgeurl https://github.com/mangowm/mango

Name:           mangowm
Version:        0.19.22
Release:        1%{?dist}
Summary:        Practical and powerful Wayland compositor built on dwl

# mango: GPL-3.0-or-later; parts derived from dwm/sway (MIT) and tinywl (CC0-1.0)
License:        GPL-3.0-or-later AND MIT AND CC0-1.0
URL:            %{forgeurl}
Source0:        %{forgeurl}/archive/refs/tags/%{version}.tar.gz#/mango-%{version}.tar.gz

# Resize floating windows that outgrow their size hints (clipped polkit dialogs)
Patch0:         mango-floating-size-hints.patch

BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  pkgconfig(wayland-server) >= 1.23.1
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(wlroots-0.20)
BuildRequires:  pkgconfig(scenefx-0.5)
BuildRequires:  pkgconfig(libinput) >= 1.27.1
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(pixman-1)
BuildRequires:  pkgconfig(libpcre2-8)
BuildRequires:  pkgconfig(libcjson)
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-icccm)
BuildRequires:  pkgconfig(xcb-randr)
BuildRequires:  systemd-rpm-macros

# mango-portals.conf prefers the gtk portal, wlr for screencast/screenshot
Recommends:     xdg-desktop-portal-gtk
Recommends:     xdg-desktop-portal-wlr
Recommends:     xorg-x11-server-Xwayland

%description
Mango is a lightweight, high-performance tiling Wayland compositor built on
dwl, using SceneFX for smooth animations, blur, shadows and rounded corners.

%prep
%autosetup -p1 -n mango-%{version}

%build
%meson -Dxwayland=enabled
%meson_build

%install
%meson_install

%files
%license LICENSE
%doc README.md
%{_bindir}/mango
%{_bindir}/mmsg
%{_bindir}/mangonag
%{_datadir}/wayland-sessions/mango.desktop
%{_datadir}/xdg-desktop-portal/mango-portals.conf
%{_mandir}/man1/mmsg.1*
%{_mandir}/man1/mangonag.1*
%dir %{_sysconfdir}/mango
%config(noreplace) %{_sysconfdir}/mango/config.conf
%config(noreplace) %{_sysconfdir}/mango/config.toml
%{_userunitdir}/mango-session.target

%changelog
* Fri Dec 25 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.22-1
- Update to 0.19.22

* Thu Dec 24 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.21-1
- Update to 0.19.21

* Wed Dec 23 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.20-1
- Update to 0.19.20

* Sun Dec 20 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.19-1
- Update to 0.19.19

* Sat Dec 19 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.18-1
- Update to 0.19.18

* Thu Dec 17 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.17-1
- Update to 0.19.17

* Wed Dec 16 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.16-1
- Update to 0.19.16

* Sun Dec 13 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.15-1
- Update to 0.19.15

* Thu Dec 10 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.14-1
- Update to 0.19.14

* Tue Dec 08 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.13-1
- Update to 0.19.13

* Tue Dec 08 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.12-1
- Update to 0.19.12

* Sun Dec 06 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.11-1
- Update to 0.19.11

* Sat Dec 05 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.10-1
- Update to 0.19.10

* Thu Dec 03 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.9-1
- Update to 0.19.9

* Wed Dec 02 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.8-1
- Update to 0.19.8

* Tue Dec 01 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.7-1
- Update to 0.19.7

* Mon Nov 30 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.6-1
- Update to 0.19.6

* Sun Nov 29 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.5-1
- Update to 0.19.5

* Sat Nov 28 2026 bjakra <87858321+bjakra@users.noreply.github.com> - 0.19.4-2
- Resize floating windows that outgrow their size hints (fixes clipped polkit
  dialogs)

* Sat Nov 28 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.19.4-1
- Update to 0.19.4

* Fri Nov 27 2026 bjakra <87858321+bjakra@users.noreply.github.com> - 0.19.3-1
- Initial package (0.19.3)
