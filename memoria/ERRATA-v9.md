<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# ERRATA-v9

Fecha de corte de esta revisión: 2026-12-17
Baseline examinado: `3a88c664f771ddc0c266e757583032691437711c`

Esta errata corrige el alcance de afirmaciones de v9 a partir del código y los archivos revisados. “FALSO” significa que la implementación observada contradice el claim literal; “PARCIAL” indica evidencia incompleta o no verificada en este entorno. Consulta [`CLAIMS-MATRIX.md`](CLAIMS-MATRIX.md) para fuentes, límites y acciones.

| Claim en v9 | Realidad verificada | Estado |
|---|---|---|
| Post-Quantum ML-DSA-87 | No se encontró implementación ML-DSA-87. `ml-dsa.py` usa HMAC-SHA256 y `dsa_verify` solo comprueba longitud; no es ML-DSA ni una firma válida. | **FALSO** |
| Post-Quantum ML-KEM-768 en `ml-kem.py` | `ml-kem.py` simula encapsulado/decapsulado con SHA-256; no implementa ML-KEM/FIPS 203 y los secretos de encapsulado/decapsulado no coinciden. `pqc_vault.py` hace una llamada separada a liboqs, sin flujo completo de cifrado. | **FALSO** para `ml-kem.py`; **PARCIAL** para la llamada en `pqc_vault.py` |
| `pqc_vault.py` cifra el mensaje | El mensaje se devuelve en Base64 (codificación, no cifrado); el secreto compartido se descarta y no hay flujo de descifrado persistente. | **FALSO** |
| El verifier valida GPG | `arkhe_vault/verificador.py` compara hashes SHA-256 de rutas del manifiesto; no ejecuta GPG ni verifica firmas. | **FALSO** |
| El workflow GPG es fail-closed | `.github/workflows/guardian-02-integridad.yml` tiene `continue-on-error: true`; además el verificador continúa con warning ante fallos. | **FALSO** |
| La clave pública GPG está publicada | No se encontró clave pública ARKHE-CI-SIGN versionada. `ARKHE_PUBKEY` es un secreto configurado para Actions y no se distribuye con el repo. | **NO DEMOSTRADO** |
| OTS está confirmado en Bitcoin | La documentación anterior registró estado pendiente para proofs y una discrepancia histórica. `ots` no estaba disponible en este entorno y no se verificó el estado actual en Termux. | **PARCIAL** |
| La verificación funciona sin llave privada | El comparador local de hashes puede ejecutarse sin llave privada; no autentica GPG, no prueba identidad y no equivale a verificación criptográfica completa. | **PARCIAL** |
| Gobernanza 51/49 on-chain | `ArkheDAO.sol` no implementa porcentajes 51/49, permite votos repetidos y centraliza la ejecución. No hay evidencia de despliegue. | **FALSO** como capacidad implementada |
| ZKP/compromiso que prueba sin revelar el secreto | `zkp_commitment.py` genera un commitment hash; el repo no implementa una prueba de conocimiento cero. | **FALSO** como ZKP |

## Alcance legal y judicial

Estos hallazgos son una revisión técnica/documental, no una opinión legal. Los hashes, firmas y timestamps no son por sí solos una determinación de autoría, titularidad ni admisibilidad. ARKHE no es tribunal, notario, autoridad certificadora ni asesor jurídico. Consulta a un abogado para asuntos legales.

## Conservación de v9

Esta errata no modifica `MANIFESTO.md`, `paper/arkhe-v9.tar.gz`, `forense/traceability.json`, ni sus archivos `.sig`, `.ots` o `.sha256`. Esos artefactos siguen siendo snapshots v9; su presencia no implica que todos sus claims estén respaldados. Los cambios de contención en README/docs son una revisión local separada y no deben presentarse como una nueva versión sellada. La actualización del manifiesto o de sus firmas/proofs requiere aprobación explícita.
