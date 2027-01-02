# Based on Fedora's package
Summary: Mobile broadband provider database
Name: mobile-broadband-provider-info
# Upstream's main branch of 2026-11-19, 8 commits after 20261111
%global commit 873ae11bd72214463188ef5d24eccf9f6f18cd66
Version: 20261111^20261119git873ae11
# 0: Fedora has no build of this version; lorbus.1: our first
Release: 0.lorbus.1%{?dist}
URL: https://wiki.gnome.org/Projects/NetworkManager/MobileBroadband/ServiceProviders
License: CC-PDDC
Source: https://gitlab.gnome.org/GNOME/%{name}/-/archive/%{commit}/%{name}-%{commit}.tar.bz2

BuildArch: noarch

BuildRequires: gcc
BuildRequires: meson
BuildRequires: /usr/bin/xmllint
BuildRequires: /usr/bin/xsltproc

%description
The mobile-broadband-provider-info package contains listings of mobile
broadband (3G) providers and associated network and plan information.


%package devel
Summary: Development files for %{name}
Requires: %{name} = %{version}-%{release}

%description devel
The %{name}-devel package contains files necessary for
developing developing applications that use %{name}.


%prep
%autosetup -n %{name}-%{commit}


%build
%meson
%meson_build


%check
%meson_test


%install
%meson_install


%files
%{_datadir}/%{name}
%doc README
%license COPYING


%files devel
%{_datadir}/pkgconfig/%{name}.pc


%changelog
* Sat Jan 02 2027 Christian Glombek <lorbus@fedoraproject.org> - 20261111^20261119git873ae11-0.lorbus.1
- Upstream's main branch: more providers and network ids
