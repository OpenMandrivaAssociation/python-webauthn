Name:		python-webauthn
Version:	3.0.0
Release:	1
Summary:	Pythonic WebAuthn
License:	BSD-3-Clause
Group:		Development/Python
URL:		https://github.com/duo-labs/py_webauthn
Source0:	webauthn-3.0.0.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(setuptools)

%description
Pythonic WebAuthn.

%prep
%setup -q -n webauthn-3.0.0

%files
%license LICENSE
%doc README.md
%{python_sitelib}/webauthn
%{python_sitelib}/webauthn-3.0.0.dist-info
