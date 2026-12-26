#!/bin/bash
# rendu.sh python dossier plans... : 2 plans à la fois, reprise automatique
cd "$(dirname "$0")"; PY=$1; O=$2; shift 2
printf '%s\n' "$@" | xargs -P2 -I{} sh -c "OMP_NUM_THREADS=2 $PY plans2.py {} $O 2>&1 | grep -E 'FINI|Error'"
