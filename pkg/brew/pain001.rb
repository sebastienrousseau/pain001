# SPDX-License-Identifier: Apache-2.0 OR MIT
class Pain001 < Formula
  include Language::Python::Virtualenv

  desc "Generate and validate ISO 20022 payment files from tabular data"
  homepage "https://pain001.com"
  url "https://files.pythonhosted.org/packages/source/p/pain001/pain001-0.0.97.tar.gz"
  license any_of: ["Apache-2.0", "MIT"]

  depends_on "python@3.12"

  def install
    virtualenv_install_with_resources
  end

  test do
    assert_match "0.0.97", shell_output("#{bin}/pain001 --version")
  end
end
