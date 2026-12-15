#!/usr/bin/env bash
# Build the book website locally: ./website/build.sh   (preview: add "serve")
set -euo pipefail
cd "$(dirname "$0")"
# Copy the manuscript into docs/ (generated, git-ignored), keeping index.md and assets.
find docs -mindepth 1 -maxdepth 1 ! -name index.md ! -name assets ! -name stylesheets -exec rm -rf {} +
cp -r ../manuscript/. docs/
if [[ "${1:-}" == "serve" ]]; then mkdocs serve; else mkdocs build --strict; fi
