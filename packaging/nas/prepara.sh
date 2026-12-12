#!/bin/bash
set -eu
cd "$(dirname "$0")/../.."
dest=$(mktemp -d)
mkdir "$dest/gpo_kanban" "$dest/stato"
cp gpo_kanban/{__init__,coordinator,markdown,storage,association,nas}.py "$dest/gpo_kanban/"
cp packaging/nas/compose.yaml "$dest/"
cp examples/preparazione-prove.md "$dest/Prova.md"
if [[ "${1:-}" == "--archivio" ]]; then
    mkdir -p build/nas
    archive=$(mktemp build/nas/.pacchetto.XXXXXXXX)
    tar --sort=name --mtime=@0 --owner=0 --group=0 --numeric-owner \
        -czf "$archive" -C "$dest" .
    mv "$archive" build/nas/gpo-kanban-070-multi.tar.gz
    sha256sum build/nas/gpo-kanban-070-multi.tar.gz
else
    echo "$dest"
fi
