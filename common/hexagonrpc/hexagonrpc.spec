Name:       hexagonrpc
# Upstream's main branch of 2026-11-22, 21 commits after v0.5.0
%global commit 3702396f3ef64a9e56af3aabc4d926f7007dd7ea
Version:    0.5.0^20261122git3702396
# 0: Fedora has no build of it; lorbus.1: our first
Release:    0.lorbus.1%{?dist}
Summary:    FastRPC ioctl wrapper and a reverse tunnel

License:    GPLv3+
URL:        https://github.com/linux-msm/hexagonrpc/
Source0:    https://github.com/linux-msm/%{name}/archive/%{commit}.tar.gz#/%{name}-%{commit}.tar.gz

Source4:    sysusers.conf
Source5:    10-fastrpc.rules

# https://github.com/linux-msm/hexagonrpc/pull/37: the sensors are gone after the
# first suspend otherwise
Patch0:     0001-data-Keep-the-ADSP-daemons-running-in-suspend.patch

BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  systemd-rpm-macros
Requires(post): systemd

%{?sysusers_requires_compat}

%description
FastRPC ioctl wrapper and a reverse tunnel

FastRPC is used to communicate with the Context Hub Runtime Environment,
a program on the DSP that manages sensors, and to serve files to remote
processors.

%package devel
Summary: Libraries and header files for %{name} development 
	
Requires: %{name} = %{version}-%{release}

%description devel
	
%{summary}.

%prep
%autosetup -p1 -n %{name}-%{commit}

%build
%meson
%meson_build

%install
%meson_install

# Install header files, so they can be taken by the devel package
mkdir -p %{buildroot}%{_includedir}
cp -a include/libhexagonrpc %{buildroot}%{_includedir}

# Upstream installs its systemd units (imported from pmaports) into
# %%{_libdir}/systemd/system; relocate them to %%{_unitdir}
if [ "%{_libdir}/systemd/system" != "%{_unitdir}" ]; then
    mkdir -p %{buildroot}%{_unitdir}
    mv %{buildroot}%{_libdir}/systemd/system/*.service %{buildroot}%{_unitdir}/
    rmdir %{buildroot}%{_libdir}/systemd/system %{buildroot}%{_libdir}/systemd
fi

install -D -m 644 %{SOURCE4} %{buildroot}%{_sysusersdir}/fastrpc.conf
install -D -m 644 %{SOURCE5} %{buildroot}%{_udevrulesdir}/10-fastrpc.rules

%check
%meson_test

%pre
%sysusers_create_compat %{SOURCE4}

%post
%systemd_post hexagonrpcd-adsp-rootpd.service
%systemd_post hexagonrpcd-adsp-sensorspd.service
%systemd_post hexagonrpcd-sdsp.service

%preun
%systemd_preun hexagonrpcd-adsp-rootpd.service
%systemd_preun hexagonrpcd-adsp-sensorspd.service
%systemd_preun hexagonrpcd-sdsp.service

%postun
%systemd_postun_with_restart hexagonrpcd-adsp-rootpd.service
%systemd_postun_with_restart hexagonrpcd-adsp-sensorspd.service
%systemd_postun_with_restart hexagonrpcd-sdsp.service

%files
%doc README.md
%license COPYING
%{_unitdir}/*.service
%{_bindir}/hexagonrpcd
%{_libexecdir}/hexagonrpc
%{_libdir}/libhexagonrpc.so.*
%{_sysusersdir}/fastrpc.conf
%{_udevrulesdir}/10-fastrpc.rules
%{_mandir}/man1/hexagonrpcd.1*

%files devel
%{_includedir}/libhexagonrpc
%{_libdir}/libhexagonrpc.so

%changelog
* Sat Jan 02 2027 Christian Glombek <lorbus@fedoraproject.org> - 0.5.0^20261122git3702396-0.lorbus.1
- Upstream's main branch, with pull request 37
