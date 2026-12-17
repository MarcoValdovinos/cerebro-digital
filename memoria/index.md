<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# ARKHE-VAULT-GLOBAL

Prototipo experimental de integridad y trazabilidad. No es una certificación de autoría ni un servicio legal.

## Estado

- Los hashes pueden comprobar integridad de bytes según el manifiesto.
- Las firmas OpenPGP no se autentican sin una clave pública confiable; no hay clave pública versionada en el repo.
- Los proofs OpenTimestamps deben verificarse en el checkout exacto; su estado actual no se presume.
- `ml-kem.py` y `ml-dsa.py` son demos, no implementaciones FIPS.
- `pqc_vault.py` invoca ML-KEM-768 mediante liboqs, pero no cifra el mensaje.
- Los contratos Solidity son prototipos, no desplegados ni auditados externamente.

## Documentación

- [Matriz de claims](../CLAIMS-MATRIX.md)
- [Errata v9](../ERRATA-v9.md)
- [Verificación técnica](VERIFICAR.md)
- [Verificación de firmas](VERIFICAR-FIRMAS.md)
- [Verificación de OpenTimestamps](VERIFICAR-OTS.md)
- [Aviso legal](LEGAL-BERNA.md)
- [Auditoría de contratos](AUDIT-CONTRATOS.md)
- [Auditoría del orquestador](AUDIT-ORQUESTADOR.md)

## Qué no es ARKHE

No es asesoría legal, certificación judicial, prueba automática de autoría/identidad, anonimato garantizado, PQC completa ni gobernanza 51/49 ejecutada. Consulta a un abogado para asuntos jurídicos.

Las guías de verificación y el [README](../README.md) explican alcance y limitaciones.
