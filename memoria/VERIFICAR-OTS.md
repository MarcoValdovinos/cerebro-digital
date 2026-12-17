<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# Verificar proofs OpenTimestamps

Hay proofs `.ots` para el manifiesto de traceability, el manifiesto del proyecto y el paquete paper. Su presencia no significa que estén confirmados ni que correspondan a los archivos actuales. El estado debe comprobarse en Termux; en el entorno de revisión no estaba instalado `ots`.

## Comprobación en Termux

Los proofs/archivos de v9 se dejaron intactos en este parche. Los cambios locales a README/docs sí hacen que algunos hashes del árbol en `forense/traceability.json` ya no correspondan al checkout. Para comprobar el snapshot v9 y evitar mezclarlo con el parche, usa un checkout limpio de `3a88c66`. Desde la raíz en Termux:

```bash
git status --short
git rev-parse --short HEAD
```

Confirma que el árbol está limpio y que HEAD es `3a88c66`. Luego verifica los hashes distribuidos:

```bash
sha256sum -c forense/traceability.json.sha256
sha256sum -c MANIFESTO.md.sha256
sha256sum -c paper/arkhe-v9.tar.gz.sha256
```

Después inspecciona y verifica cada proof:

```bash
ots info forense/traceability.json.ots
ots verify forense/traceability.json.ots

ots info MANIFESTO.md.ots
ots verify MANIFESTO.md.ots

ots info paper/arkhe-v9.tar.gz.ots
ots verify paper/arkhe-v9.tar.gz.ots
```

Conserva el resultado junto con la fecha, la versión de `ots` y el commit revisado. No copies hashes de capturas ni de versiones anteriores.

## Interpretación y límites

- Si el proof está pendiente, la fecha de Bitcoin aún no está confirmada: no lo describas como confirmado.
- Si el comando falla, hay una discrepancia o el proof no se puede asociar al archivo exacto, no lo uses como evidencia de ese archivo.
- `sha256sum -c` comprueba bytes contra un sidecar, no confirma Bitcoin.
- Un timestamp puede apoyar que un compromiso de datos existía a más tardar en cierto momento; no prueba autoría, identidad civil, titularidad ni admisibilidad judicial.
- No uses `ots upgrade`, no reemplaces archivos `.ots` y no vuelvas a sellar durante esta revisión: esas operaciones cambian artefactos y requieren aprobación.

Los documentos de auditoría previos contienen estados observados en fechas pasadas y posibles discrepancias de proofs. Hasta ejecutar esta guía en Termux sobre el checkout exacto, el estado actual se considera **no verificado**.
