%define url_ver %(echo %{version}|cut -d. -f1,2)

%define api 1
%define major 0
%define libname %mklibname %{name} %{api} %{major}
%define libfam %mklibname fam %{major}
%define devname %mklibname %{name} -d

Summary:	Library providing the FAM File Alteration Monitor API
Name:		gamin
Version:	0.1.10
Release:	25
License:	LGPLv2+
Group:		Monitoring
Url:		https://www.gnome.org/~veillard/gamin/
Source0:	ftp://ftp.gnome.org/pub/GNOME/sources/gamin/%{url_ver}/gamin-%{version}.tar.bz2
Patch0:		https://src.fedoraproject.org/rpms/gamin/raw/master/f/0002-Fix-compilation-of-recent-glib-removing-G_CONST_RETU.patch
# See https://bugzilla.gnome.org/show_bug.cgi?id=667230
Patch1:		https://src.fedoraproject.org/rpms/gamin/raw/master/f/0004-fix-possible-server-deadlock-in-ih_sub_cancel.patch
Patch2:		gamin-0.1.10-no-abstract-sockets.patch
Patch3:		gamin-return.patch
# clang rejects the implicit function declarations this code relied on.
Patch4:		gamin-implicit-decl.patch
# -lgamin-1 does not see slibtool's .libs library.
Patch5:		gamin-slibtool-testgam.patch
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	slibtool
BuildRequires:	make
BuildRequires:	pkgconfig(glib-2.0)
Obsoletes:	python-%{name} < %{EVRD}
Requires:	%{libname} = %{version}-%{release}
Requires:	%{libfam} = %{version}-%{release}

%description
This C library provides an API and ABI compatible file alteration
monitor mechanism compatible with FAM but not dependent on a system wide
daemon.

%package -n %{libname}
Summary:	Dynamic library for Gamin
Group:		System/Libraries
Obsoletes:	%{_lib}gamin-1_0 < 0.1.10-9

%description -n %{libname}
This C library provides an API and ABI compatible file alteration
monitor mechanism compatible with FAM but not dependent on a system wide
daemon.

%package -n %{libfam}
Summary:	Dynamic library for Gamin
Group:		System/Libraries
Conflicts:	%{_lib}gamin-1_0 < 0.1.10-9

%description -n %{libfam}
This package contains a shared library for %{name}.

%package -n %{devname}
Summary:	Libraries, includes, etc. to embed the Gamin library
Group:		Development/C
Requires:	%{libname} = %{version}
Requires:	%{libfam} = %{version}
Provides:	%{name}-devel = %{version}
Provides:	fam-devel
Obsoletes:	%{_lib}gamin-1-devel < 0.1.10-9

%description -n %{devname}
This C library provides an API and ABI compatible file alteration
monitor mechanism compatible with FAM but not dependent on a system wide
daemon.

%prep
%autosetup -p1

%build
sed -i 's/AM_CONFIG_HEADER/AC_CONFIG_HEADER/g' configure.in
sed -i 's/AM_PROG_CC_STDC/AC_PROG_CC/g' configure.in
# GNU libtool.m4 appends ltmain.sh into the generated libtool script.
# slibtool's ltmain.sh exits immediately, so gam_server and the shared
# libraries were never linked. Use slibtool's macros instead.
export ACLOCAL_PATH="/usr/share/slibtool${ACLOCAL_PATH:+:$ACLOCAL_PATH}"
autoreconf -fi
%configure \
	--disable-static \
	--without-python \
	--enable-inotify

%make_build

%install
%make_install

%files
%doc AUTHORS ChangeLog README Copyright TODO
%{_libexecdir}/gam_server

%files -n %{libname}
%{_libdir}/libgamin-%{api}.so.%{major}*

%files -n %{libfam}
%{_libdir}/libfam.so.%{major}*

%files -n %{devname}
%doc AUTHORS ChangeLog README Copyright TODO
%{_libdir}/lib*.so
%{_libdir}/libgamin_shared.a
%{_includedir}/fam.h
%{_libdir}/pkgconfig/gamin.pc
