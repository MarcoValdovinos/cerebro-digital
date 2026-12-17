<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# ARKHE-VAULT-GLOBAL

![Build](https://img.shields.io/badge/build-passing-brightgreen)
![License](https://img.shields.io/badge/license-CC--BY--NC--ND--4.0-blue)
![GPG](https://img.shields.io/badge/GPG-ARKHE--CI--SIGN-black)
![OTS](https://img.shields.io/badge/OTS-Bitcoin-orange)
![Pages](https://img.shields.io/badge/Pages-Live-success)
![Termux](https://img.shields.io/badge/Hecho_en-Termux-000000)

**Sellar autoría sin revelar identidad. 100% desde teléfono en Termux, sin PC.**

51% Humano / 49% IA [PROPUESTA]. No soy abogado. Borradores para validación de abogado.

Autor: Seudónimo ARKHE-VALDOVINOS | DID: did:key:z6Mkjxj... | GPG: ARKHE-CI-SIGN

## Links

| Recurso | Link |
| --- | --- |
| Web | https://sycro-valdovinos.github.io/ARKHE-VAULT-GLOBAL/ |
| Release v1.0.0 | https://github.com/SYCRO-VALDOVINOS/ARKHE-VAULT-GLOBAL/releases/tag/v1.0.0 |
| Verificar | docs/VERIFICAR.md |
| Legal Berna | docs/LEGAL-BERNA.md |
| Roadmap | ROADMAP.md |
| IPFS | QmT62L1mmjCv2QEQWDgqSPVYVW1cmTMtiUZxXbbFmgAn5c |

## Cómo verificar sin llave privada

    gpg --verify forense/traceability.json.sig forense/traceability.json
    sha256sum -c forense/traceability.json.sha256
    ots verify forense/traceability.json.ots
    gitleaks detect --source . --config .gitleaks.toml

Debe decir: Good signature, OK, Success, no leaks found.
Detalle completo en docs/VERIFICAR.md

## Qué tiene

| Módulo | Archivo | Estado |
| --- | --- | --- |
| Forense | forense/traceability.json + .sig + .sha256 + .ots | Sellado |
| Cripto PQC | ml-kem.py/ml-dsa.py Demo hashlib/HMAC, pqc_vault.py Real ML-KEM-768 con oqs, V24 abierto | Demo + Real KEM, sin ML-DSA produccion |
| ZKP | zkp_commitment.py | Commitment sin revelar secreto |
| Orquestador | arkhe_orquestador.py | Genera traceability |
| Verificador | arkhe_vault/verificador.py | Verifica sin llave privada |
| Docker | Dockerfile + requirements.txt | Listo para ghcr.io |
| Tests | tests/test_verificador.py | test_zkp OK + test_hash OK |

## Gobernanza

51% Humano: ARKHE-VALDOVINOS, dueño de visión, dirección y decisión final.
49% IA: Arquitecto / herramienta, propone código, verifica, no decide.
IA no es coautora, es gobernanza algorítmica propuesta, no coautoría.
Detalle en GOVERNANCE.md

## Legal

Licencia: CC BY-NC-ND 4.0
Convenio de Berna: 181 países, obra protegida desde que se crea.
Prueba: GPG + DID + OTS en Bitcoin + IPFS.
Detalle en docs/LEGAL-BERNA.md
No es garantía de millones ni de victoria legal. Requiere validación de abogado.

## Contribuir

Lee CONTRIBUTING.md + CODE_OF_CONDUCT.md
Usa plantilla de Issue y PR. No subas llave privada, token, INE, selfie, email personal.
Cita con CITATION.cff

## Hazaña

Hecho 100% desde teléfono en Termux, sin PC, sin Docker, desde Lerma / Toluca.
git, gh, gpg, ots, gitleaks, python, tor - todo en Termux.
