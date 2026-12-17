<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# Notas históricas — ZIPs y manifiestos

Este archivo contiene observaciones de auditorías anteriores, no una verificación del estado actual. No usar conteos, hashes ni referencias de proofs históricos como hechos del baseline `3a88c66`.

## Alcance

- Los ZIP y archivos `.tar.gz` son snapshots; la carpeta versionada no garantiza que el paquete corresponda al HEAD actual.
- Se han registrado diferencias históricas entre carpetas y paquetes de funding, INDAUTOR e IMPI. No se regeneran en esta revisión.
- Se registraron discrepancias históricas entre proofs OTS y archivos de traceability. No se pudo comprobar el estado de los proofs actuales en este entorno.
- El manifiesto de traceability cambia con las fuentes; modificar documentación puede dejar sus hashes desactualizados.

## Antes de usar o redistribuir un paquete

1. Identificar el commit exacto del que se generó.
2. Comprobar hashes de los archivos extraídos contra el manifiesto esperado.
3. Verificar firmas con una clave pública cuyo fingerprint se haya validado por un canal independiente.
4. Verificar proofs OTS en Termux para los mismos bytes.
5. No regenerar ZIPs, manifiestos, firmas o proofs sin autorización explícita.

Los archivos de este repositorio no demuestran por sí solos que una solicitud de marca, registro de obra o entidad jurídica haya sido presentada o aprobada.
