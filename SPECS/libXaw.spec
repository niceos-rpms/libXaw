%bcond_with 32bit

%{!?_pkgdocdir: %global _pkgdocdir %{_docdir}/%{name}-%{version}}

Name:           libXaw
Version:        1.0.16
Release:        1%{?dist}
Summary:        X Athena Widgets library for the X Window System
Summary(ru):    Библиотека X Athena Widgets для X Window System
License:        MIT-open-group AND X11 AND HPND AND HPND-sell-variant AND SMLNJ AND NTP
URL:            http://www.x.org
Source0:        https://www.x.org/pub/individual/lib/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xmu)
BuildRequires:  pkgconfig(xpm)
BuildRequires:  pkgconfig(xproto)
BuildRequires:  pkgconfig(xt)
BuildRequires:  xorg-x11-util-macros
BuildRequires:  xmlto

%description
libXaw (X Athena Widgets) is a classic widget library for the X Window System (X11),
built on top of the X Toolkit Intrinsics (libXt). It provides a core set of GUI widgets
such as buttons, menus, forms, lists, and text widgets, commonly used by legacy and
lightweight X11 applications.

%description -l ru
libXaw (X Athena Widgets) — классическая библиотека виджетов для X Window System (X11),
построенная поверх X Toolkit Intrinsics (libXt). Она предоставляет базовый набор GUI-виджетов:
кнопки, меню, формы, списки и текстовые элементы, используемые в устаревших и лёгких X11-приложениях.

%package devel
Summary:        Development files for libXaw
Summary(ru):    Файлы разработки для libXaw
Requires:       %{name} = %{version}-%{release}
Requires:       pkgconfig
Requires:       pkgconfig(xproto)
Requires:       pkgconfig(xmu)
Requires:       pkgconfig(xt)
Requires:       pkgconfig(xpm)

%description -n %{name}-devel
The %{name}-devel package contains header files, the pkg-config file, and linkable objects
needed to build applications using the X Athena Widgets library.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит заголовочные файлы, файл pkg-config и объекты для линковки,
необходимые для сборки приложений, использующих библиотеку виджетов X Athena.

%if %{with 32bit}
%package -n lib32-%{name}
Summary:        32-bit runtime libraries for libXaw
Summary(ru):    32-битные библиотеки времени выполнения для libXaw

%description -n lib32-%{name}
This package provides the 32-bit libXaw runtime libraries for running 32-bit X11 applications
on a 64-bit system (multilib).

%description -l ru -n lib32-%{name}
Пакет содержит 32-битные библиотеки времени выполнения libXaw для запуска 32-битных X11-приложений
на 64-битной системе (multilib).
%endif

%prep
%setup -q

%build
autoreconf -v --install --force

mkdir -pv build64
pushd build64
export CFLAGS="$RPM_OPT_FLAGS -Os"
%configure64 \
    --docdir=%{_pkgdocdir} \
    --disable-xaw8 --disable-static \
    --disable-xaw6 \
    --without-fop --without-xmlto
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
export CFLAGS="$RPM_OPT_FLAGS -Os"
%configure32 \
    --docdir=%{_pkgdocdir} \
    --disable-xaw8 --disable-static \
    --disable-xaw6 \
    --without-fop --without-xmlto
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

install -d -m 0755 %{buildroot}%{_pkgdocdir}
install -pm 0644 COPYING README.md ChangeLog %{buildroot}%{_pkgdocdir}/

rm -f %{buildroot}%{_libdir}/*.la
rm -f %{buildroot}/usr/lib32/*.la

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%dir %{_pkgdocdir}
%license %{_pkgdocdir}/COPYING
%doc %{_pkgdocdir}/README.md
%doc %{_pkgdocdir}/ChangeLog
%{_libdir}/libXaw.so.7
%{_libdir}/libXaw7.so.7
%{_libdir}/libXaw7.so.7.0.0

%files devel
%dir %{_includedir}/X11/Xaw
%{_includedir}/X11/Xaw/*.h
%{_includedir}/X11/Xaw/Template.c
%{_libdir}/libXaw.so
%{_libdir}/libXaw7.so
%{_libdir}/pkgconfig/xaw7.pc
%{_mandir}/man3/*.3*
%{_pkgdocdir}/*.xml
# %{_pkgdocdir}/%{name}.html
# %{_pkgdocdir}/%{name}.txt

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 1.0.16-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
