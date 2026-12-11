# SPDX-License-Identifier: Apache-2.0 OR MIT
# ClusterFuzzLite build image for pain001 (Python / Atheris).
# Pinned by digest for supply-chain reproducibility (AGENTS.md section 6.1).
FROM gcr.io/oss-fuzz-base/base-builder-python@sha256:14e5e4959046013b03dd824d214812310842f5850604970781c59c7bdcb4082a

COPY . $SRC/pain001
WORKDIR $SRC/pain001
COPY .clusterfuzzlite/build.sh $SRC/build.sh
