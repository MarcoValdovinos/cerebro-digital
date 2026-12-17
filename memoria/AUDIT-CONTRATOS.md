<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# AUDIT-CONTRATOS - revisión estática no independiente
Revisado localmente contra el baseline `3a88c66` el 2026-12-17. No es auditoría externa ni valida seguridad para producción.
## ArkheDAO.sol
- pragma ^0.8.0, autorHumano = msg.sender, sin eventos, sin reentrancy (sin payable).
- RIESGO V23: sin logica 51/49, votar sin anti-doble-voto, votar ID inexistente crea votos fantasma, centralizado en autorHumano, sin multisig/timelock.
- Fix: validar _id < totalPropuestas, un voto por address por propuesta, eventos PropuestaCreada/Voto/Ejecutada, multisig o timelock, implementar 51/49 real o quitar promesa del manifiesto.
## ArkheLicense.sol
- licensePrice 0.1 ether, comprarLicenciaComercial payable, evento LicenciaComprada, sin reentrancy.
- RIESGO V22: sin withdraw, fondos bloqueados para siempre. Sin reembolso sobrepago, sin revocar, sin expiracion, sin transfer owner.
- Fix: withdraw solo owner + reembolso exceso + revoke + expiry + transferOwnership, o usar OpenZeppelin Ownable/ReentrancyGuard.
## pqc_vault.py
- Invoca `oqs.KeyEncapsulation("ML-KEM-768")`; el uso funcional de liboqs no se ejecutó en este entorno.
- `encapsular_secreto` retorna el mensaje en Base64 claro, no usa `shared_secret` para cifrar y no proporciona decapsulado con una clave persistida. No implementa ML-DSA.
- Conclusión: prototipo incompleto; no cifrar datos sensibles ni presentarlo como flujo de protección listo para producción.
- Fix: cifrar mensaje con shared_secret via AES-GCM, retornar nonce + ciphertext + public_key, guardar private_key o usar KEM persistente, anadir ML-DSA-65 para firma.
## Duplicacion V25
- legal/indautor/ = src/core/ y src/crypto/ duplicados. Elegir una fuente canonica, la otra debe ser symlink o generada, no copia manual.
## Deploy
- No se encontró evidencia de despliegue. Los contratos no están auditados externamente; no usarlos en producción.
