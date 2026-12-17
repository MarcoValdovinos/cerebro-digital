<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# Revisión estática — arkhe_orquestador.py

Revisado localmente contra el baseline `3a88c66` el 2026-12-17. No es auditoría externa. El resultado previo en versiones anteriores de este archivo no debe aplicarse automáticamente al código actual.

## Mutación de archivos

El código revisado recorre archivos, comprueba headers y reporta `HEADER-FALTANTE`; en esta versión no se observó una llamada a `write_text` para modificar los archivos recorridos. El hallazgo histórico “muta evidencia” no se reproduce en el baseline revisado. El orquestador sí escribe los archivos de salida que se le indican (`traceability.json`, `reporte.md` y, si se configura, la firma); no ejecutarlo sobre evidencia sellada sin revisar el destino.

## Commitment, no ZKP

`traceability.json` almacena `commitment` y `nonce`. El generador calcula un hash con el nonce y otros valores, y registra el nonce; esto es un compromiso hash de demostración, no una prueba de conocimiento cero. No describirlo como ZKP ni afirmar que oculta el secreto.

## Firma

`ARKHE_GPG_KEY` es el identificador de clave que se entrega como argumento `-u` a GPG; no es la clave privada en sí. La clave privada debe permanecer bajo custodia fuera del repositorio. La clave pública correspondiente no está versionada y debe validarse antes de afirmar identidad de firmante.

## Estado de reportes

Los conteos y hashes incluidos en reportes forenses son snapshots de su fecha de generación. No equivalen al estado del árbol de trabajo actual. Recalcular y firmar manifiestos solo con aprobación, después de cerrar cambios documentales.
