#!/bin/bash -eu
# SPDX-License-Identifier: Apache-2.0 OR MIT
# ClusterFuzzLite build script: compile every fuzz/fuzz_*.py harness into $OUT
# and package the committed seed corpus next to each fuzzer binary.

pip3 install --require-hashes -r "$SRC/pain001/requirements.txt"

for harness in "$SRC"/pain001/fuzz/fuzz_*.py; do
  fuzzer_name="$(basename "$harness" .py)"
  compile_python_fuzzer "$harness" \
    --collect-data pain001 \
    --paths "$SRC/pain001"
  if [ -d "$SRC/pain001/fuzz/corpus" ]; then
    zip -j "$OUT/${fuzzer_name}_seed_corpus.zip" "$SRC"/pain001/fuzz/corpus/*
  fi
done
