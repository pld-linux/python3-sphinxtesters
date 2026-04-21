#
# Conditional build:
%bcond_without	tests	# unit tests

Summary:	Utilities for testing Sphinx extensions
Summary(pl.UTF-8):	Narzędzia do testowania rozszerzeń Sphinksa
Name:		python3-sphinxtesters
Version:	0.2.4
Release:	1
License:	BSD
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/sphinxtesters/
Source0:	https://files.pythonhosted.org/packages/source/s/sphinxtesters/sphinxtesters-%{version}.tar.gz
# Source0-md5:	cef82d57f6a2ca0c823a44b57b53a6a9
URL:		https://pypi.org/project/sphinxtesters/
BuildRequires:	python3-build
BuildRequires:	python3-flit_core >= 3.4
BuildRequires:	python3-flit_core < 4
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.8
%if %{with tests}
BuildRequires:	python3-Sphinx >= 1.4
BuildRequires:	python3-pytest
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
Requires:	python3-Sphinx >= 1.4
Requires:	python3-modules >= 1:3.8
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Utilities for testing Sphinx extensions.

%description -l pl.UTF-8
Narzędzia do testowania rozszerzeń Sphinksa.

%prep
%setup -q -n sphinxtesters-%{version}

%build
%py3_build_pyproject

%if %{with tests}
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
%{__python3} -m pytest sphinxtesters/tests
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%{__rm} -r $RPM_BUILD_ROOT%{py3_sitescriptdir}/sphinxtesters/tests

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.rst
%{py3_sitescriptdir}/sphinxtesters
%{py3_sitescriptdir}/sphinxtesters-%{version}.dist-info
