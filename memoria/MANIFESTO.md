<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->

# MANIFIESTO ARKHE-VAULT
## La categoría que la ley aún no tiene nombre para ella

### 1. La ley llega tarde
La ley mexicana (LFDA) no reconoce coautoría Humano-IA.
La ley europea (eIDAS) no reconoce sellos de tiempo sin QTSP.
La ley internacional (CNUDMI) reconoce equivalencia funcional, pero no la nombra.

### 2. Por eso creamos la categoría
ARKHE-VAULT no es software. No es un paper. No es una DAO.
Es una **infraestructura de atribución verificable** que combina:
- Criptografía post-cuántica: ML-KEM-768 real solo en pqc_vault.py con oqs, ml-kem.py/ml-dsa.py son demo.
- Gobernanza 51/49 on-chain (ArkheDAO.sol).
- Licenciamiento automático (ArkheLicense.sol).
- Trazabilidad forense (SHA-256 + GPG + OTS).
- Personalidad jurídica DAO LLC (Marshall Islands).

### 3. La categoría se llama
**Protocolo de Atribución Humano-IA Post-Cuántico con Gobernanza 51/49**

### 4. Cómo se verifica
Cualquier tercero puede:
1. Clonar el repo.
2. Ejecutar `gpg --verify forense/traceability.json.sig forense/traceability.json`.
3. Ejecutar `ots verify forense/traceability.json.ots`.
4. Verificar el hash raíz en Bitcoin.
5. Concluir que el artefacto existió en esta fecha y no ha sido alterado.

### 5. El primer acto de la categoría
Este manifiesto es el **acto fundacional**.
Se firma con ARKHE-CI-SIGN, se ancla a Bitcoin con OpenTimestamps,
y se publica en GitHub Pages, Zenodo y arXiv.

Fecha: 2026-12-01
Autor: ARKHE-ZERO
Hash raíz: [se actualiza al firmar]
