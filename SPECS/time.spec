Name:           time
Version:        1.9
Release:        1%{?dist}
Summary:        Resource usage measurement tool (GNU Time)
Summary(ru):    Утилита для измерения потребления ресурсов при запуске программ (GNU Time)
License:        GPL-3.0-or-later AND GFDL-1.3-no-invariants-or-later
SourceLicense:  %{license} AND GPL-3.0-or-later WITH Autoconf-exception-generic AND GPL-3.0-or-later WITH Texinfo-exception AND GPL-2.0-or-later WITH Autoconf-exception-generic AND GPL-1.0-or-later AND FSFULLR AND FSFAP AND FSFUL AND X11 AND LicenseRef-Fedora-Public-Domain
URL:            https://www.gnu.org/software/time/
Source0:        https://ftp.gnu.org/gnu/time/time-%{version}.tar.gz
Patch0:         https://src.fedoraproject.org/rpms/time/raw/rawhide/f/time-1.8-Prefer-clock_gettime-CLOCK_MONOTONIC.patch
Patch1:         https://src.fedoraproject.org/rpms/time/raw/rawhide/f/time-1.9-Improve-info-directory-index-entry-description.patch
Patch2:         https://src.fedoraproject.org/rpms/time/raw/rawhide/f/time-1.9-Use-kibibytes-instead-of-kilobytes-in-a-documentatio.patch
Patch3:         https://src.fedoraproject.org/rpms/time/raw/rawhide/f/time-1.9-Close-outfp-before-exec.patch
Patch4:         https://src.fedoraproject.org/rpms/time/raw/rawhide/f/time-1.9-drop-flawed-rss-test.patch
Patch5:         https://src.fedoraproject.org/rpms/time/raw/rawhide/f/time-1.9-Fix-formatting-a-trailing-backslash-and-a-percent-si.patch
Patch6:         https://src.fedoraproject.org/rpms/time/raw/rawhide/f/time-1.9-Fix-compiling-with-GCC15.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  bash
BuildRequires:  coreutils
BuildRequires:  gcc
BuildRequires:  gnupg2
BuildRequires:  make
BuildRequires:  sed
BuildRequires:  texinfo

%description
GNU Time is a utility for running another program and measuring its resource usage:
elapsed time, CPU usage, maximum resident set size (RSS), context switches, and more.
The output can be redirected to a file and the format can be customized.

%description -l ru
GNU Time — утилита для запуска другой программы и измерения потребления ресурсов:
времени работы, использования процессора, памяти (RSS), количества переключений
контекста и других метрик. Вывод можно перенаправлять в файл, а формат — настраивать.

%prep
%setup -q

%patch -P0 -p1
%patch -P1 -p1
%patch -P2 -p1
touch -d "$(sed -n -e '/^Date: /{s/^[^:]*: //;p}' %{PATCH2})" doc/time.texi
%patch -P3 -p1
%patch -P4 -p1
%patch -P5 -p1
%patch -P6 -p1

# RU: Обновляем версию в документации (используется upstream-скриптами).
# EN: Update version string used by upstream scripts for documentation.
echo %{version} > .tarball-version
autoreconf -fi

%build
%configure
%make_build

%install
%make_install
rm -f %{buildroot}%{_infodir}/dir

%check
%make_build check

%files
%license COPYING
%doc AUTHORS ChangeLog NEWS README
%{_bindir}/time
%{_infodir}/time.info*

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 1.9-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
