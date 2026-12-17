<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# Roadmap — ARKHE-VAULT-GLOBAL

Este roadmap distingue artefactos existentes de trabajo pendiente. No promete fechas ni resultados legales/comerciales.

## Estado actual

- Existe repositorio público con scripts, contratos demo, documentos y workflows.
- Existen archivos SHA-256, OpenPGP `.sig` y OpenTimestamps `.ots`; su verificación actual no se presume. Consultar las guías de verificación.
- `ml-kem.py` y `ml-dsa.py` son simulaciones con hashlib/HMAC, no implementaciones FIPS.
- `src/crypto/pqc_vault.py` invoca ML-KEM-768 mediante liboqs, pero no cifra el mensaje ni implementa un flujo completo de descifrado.
- Los contratos Solidity no están desplegados ni auditados externamente.

## Prioridades

1. **C2 — Claims:** completar `CLAIMS-MATRIX.md`, retirar o degradar afirmaciones sin evidencia, y revisar documentos/copies antes de promoción.
2. **C1 — Software:** tras aprobación de C2, cerrar brechas de verificación, cifrado, pruebas y contratos; solicitar auditoría independiente antes de cualquier uso de producción.
3. **Evidencia:** validar la clave pública por canal independiente; verificar hashes, firmas y proofs OTS en Termux; actualizar manifiestos solo con aprobación explícita.
4. **Producto y legal:** validar un caso de uso y obtener asesoría independiente antes de hablar de servicio, registros, compañía, cumplimiento o ventas.

## Aspiraciones no completadas

- Implementaciones criptográficas conformes con estándares vigentes, interoperables y auditadas.
- Evidencia OTS reproducible para los artefactos exactos de una versión aprobada.
- Pruebas automatizadas completas, reportes de cobertura y escaneo reproducible.
- Revisión legal independiente y estado verificable de cualquier solicitud de marca o registro.

“51% Humano / 49% IA” es una propuesta de gobernanza, no una función implementada. No hay promesa de despliegue, registro o publicación de artefactos sin aprobación.
