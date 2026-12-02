#
# Conditional build:
%bcond_without	apidocs	# API documentation

%define	translations_version	6.8.2
%define	cinnamon_desktop_ver	2.4.0
%define	cinnamon_menus_ver	4.8.0
%define	cjs_ver			139.9
%define	gcr_ver			3.7.5
%define	glib_ver		1:2.79.2
%define	muffin_ver		6.8.0
Summary:	Window management and application launching for Cinnamon
Summary(pl.UTF-8):	Zarządzanie oknami i uruchamianie aplikacji dla środowiska Cinnamon
Name:		cinnamon
Version:	6.8.4
Release:	1
License:	GPL v2+ and LGPL v2+
Group:		X11/Applications
#Source0Download: https://github.com/linuxmint/Cinnamon/tags
Source0:	https://github.com/linuxmint/Cinnamon/archive/%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	717c42bdec44527592ab19833f80686c
#Source1Download: https://github.com/linuxmint/cinnamon-translations/tags
Source1:	https://github.com/linuxmint/cinnamon-translations/archive/%{translations_version}/cinnamon-translations-%{translations_version}.tar.gz
# Source1-md5:	c9e8d97a5e2a6c37e085873d79a87fbe
Source2:	polkit-%{name}-authentication-agent-1.desktop
Source3:	%{name}-common.gschema.override
Source4:	%{name}-apps.gschema.override
Patch0:		background.patch
Patch1:		autostart.patch
Patch2:		%{name}-gtkdoc.patch
Patch3:		set_wheel.patch
Patch4:		fix_path.patch
Patch5:		revert_25aef37.patch
Patch6:		%{name}-menu.patch
Patch7:		default_panal_launcher.patch
URL:		https://github.com/linuxmint/Cinnamon
BuildRequires:	NetworkManager-devel >= 2:1.10.4
BuildRequires:	OpenGL-devel
BuildRequires:	at-spi2-atk-devel >= 2.0
BuildRequires:	at-spi2-core-devel >= 2.0
# cairo-xlib
BuildRequires:	cairo-devel
BuildRequires:	cinnamon-desktop-devel >= %{cinnamon_desktop_ver}
BuildRequires:	cinnamon-menus-devel >= %{cinnamon_menus_ver}
BuildRequires:	cjs-devel >= %{cjs_ver}
BuildRequires:	dbus-devel
BuildRequires:	desktop-file-utils
BuildRequires:	gcr-devel >= %{gcr_ver}
BuildRequires:	gettext-tools
BuildRequires:	glib2-devel >= %{glib_ver}
BuildRequires:	gtk+3-devel >= 3.12.0
BuildRequires:	gtk4-devel >= 4.18
BuildRequires:	gtk4-layer-shell-devel >= 1.0.0
# for screencast recorder functionality
BuildRequires:	gstreamer-devel >= 1.0
BuildRequires:	gtk-doc >= 1.15
BuildRequires:	intltool >= 0.40
BuildRequires:	libsecret-devel >= 0.18
BuildRequires:	libxml2-devel >= 2.0
BuildRequires:	meson >= 0.64.0
BuildRequires:	muffin-devel >= %{muffin_ver}
BuildRequires:	ninja >= 1.5
BuildRequires:	pam-devel
BuildRequires:	pkgconfig >= 1:0.22
BuildRequires:	polkit-devel >= 0.100
BuildRequires:	python3 >= 1:3.2
BuildRequires:	python3-libsass
BuildRequires:	rpm-build >= 4.6
BuildRequires:	rpmbuild(macros) >= 2.042
BuildRequires:	xapps-devel >= 2.6.0
BuildRequires:	xdotool-devel
BuildRequires:	xorg-lib-libX11-devel
BuildRequires:	xorg-lib-libXcomposite-devel
BuildRequires:	xorg-lib-libXext-devel
BuildRequires:	xorg-lib-libXfixes-devel
Requires:	NetworkManager-libs%{?_isa} >= 2:1.10.4
Requires:	gcr-libs%{?_isa} >= %{gcr_ver}
Requires:	glib2%{?_isa} >= %{glib_ver}
Requires:	gtk+3%{?_isa} >= 3.12.0
Requires:	gtk4%{?_isa} >= 4.18
Requires:	gtk4-layer-shell%{?_isa} >= 1.0.0
Requires:	muffin%{?_isa} >= %{muffin_ver}
# needed for loading SVG's via gdk-pixbuf
Requires:	librsvg%{?_isa} >= 2.0
Requires:	polkit >= 0.100
# required by polkit-cinnamon-authentication-agent-1.desktop
Requires:	polkit-gnome
# wrapper script uses to restart old GNOME session if run --replace
# from the command line
Requires:	python3-pygobject3 >= 3.0
# through UPowerGlib typelib
Requires:	upower
# needed for session files
Requires:	cinnamon-session >= 6.8
# needed for schemas
Requires:	at-spi2-atk
# through Caribou typelib; needed for on-screen keyboard
Requires:	caribou
# needed for the user menu
Requires:	accountsservice-libs%{?_isa}
Requires:	cinnamon-control-center
Requires:	cinnamon-nemo
# cinnamon-settings/cinnamon-settings.py, "Languages" and "Input Method"; but it's too heavily bound to apt
#Requires:	mintlocale
Requires:	python3-dbus
Requires:	python3-pexpect
Requires:	python3-pillow
Requires:	python3-pygobject3
# or python3-pam; needed for settings (cinnamon-settings/modules/cs_user.py)
Requires:	python3-pam
# RequiredComponents in the session files
Requires:	cinnamon-screensaver >= 6.8

# needed for theme overrides
Requires:	gnome-backgrounds

# required for keyboard applet
Requires:	gucharmap

# required for looking glass
Requires:	python3-pyinotify

# metacity is needed as fallback for cinnamon
Suggests:	metacity
# mate-panel > gnome-panel > tint2
Suggests:	gnome-panel
Suggests:	mate-panel
Suggests:	tint2

Provides:	desktop-notification-daemon
Obsoletes:	cinnamon-2d < 2.4
Obsoletes:	cinnamon-menu-editor < 2.4
Obsoletes:	cinnamon-settings < 2.4
Obsoletes:	cinnamon-translations < 4
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Cinnamon is a Linux desktop which provides advanced innovative
features and a traditional user experience.

The desktop layout is similar to Gnome 2. The underlying technology is
forked from Gnome Shell. The emphasis is put on making users feel at
home and providing them with an easy to use and comfortable desktop
experience.

%description -l pl.UTF-8
Cinnamon to środowisko graficzne dla Linuksa zapewniające
zaawansowane, innowacyjne możliwości i tradycyjną obsługę.

Układ jest podobny do Gnome 2. Implementacja wywodzi się z powłoki
Gnome Shell. Nacisk położony jest na to, aby użytkownicy czuli się jak
w domu, oraz żeby zapewnić im łatwe w użyciu i wygodne środowisko.

%package apidocs
Summary:	API documentation for Cinnamon desktop
Summary(pl.UTF-8):	Dokumentacja API środowiska Cinnamon
Group:		Documentation
BuildArch:	noarch

%description apidocs
API documentation for Cinnamon desktop.

%description apidocs -l pl.UTF-8
Dokumentacja API środowiska Cinnamon.

%prep
%setup -q -a1
%patch -P0 -p1
%patch -P1 -p1
%patch -P2 -p1
%patch -P3 -p1
%patch -P4 -p1
%patch -P5 -p1
%patch -P6 -p1
%patch -P7 -p1

# cleanup backups after patching
find '(' -name '*~' -o -name '*.orig' ')' -print0 | xargs -0 -r -l512 rm -f

%build
%meson \
	--default-library=shared \
	%{?with_apidocs:-Ddocs=true}

%meson_build

%{__make} -C cinnamon-translations-%{translations_version}

%install
rm -rf $RPM_BUILD_ROOT

%meson_install

install -Dp %{SOURCE3} $RPM_BUILD_ROOT%{_datadir}/glib-2.0/schemas/cinnamon-common.gschema.override
install -Dp %{SOURCE4} $RPM_BUILD_ROOT%{_datadir}/glib-2.0/schemas/cinnamon-apps.gschema.override

# install polkit autostart desktop file
%{__sed} -e 's,@libexecdir@,%{_libexecdir},' %{SOURCE2} >$RPM_BUILD_ROOT%{_desktopdir}/polkit-cinnamon-authentication-agent-1.desktop

desktop-file-validate $RPM_BUILD_ROOT%{_desktopdir}/cinnamon.desktop
desktop-file-validate $RPM_BUILD_ROOT%{_desktopdir}/cinnamon-wayland.desktop
desktop-file-validate $RPM_BUILD_ROOT%{_desktopdir}/cinnamon-settings*.desktop
desktop-file-validate $RPM_BUILD_ROOT%{_desktopdir}/cinnamon-menu-editor.desktop
desktop-file-validate $RPM_BUILD_ROOT%{_desktopdir}/polkit-cinnamon-authentication-agent-1.desktop

%py3_comp $RPM_BUILD_ROOT%{py3_sitescriptdir}/cinnamon
%py3_ocomp $RPM_BUILD_ROOT%{py3_sitescriptdir}/cinnamon

# no headers
%{__rm} -r $RPM_BUILD_ROOT%{_datadir}/cinnamon/{Cinnamon-0.1,CinnamonBg-1.0,St-1.0}.gir
# program removed in 6.8.x
%{__rm} $RPM_BUILD_ROOT%{_mandir}/man1/cinnamon-screensaver-lock-dialog.1

# to fix man page brp check (note: do not package)
touch $RPM_BUILD_ROOT%{_mandir}/man1/cinnamon-session.1

cd cinnamon-translations-%{translations_version}
for f in usr/share/locale/*/LC_MESSAGES/%{name}.mo ; do
	install -Dp "$f" "$RPM_BUILD_ROOT/$f"
done
cd ..

# not supported by glibc (as of 2.39)
%{__rm} -r $RPM_BUILD_ROOT%{_localedir}/{ie,frp,jv,ksw,lmo,mo,nap,rue,qu,sco}
# almost empty version of nb(?) under withdrawn code
%{__rm} -r $RPM_BUILD_ROOT%{_localedir}/no

%find_lang %{name}

%clean
rm -rf $RPM_BUILD_ROOT

%post
%update_icon_cache hicolor

%postun
if [ $1 -eq 0 ]; then
	%update_icon_cache hicolor
	%glib_compile_schemas
fi

%posttrans
%update_icon_cache hicolor
%glib_compile_schemas

%files -f %{name}.lang
%defattr(644,root,root,755)
%doc AUTHORS README.rst debian/changelog
%attr(755,root,root) %{_bindir}/cinnamon
%attr(755,root,root) %{_bindir}/cinnamon-calendar-server
%attr(755,root,root) %{_bindir}/cinnamon-dbus-command
%attr(755,root,root) %{_bindir}/cinnamon-desktop-editor
%attr(755,root,root) %{_bindir}/cinnamon-file-dialog
%attr(755,root,root) %{_bindir}/cinnamon-install-spice
%attr(755,root,root) %{_bindir}/cinnamon-json-makepot
%attr(755,root,root) %{_bindir}/cinnamon-keyboard-display
%attr(755,root,root) %{_bindir}/cinnamon-killer-daemon
%attr(755,root,root) %{_bindir}/cinnamon-launcher
%attr(755,root,root) %{_bindir}/cinnamon-looking-glass
%attr(755,root,root) %{_bindir}/cinnamon-menu-editor
%attr(755,root,root) %{_bindir}/cinnamon-preview-gtk-theme
%attr(755,root,root) %{_bindir}/cinnamon-screensaver-command
%attr(755,root,root) %{_bindir}/cinnamon-screenshot
%attr(755,root,root) %{_bindir}/cinnamon-session-cinnamon
%attr(755,root,root) %{_bindir}/cinnamon-settings
%attr(755,root,root) %{_bindir}/cinnamon-settings-users
%attr(755,root,root) %{_bindir}/cinnamon-slideshow
%attr(755,root,root) %{_bindir}/cinnamon-spice-updater
%attr(755,root,root) %{_bindir}/cinnamon-subprocess-wrapper
%attr(755,root,root) %{_bindir}/cinnamon-unlock-desktop
%attr(755,root,root) %{_bindir}/cinnamon-xlet-makepot
%attr(755,root,root) %{_bindir}/cinnamon2d
%attr(755,root,root) %{_bindir}/xlet-about-dialog
%attr(755,root,root) %{_bindir}/xlet-settings
%dir %{_libdir}/cinnamon
%{_libdir}/cinnamon/libcinnamon.so
%{_libdir}/cinnamon/libcinnamon-bg.so
%{_libdir}/cinnamon/libst.so
%{_libdir}/cinnamon/Cinnamon-0.1.typelib
%{_libdir}/cinnamon/CinnamonBg-1.0.typelib
%{_libdir}/cinnamon/St-1.0.typelib
%attr(755,root,root) %{_libexecdir}/cinnamon-background-daemon
%attr(755,root,root) %{_libexecdir}/cinnamon-backup-locker
%attr(755,root,root) %{_libexecdir}/cinnamon-calendar-server.py
%attr(755,root,root) %{_libexecdir}/cinnamon-hotplug-sniffer
%attr(755,root,root) %{_libexecdir}/cinnamon-perf-helper
%attr(755,root,root) %{_libexecdir}/cinnamon-screensaver-pam-helper
%{py3_sitescriptdir}/cinnamon
%config(noreplace) %verify(not md5 mtime size) /etc/pam.d/cinnamon
/etc/xdg/menus/cinnamon-applications-merged
/etc/xdg/menus/cinnamon-applications.menu
%{systemduserunitdir}/cinnamon-background-daemon.service
%dir %{_datadir}/cinnamon
%{_datadir}/cinnamon/applets
%{_datadir}/cinnamon/bumpmaps
%{_datadir}/cinnamon/cinnamon-desktop-editor
%dir %{_datadir}/cinnamon/cinnamon-keyboard-display
%attr(755,root,root) %{_datadir}/cinnamon/cinnamon-keyboard-display/cinnamon-keyboard-display.py
%{_datadir}/cinnamon/cinnamon-keyboard-display/*.json
%{_datadir}/cinnamon/cinnamon-keyboard-display/*.ui
%{_datadir}/cinnamon/cinnamon-looking-glass
%{_datadir}/cinnamon/cinnamon-menu-editor
%dir %{_datadir}/cinnamon/cinnamon-screensaver-command
%attr(755,root,root) %{_datadir}/cinnamon/cinnamon-screensaver-command/cinnamon-screensaver-command.py
%{_datadir}/cinnamon/cinnamon-screenshot
%{_datadir}/cinnamon/cinnamon-settings-users
%dir %{_datadir}/cinnamon/cinnamon-settings
%{_datadir}/cinnamon/cinnamon-settings/bin
%{_datadir}/cinnamon/cinnamon-settings/graphics
%{_datadir}/cinnamon/cinnamon-settings/modules
%attr(755,root,root) %{_datadir}/cinnamon/cinnamon-settings/cinnamon-settings.py
%attr(755,root,root) %{_datadir}/cinnamon/cinnamon-settings/xlet-settings.py
%{_datadir}/cinnamon/cinnamon-settings/config.py
%{_datadir}/cinnamon/cinnamon-settings/icons
%{_datadir}/cinnamon/cinnamon-settings/*.svg
%{_datadir}/cinnamon/cinnamon-settings/*.ui
%{_datadir}/cinnamon/cinnamon-slideshow
%{_datadir}/cinnamon/desklets
%{_datadir}/cinnamon/faces
%{_datadir}/cinnamon/js
%{_datadir}/cinnamon/sounds
%{_datadir}/cinnamon/theme
%{_datadir}/cinnamon/thumbnails
%{_datadir}/cinnamon/cinnamon-osk-layouts.gresource
%dir %{_datadir}/cinnamon-session/sessions
%{_datadir}/cinnamon-session/sessions/cinnamon.session
%{_datadir}/cinnamon-session/sessions/cinnamon-wayland.session
%{_datadir}/dbus-1/services/org.Cinnamon.Background.service
%{_datadir}/dbus-1/services/org.Cinnamon.HotplugSniffer.service
%{_datadir}/dbus-1/services/org.Cinnamon.Melange.service
%{_datadir}/dbus-1/services/org.Cinnamon.Slideshow.service
%{_datadir}/dbus-1/services/org.cinnamon.BackupLocker.service
%{_datadir}/dbus-1/services/org.cinnamon.CalendarServer.service
%{_datadir}/desktop-directories/cinnamon-*.directory
%{_datadir}/glib-2.0/schemas/cinnamon-apps.gschema.override
%{_datadir}/glib-2.0/schemas/cinnamon-common.gschema.override
%{_datadir}/glib-2.0/schemas/org.cinnamon.gestures.gschema.xml
%{_datadir}/glib-2.0/schemas/org.cinnamon.gschema.xml
%{_datadir}/polkit-1/actions/org.cinnamon.settings-users.policy
%{_datadir}/wayland-sessions/cinnamon-wayland.desktop
%{_datadir}/xdg-desktop-portal/x-cinnamon-portals.conf
%{_datadir}/xsessions/cinnamon.desktop
%{_desktopdir}/cinnamon-keyboard-display.desktop
%{_desktopdir}/cinnamon-killer-daemon.desktop
%{_desktopdir}/cinnamon-menu-editor.desktop
%{_desktopdir}/cinnamon-onscreen-keyboard.desktop
%{_desktopdir}/cinnamon-screenshot.desktop
%{_desktopdir}/cinnamon-settings*.desktop
%{_desktopdir}/cinnamon-wayland.desktop
%{_desktopdir}/cinnamon.desktop
%{_desktopdir}/polkit-cinnamon-authentication-agent-1.desktop
%{_iconsdir}/hicolor/24x24/actions/cinnamon-hc-*-click.png
%{_iconsdir}/hicolor/scalable/actions/cinnamon-caps-lock-*symbolic.svg
%{_iconsdir}/hicolor/scalable/actions/cinnamon-num-lock-*symbolic.svg
%{_iconsdir}/hicolor/scalable/apps/cinnamon.svg
%{_iconsdir}/hicolor/scalable/apps/cinnamon-panel-launcher.svg
%{_iconsdir}/hicolor/scalable/apps/cinnamon-symbolic.svg
%{_iconsdir}/hicolor/scalable/apps/cinnamon-virtual-keyboard.svg
%{_iconsdir}/hicolor/scalable/apps/cinnamon-wayland_badge-symbolic.svg
%{_iconsdir}/hicolor/scalable/apps/cinnamon_badge-symbolic.svg
%{_iconsdir}/hicolor/scalable/apps/removable-drives.svg
%{_iconsdir}/hicolor/scalable/categories/cinnamon-all-applications-symbolic.svg
%{_iconsdir}/hicolor/scalable/categories/cs-*.svg
%{_iconsdir}/hicolor/scalable/devices/audio-speaker-*.svg
%{_iconsdir}/hicolor/scalable/devices/audio-subwoofer.svg
%{_iconsdir}/hicolor/scalable/devices/bluetooth.svg
%{_iconsdir}/hicolor/scalable/emblems/cs-xlet-*.svg
%{_mandir}/man1/cinnamon.1*
%{_mandir}/man1/cinnamon-launcher.1*
%{_mandir}/man1/cinnamon-looking-glass.1*
%{_mandir}/man1/cinnamon-menu-editor.1*
%{_mandir}/man1/cinnamon-settings.1*
%{_mandir}/man1/cinnamon-session-cinnamon.1*
%{_mandir}/man1/cinnamon2d.1*
# belongs to cinnamon-session package, but included from cinnamon-session-cinnamon.1
%exclude %{_mandir}/man1/cinnamon-session.1

%if %{with apidocs}
%files apidocs
%defattr(644,root,root,755)
%{_gtkdocdir}/cinnamon
%{_gtkdocdir}/cinnamon-bg
%{_gtkdocdir}/cinnamon-js
%{_gtkdocdir}/cinnamon-st
%{_gtkdocdir}/cinnamon-tutorials
%endif
