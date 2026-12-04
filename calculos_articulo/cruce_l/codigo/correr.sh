#!/bin/bash
# correr.sh "<script args>" ... : corre en serie, un proceso a la vez, con salida a resultados/<nombre>_salida.txt
export OMP_NUM_THREADS=1
cd "$(dirname "$0")"
for job in "$@"; do
  nombre=$(echo "$job" | sed 's/\.py//; s/ /_/g')
  for intento in 1 2 3; do
    python3 $job > ../resultados/${nombre}_salida.txt 2>&1 && break
    grep -q ModuleNotFoundError ../resultados/${nombre}_salida.txt || break
    sleep 10
  done
  echo "== $job: $(tail -1 ../resultados/${nombre}_salida.txt)"
done
