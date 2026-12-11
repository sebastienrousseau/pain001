<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Migrating to Pain001

This guide covers adopting `pain001` from existing payment-file generation
pipelines and upgrading records across ISO 20022 message editions.

## From hand-rolled Jinja2 or ElementTree XML templates

Custom scripts that assemble `<Document>` XML strings directly often omit
character-set sanitisation, IBAN mod-97 / BIC / LEI check digits, control-sum
(`CtrlSum`) `Decimal` arithmetic, or post-render XSD validation:

1. Map your input rows to the flat record columns listed in
   [input-columns.md](input-columns.md) (or inspect a version directly with
   `pain001 inspect pain.001.001.09`).
2. Validate records without writing XML first:

   ```bash
   pain001 validate -t pain.001.001.09 -d payments.csv --scheme sepa-sct
   ```

3. Replace direct XML string assembly with `pain001.generate` or
   `pain001.process_files`, which validate every rendered file against the
   bundled ISO 20022 XSD before returning.

## From `sepaxml` (`python-sepaxml`)

`sepaxml` builds SEPA credit transfers (`pain.001.001.03` / `.09`) and direct
debits (`pain.008.001.02`) in Python dicts:

| `sepaxml` concept | `pain001` equivalent |
| :--- | :--- |
| `SepaTransfer(config, clean=True)` | `generate(..., xml_message_type="pain.001.001.09")` with `--scheme sepa-sct` |
| `sepa.add_payment({...})` | One record dict per payment passed to `data_file_path` / `load_payment_data` (amounts as strings or `Decimal`, never cents integers or floats) |
| `sepa.export(validate=True)` | Built-in XSD validation on every `generate` / `generate_xml_string` call, plus optional `--schematron sepa` EPC rulebook checks |

Key differences to account for during migration:

- **Decimal amounts, not integer cents**: `sepaxml` takes integer cents (`1050`
  for `10.50`); `pain001` takes exact decimal strings (`"10.50"`), avoiding
  currency-exponent ambiguity across 0-, 2- and 3-decimal ISO 4217 currencies.
- **Explicit scheme selection**: pass `--scheme sepa-sct` (or `sepa-inst`,
  `sepa-sdd`, `sepa-b2b`) to enforce SEPA currency, IBAN and service-level
  rules alongside the XSD.

## From legacy SWIFT MT101 files

Install the companion loader plugin `pain001-loader-mt101` at the matching suite
version:

```bash
python -m pip install "pain001==0.0.97" "pain001-loader-mt101==0.0.97"
pain001 generate -t pain.001.001.09 -d transfer.mt101 -o output
```

Field-level mapping coverage and unsupported MT101 tags are documented in the
`pain001-loader-mt101` manual. Always validate converted output against your
bank's CBPR+ or domestic implementation guideline.

## Across ISO 20022 `pain.001` editions (`v03` to `v09` / `v11`)

To upgrade legacy tabular CSV inputs (`pain.001.001.03` through `.08`) to modern
structured-address and UETR-capable editions (`pain.001.001.09` through `.13`),
use the built-in migration command:

```bash
python -m pain001.migrate --from v03 --to v09 --source payments.csv --output payments_v09.csv
```

See [version_migration.rst](version_migration.rst) for supported paths and why
downgrades from modern to legacy editions are refused.
