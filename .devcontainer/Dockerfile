# SPDX-License-Identifier: Apache-2.0 OR MIT
# Pinned by digest; matches Dockerfile Python 3.12 base (AGENTS.md section 7 / C8.L3).
FROM python:3.12-slim@sha256:57cd7c3a7a273101a6485ba99423ee568157882804b1124b4dd04266317710de

RUN apt-get update && apt-get install -y --no-install-recommends \
    git make ca-certificates \
    && rm -rf /var/lib/apt/lists/*
