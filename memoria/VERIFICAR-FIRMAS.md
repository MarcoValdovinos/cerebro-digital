<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# Verificar firmas OpenPGP

## Formato observado y estado de clave

Los cinco archivos `.sig` del repositorio inspeccionados son firmas detached de OpenPGP, no firmas raw Ed25519:

- `MANIFESTO.md.sig`
- `forense/traceability.json.sig`
- `paper/arkhe-v9.tar.gz.sig`
- `funding/v9/MANIFEST.txt.sig`
- `legal/indautor/MANIFEST.txt.sig`

Los paquetes de firma muestran algoritmo OpenPGP 22 (EdDSA) y key ID `3C38B6C60B799E00`. El fingerprint documentado para ARKHE-CI-SIGN es `B4556FCE61AF185A04D860C03C38B6C60B799E00`. Sin la clave pública no se verificó la curva concreta ni se pudo autenticar la asociación entre el fingerprint y el autor. No se encontró una clave pública en el repositorio. El workflow de integridad espera `ARKHE_PUBKEY` como secreto de Actions, pero eso no entrega la clave a quien clona el proyecto.

**Brecha:** proponer publicar `keys/ARKHE-CI-SIGN.asc` junto con fingerprint y huella de publicación solo después de comprobar el fingerprint por un canal independiente y recibir aprobación. No importar una clave de un servidor público por nombre/email sin validar el fingerprint.

## Comprobación reproducible

Los archivos firmados de v9 se dejaron intactos en este parche; los cambios a README/docs no cambian los bytes de `MANIFESTO.md`, `forense/traceability.json` ni los paquetes paper. Para reproducir la verificación del snapshot v9, usa un checkout limpio de `3a88c66`. Desde la raíz en Termux:

```bash
git status --short
git rev-parse --short HEAD
```

Confirma que el árbol está limpio y que HEAD es `3a88c66` antes de continuar. Comprueba primero que se dispone del archivo de clave pública confiable. No se incluye actualmente; no inventes ni descargues una clave como sustituto:

```bash
gpg --import /ruta/verificada/ARKHE-CI-SIGN.asc
gpg --fingerprint B4556FCE61AF185A04D860C03C38B6C60B799E00
```

Compara visualmente el fingerprint completo con una fuente independiente confiable. Solo si coincide, verifica los pares firma/archivo:

```bash
gpg --verify MANIFESTO.md.sig MANIFESTO.md
gpg --verify forense/traceability.json.sig forense/traceability.json
gpg --verify paper/arkhe-v9.tar.gz.sig paper/arkhe-v9.tar.gz
gpg --verify funding/v9/MANIFEST.txt.sig funding/v9/MANIFEST.txt
gpg --verify legal/indautor/MANIFEST.txt.sig legal/indautor/MANIFEST.txt
```

Interpretación:

- `Good signature` solo es confiable si GPG usó el fingerprint que acabas de validar.
- `Can't check signature: No public key` significa que no se ha verificado la firma.
- `BAD signature` indica que el archivo no coincide con esa firma; no lo uses como evidencia.
- La firma corresponde a los bytes del archivo objetivo, no a todo el árbol de trabajo. Los cambios locales de README/docs vuelven obsoletos algunos hashes incluidos en el manifiesto, aunque la firma del JSON del manifiesto siga verificando esos bytes. No firmar ni regenerar firmas hasta aprobación explícita.

El identificador de algoritmo del paquete OpenPGP no demuestra que exista una API Ed25519 en el repo ni que los contratos o el manifiesto usen ML-DSA.
