Name:       avm-hidapi
Version:    @PROJECT_VERSION_MAJOR@.@PROJECT_VERSION_MINOR@.@PROJECT_VERSION_PATCH@
Release:    1%{?dist}
Summary:    HidAPI library for AVM-Energo projects

License:    GPLv3
URL:        https://git.avmenergo.ru/avm-energo/hidapi.git
Source0:    https://git.avmenergo.ru/avm-energo/hidapi.git

BuildArch:  ${arch}
BuildRequires:  cmake
Requires:
Provides:   avm-hidapi

%description
HidAPI library for AVM-Energo projects

%prep
%{__rm} -rf
%{__tar} -xzvf %{SOURCE0} -C rpmbuild/BUILD --strip-components 1

%build
cd rpmbuild/BUILD
%cmake -DBUILD_SHARED_LIBS:BOOL=ON -DCMAKE_TOOLCHAIN_FILE=../../../cmake/arch/${arch}.cmake -DCMAKE_INSTALL_PREFIX=rpmbuild/BUILDROOT
%cmake_build

%install
%cmake_install

%package devel

%description devel
HidAPI library development files for AVM-Energo projects

%files
%license add-license-file-here
rpmbuild/BUILDROOT/avm-hidapi.so*

%changelog
* Mon Feb 16 2026 anton <vao@asu-vei.ru>
- initial rpm build
