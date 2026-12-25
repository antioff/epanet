# epanet.spec - EPANET, the engine for hydraulic and water quality
# calculations of pressurized pipe networks, for ALT Linux p11 (AltLinux).
#
# NOTE (ASCII header): rpmbuild in ALT checks the beginning of a spec file
# and refuses it ("does not appear to be a specfile") when it contains
# non-ASCII bytes. This English header is therefore kept longer than 1 KiB
# and all detailed comments in Russian follow below it. Do not shorten it
# and do not put Russian text above the line of dashes.
#
# Packages made from this spec:
#   epanet            command line program runepanet (also as epanet)
#                     and the example networks
#   libepanet2        shared library with the EPANET Toolkit API
#   libepanet2-devel  headers and the link for building programs
#
# Upstream: https://github.com/OpenWaterAnalytics/EPANET (MIT), the community
# continuation of the public domain program of the US EPA. The gear repo is a
# clone of upstream; branch afalina starts at the release tag and adds only
# .gear/, README-AFALINA.md and update-sources.sh.
#
# Build: ~/aflinux/git/RPM/build-gear.sh epanet (hasher p11).
# Update: ./update-sources.sh [-c], see README-AFALINA.md.
# There is no graphical program here: the EPA one is for Windows only, and
# the browser version epanet-js is a separate project and is not packaged.
# -------------------------------------------------------------------------
# Пакет epanet: расчёт напорных трубопроводных сетей. В p11 и Sisyphus его нет.
# epanet-alt-install-soname.patch: обычные каталоги установки и soname с номером
# (upstream кладёт всё в корень префикса и номера не задаёт).
# Сторонних библиотек внутри исходников нет.
# Набор тестов upstream (Boost.Test) запускается в %%check.

Name: epanet
Version: 2.3.5
Release: alt1
Summary: Hydraulic and water quality analysis of pressurized pipe networks
License: MIT
Group: Sciences/Other
Url: https://github.com/OpenWaterAnalytics/EPANET
Packager: antioff <nobody@altlinux.org>

Source0: %name-%version.tar
Patch0: epanet-alt-install-soname.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake ctest gcc-c++ boost-test-devel boost-filesystem-devel boost-thread-devel
Requires: libepanet2 = %EVR

%description
EPANET calculates flow, pressure, tank levels and water quality in networks
of pressurized pipes with pumps, valves, tanks and reservoirs over a period
of time. This package has the command line program: it reads a network from
an INP file and writes a text report.

%package -n libepanet2
Summary: EPANET Toolkit library for calculations of pipe networks
Group: System/Libraries

%description -n libepanet2
Shared library with the EPANET Toolkit API: building, editing and solving
models of pressurized pipe networks from other programs.

%package -n libepanet2-devel
Summary: Development files for the EPANET Toolkit library
Group: Development/C
Requires: libepanet2 = %EVR

%description -n libepanet2-devel
Headers and the library link to build programs with the EPANET Toolkit.

%prep
%setup
%patch0 -p1
# Boost 1.85: std::sqrt приходит только из своего заголовка
sed -i '/#include "test_toolkit.hpp"/a #include <cmath>' tests/test_leakage.cpp

%build
%cmake -DCMAKE_BUILD_TYPE=RelWithDebInfo -DBUILD_TESTS=ON -DALT_LIB_VERSION=%version
%cmake_build

%install
%cmake_install
ln -s runepanet %buildroot%_bindir/epanet

%check
cd %_cmake__builddir
LD_LIBRARY_PATH=$PWD/lib ctest --output-on-failure
# расчёт всех примеров консольной программой
for i in ../example-networks/*.inp; do
	LD_LIBRARY_PATH=$PWD/lib ./bin/runepanet "$i" report.txt | tee log.txt
	grep -q 'EPANET ran successfully' log.txt
done

%files
%doc README.md ReleaseNotes2_3.md LICENSE AUTHORS example-networks
%_bindir/runepanet
%_bindir/epanet

%files -n libepanet2
%doc LICENSE
%_libdir/libepanet2.so.2
%_libdir/libepanet2.so.%version

%files -n libepanet2-devel
%doc doc/*.dox
%_includedir/epanet2*.h
%_libdir/libepanet2.so

%changelog
* Fri Dec 25 2026 antioff <nobody@altlinux.org> 2.3.5-alt1
- Initial build for p11 (AltLinux).
