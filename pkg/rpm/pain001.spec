# SPDX-License-Identifier: Apache-2.0 OR MIT
Name:           python-pain001
Version:        0.0.98
Release:        1%{?dist}
Summary:        Generate and validate ISO 20022 payment files from tabular data
License:        Apache-2.0 OR MIT
URL:            https://pain001.com
Source0:        https://github.com/sebastienrousseau/pain001/releases/download/v%{version}/pain001-%{version}.tar.gz
BuildArch:      noarch
BuildRequires:  python3-devel >= 3.11
BuildRequires:  python3-pip
BuildRequires:  python3-poetry-core

%description
Generate and validate ISO 20022 pain.001 and pain.008 XML payment initiation
files from CSV, SQLite, JSON, JSON Lines and Parquet inputs.

%prep
%autosetup -n pain001-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files pain001

%files -n python3-pain001 -f %{pyproject_files}
%license LICENSE LICENSE-APACHE LICENSE-MIT
%doc README.md
%{_bindir}/pain001
