# RU: Запускать дополнительные (необязательные) тесты.
# EN: Run additional (optional) tests.
%bcond_with perl_MIME_Charset_enables_optional_test

Name:           perl-MIME-Charset
Version:        1.013.1
Release:        1%{?dist}
Summary:        Charset information for MIME
Summary(ru):    Информация о кодировках для MIME
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/MIME-Charset
Source0:        https://cpan.metacpan.org/authors/id/N/NE/NEZUMI/MIME-Charset-%{version}.tar.gz
# RU: Отключаем Module::AutoInstall (запрещаем установку модулей из Интернета).
# EN: Disable Module::AutoInstall (forbid installing modules from the Internet).
Patch0:         https://src.fedoraproject.org/rpms/perl-MIME-Charset/raw/rawhide/f/MIME-Charset-1.012-Do-not-install-modules-from-the-Internet.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(inc::Module::Install)
BuildRequires:  perl(Module::Install::Metadata)
BuildRequires:  perl(Module::Install::Win32)
BuildRequires:  perl(Module::Install::WriteAll)
BuildRequires:  perl(Test)
BuildRequires:  perl(Test::More)
BuildRequires:  perl(Test::Pod) >= 1.00

%if %{with perl_MIME_Charset_enables_optional_test}
BuildRequires:  perl(Encode::EUCJPASCII) >= 0.02
%endif

# RU: Фильтруем недоопределённые Provides.
# EN: Filter under-specified Provides.
%global         __provides_exclude %{?__provides_exclude:%{__provides_exclude}|}^perl\\(MIME::Charset\\)$

%{?perl_default_filter}

%description
MIME::Charset provides information about character sets used for MIME messages.

%description -l ru
MIME::Charset предоставляет информацию о наборах символов (кодировках),
используемых в MIME-сообщениях.

%prep
%autosetup -n MIME-Charset-%{version} -p1

# RU: Удаляем бандл модулей (inc/) и следы из MANIFEST.
# EN: Remove bundled modules (inc/) and their traces from MANIFEST.
rm -rf ./inc
perl -i -ne 'print $_ unless m{^inc/}' MANIFEST

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%make_install

%perl_process_packlist
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%make_build test

%files -f %{name}.files
%license ARTISTIC COPYING
%doc Changes README

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 1.013.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
