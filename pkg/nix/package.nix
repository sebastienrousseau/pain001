# SPDX-License-Identifier: Apache-2.0 OR MIT
{ lib
, buildPythonPackage
, fetchPypi
, poetry-core
, click
, defusedxml
, jinja2
, jsonschema
, pyyaml
, rich
, xmlschema
}:

buildPythonPackage rec {
  pname = "pain001";
  version = "0.0.97";
  pyproject = true;

  src = fetchPypi {
    inherit pname version;
    hash = "sha256-AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=";
  };

  build-system = [ poetry-core ];

  dependencies = [
    click
    defusedxml
    jinja2
    jsonschema
    pyyaml
    rich
    xmlschema
  ];

  pythonImportsCheck = [ "pain001" ];

  meta = {
    description = "Generate and validate ISO 20022 payment files from tabular data";
    homepage = "https://pain001.com";
    license = with lib.licenses; [ asl20 mit ];
    mainProgram = "pain001";
  };
}
