<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# Verificación técnica — ARKHE-VAULT-GLOBAL

Estas instrucciones describen comprobaciones técnicas, no una prueba automática de autoría ni una certificación legal. No ejecutes comandos que modifiquen proofs o manifiestos sin autorización.

## 1. Comprobar el hash del manifiesto

Desde la raíz del repositorio:

```bash
sha256sum -c forense/traceability.json.sha256
```

`OK` significa que los bytes del JSON coinciden con el hash guardado en el archivo `.sha256`. No demuestra que los datos del manifiesto sean verdaderos ni que el manifiesto esté firmado por una identidad confiable.

## 2. Comprobar firmas

Sigue [`VERIFICAR-FIRMAS.md`](VERIFICAR-FIRMAS.md). La clave pública ARKHE-CI-SIGN no está versionada en este repo. No aceptes como auténtica una clave importada sin comparar su fingerprint por un canal independiente.

## 3. Comprobar OpenTimestamps

Sigue [`VERIFICAR-OTS.md`](VERIFICAR-OTS.md). Solo reporta un timestamp como confirmado si `ots verify` valida el proof para el archivo exacto y el resultado de `ots info`/verificación no queda pendiente. Los proofs actuales necesitan comprobación desde Termux.

## 4. Comprobar el manifiesto contra el árbol

```bash
python3 arkhe_vault/verificador.py --trace forense/traceability.json
```

Este script compara SHA-256 de rutas listadas con sus valores en JSON. No verifica GPG, OTS, identidad, secretos ni validez legal. Los cambios documentales locales de la revisión C2 hacen que los hashes previos del manifiesto para esos archivos ya no coincidan; no interpretes un resultado negativo del árbol modificado como una prueba sobre el baseline anterior.

## 5. Qué no concluye la verificación

Un hash, firma o timestamp no identifica automáticamente al autor civil, no acredita titularidad, no garantiza anonimato y no determina la admisibilidad o el peso de una evidencia ante un tribunal. El repositorio no es asesoría legal ni certificación judicial. Consulta a un abogado para asuntos jurídicos.

No pegues en issues o chats llaves privadas, identificaciones ni datos personales. No compartas outputs que contengan valores sensibles.
