# renovate: datasource=git-refs depName=https://codeberg.org/valpackett/dummystreamhack branch=trunk
%global commit 6faaa6b8a98d4f6541c6e0358a790f1191acd387

Name:           dummystreamhack
Version:        0
Release:        %autorelease
Summary:        Opens the ALSA hostless streams of Qualcomm voice calls

License:        MIT
URL:            https://codeberg.org/valpackett/dummystreamhack
Source:         %{url}/archive/%{commit}.tar.gz#/%{name}-%{commit}.tar.gz

BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  systemd-rpm-macros
BuildRequires:  pkgconfig(alsa)

# dummystreamhack-wrapper logs with logger and runs the instance as a
# systemd user service.
Requires:       util-linux-core
Requires:       systemd

%description
dummystreamhack opens the dummy ALSA PCM stream that connects voice call
modem audio to the audio outputs and inputs in a hostless front end setup,
as with the q6voice driver. VoiceCall UCM profiles start and stop its
instances through dummystreamhack-wrapper.

%prep
%autosetup -n %{name}

%build
%meson
%meson_build

%install
%meson_install
# The OpenRC user service
rm -r %{buildroot}%{_sysconfdir}/user

%files
%license LICENSE
%doc README.md
%{_bindir}/dummystreamhack
%{_bindir}/dummystreamhack-wrapper
%{_userunitdir}/dummystreamhack@.service

%changelog
%autochangelog
