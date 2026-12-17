<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# ARKHE-ESTRATEGIA-STATE

Última actualización: 2026-12-17
Rol activo: ESTRATEGA-ORQUESTADOR ARKHE
Etapa actual: **1/7 — Claims y evidencia (EN CURSO)**
Etapa 0: cerrada y aceptada por el propietario.
Entregables: [`ESTRATEGIA-DIAGNOSTICO.md`](ESTRATEGIA-DIAGNOSTICO.md), [`CLAIMS-MATRIX.md`](CLAIMS-MATRIX.md)

## Baseline real

- Repositorio: `SYCRO-VALDOVINOS/ARKHE-VAULT-GLOBAL`
- Visibilidad remota: **público** (confirmado por GitHub; una estrella, cero forks en la consulta).
- Rama por defecto remota: `main`.
- Rama del worktree: `improved-carnival`.
- HEAD local observado: `3a88c664f771ddc0c266e757583032691437711c` (abreviatura `3a88c66`).
- Este HEAD reemplaza el baseline anterior `8abe872`.
- Decisiones confirmadas: mantener público; aprobar ARKHE-ZERO como marca paraguas provisional; C2 antes que C1.
- PR #5 figura fusionado; cinco ejecuciones recientes consultadas fueron exitosas. Esto no confirma ocho checks ni auditoría externa.
- Cambios de Fase 1: commit local autorizado, sin push. No se modificó configuración remota, release, tag ni precio.

## Evidencia comprobada y límites

- SHA-256 del manifiesto de trazabilidad: `OK` en el checkout inspeccionado.
- GPG: no verificable en el entorno; falta clave pública del firmante (`Can't check signature: No public key`).
- OpenTimestamps: artefactos presentes, pero `ots` no está instalado en este entorno. Se actualizaron instrucciones para Termux; no afirmar confirmación actual.
- Headers CC BY-NC-ND: presentes en 34/34 Markdown rastreados. No demuestra titularidad ni resuelve licencias de dependencias.
- `python -m compileall -q .`: terminó sin errores. `pytest` no está instalado; suite local no ejecutada.
- No se ejecutó escaneo de secretos ni se exponen hallazgos; la ejecución anterior fue denegada por riesgo de mostrar valores sin redactar.
- Código observado: `ml-kem.py` y `ml-dsa.py` son demos; `pqc_vault.py` llama a liboqs pero no cifra el mensaje con el secreto compartido; el contrato DAO no aplica 51/49 y no hay evidencia de despliegue; los contratos no tienen auditoría externa.

## Conversiones C1–C4

| ID | Nombre | Estado al cierre de Etapa 0 |
|---|---|---|
| C1 | Conceptos → software confiable | 🔴 Abierto — prototipo; brechas de cripto, contratos y suite local no validada. |
| C2 | Claims → claims respaldados | 🟡 En curso — matriz creada y correcciones documentales locales preparadas; pendiente verificación Termux, revisión y aprobación final. |
| C3 | Adopción → casos reales | 🔴 Abierto — sin caso de uso externo verificado. |
| C4 | Auditoría independiente | 🔴 Abierto — no encontrada. |

No usar porcentajes de progreso hasta definir un método de medición verificable.

## Pilares P1–P6

| ID | Nombre | Estado |
|---|---|---|
| P1 | Producto SaaS | 🔴 No se verificó producto operativo. |
| P2 | API empresarial | 🔴 No se verificó API empresarial. |
| P3 | Estandarización | 🟡 Propuesta/documentación; falta implementación interoperable. |
| P4 | Auditoría independiente | 🔴 No encontrada. |
| P5 | Empresa/licencia | 🟡 Borradores y contrato demo; no se verificó operación o constitución. |
| P6 | Marca tecnológica | 🟡 ARKHE-ZERO paraguas provisional aprobado; búsqueda de antecedentes y registro IMPI pendientes. |

## Hallazgos E01–E12

| ID | Sev. | Área | Estado | Nota de cierre |
|---|---|---|---|---|
| E01 | Crítica | Negocio | ⚪ Abierto | Sin producto operativo, pricing aprobado, SLA ni ToS identificados. |
| E02 | Crítico máximo | Claims | 🟡 Contención local | Errata/banner y parche documental preparados; no se promociona. Falta verificación OTS/GPG en Termux; no modificar snapshot v9. |
| E03 | Alta | Producto | ⚪ Abierto | Sin caso externo validado. |
| E04 | Alta | Estándar | ⚪ Abierto | Sin perfil completo de interoperabilidad implementado. |
| E05 | Alta | Auditoría | ⚪ Abierto | Sin auditor externo independiente identificado. |
| E06 | Alta | Marca | 🟡 Decisión tomada; registro pendiente | ARKHE-ZERO > ARKHE-VAULT-GLOBAL > SYCRO provisional; búsqueda de antecedentes/IMPI no hecha. No anunciar como registrada. |
| E07 | Medio | Negocio | ⚪ Abierto | Modelo de ingresos no validado. |
| E08 | Medio | Legal | ⚪ Abierto | Documentación no equivale a ToS/DPA/LFPDPPP revisados para un servicio real. |
| E09 | Medio | Operación | ⚪ Abierto | Sin SLA o soporte de producción identificados. |
| E10 | Medio | Integridad | 🟡 Parcial / abierto | Hash coincidía en baseline; cambios C2 vuelven obsoletos hashes de archivos editados. GPG sin clave pública; OTS no verificado localmente. |
| E11 | Bajo | Comunidad | ⚪ Abierto | Sin proceso RFC público identificado. |
| E12 | Bajo | Docs | 🟡 Mitigación local | Matriz creada, páginas principales corregidas en worktree; snapshots/paquetes históricos aún contienen claims y requieren revisión. |

## Panel estratégico

**Etapa:** 1/7 en curso — contención C2 local; E02 marcado CRÍTICO MÁXIMO.
**Conversiones:** C1 🔴 | C2 🟡 | C3 🔴 | C4 🔴
**Pilares:** P1 🔴 | P2 🔴 | P3 🟡 | P4 🔴 | P5 🟡 | P6 🟡 provisional
**Hallazgos abiertos:** 12 (E02 crítico máximo con contención local; E12 parcialmente mitigado; E10 pendiente de Termux).
**Riesgo central:** `MANIFESTO.md`, paper, traceability y firmas/proofs/checksums se mantienen intactos como snapshot v9; los README/docs corregidos son una capa local nueva y sus hashes no se han regenerado.
**Próximo gate:** verificar OTS/GPG en Termux y revisar la matriz antes de dar C2 por cerrada.

## Decisiones confirmadas por el propietario

- **A — Visibilidad:** mantener el repo público; no se cambió configuración remota. Mitigar claims en Etapa 1 y no promocionar antes de cerrar C2.
- **B — Marca:** ARKHE-ZERO como paraguas provisional > ARKHE-VAULT-GLOBAL infraestructura > SYCRO comercial. Antecedentes y registro IMPI pendientes; no afirmar registro.
- **C — Orden:** C2 antes de C1. Cambios de criptografía/contratos siguen requiriendo aprobación separada.

No se ejecutaron comandos OTS/GPG aquí. Las instrucciones exactas para Termux están en `docs/VERIFICAR-OTS.md` y `docs/VERIFICAR-FIRMAS.md`. Fase 1 autoriza commit local solamente; no push, tag ni regeneración de firmas/proofs. Fases 2 y 3 requieren APRUEBO separado.
