<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# Diagnóstico estratégico — ARKHE-VAULT-GLOBAL

Fecha de corte: 2026-12-17
Etapa: 0/7 — Diagnóstico estratégico, cerrada
Baseline local observado: `3a88c664f771ddc0c266e757583032691437711c`
Rama del worktree: `improved-carnival`
Rama por defecto remota: `main`

## Resumen ejecutivo

El repositorio es **público** y contiene documentación, prototipos Python y Solidity, pruebas, automatizaciones CI y artefactos de integridad. La descripción más defendible hoy es: **prototipo y conjunto de evidencias para explorar integridad y trazabilidad de archivos**. No hay evidencia suficiente para describirlo como un producto listo para producción, una entidad legal constituida, una implementación completa de criptografía poscuántica, una DAO con gobernanza 51/49 efectiva o un servicio legal de certificación.

La brecha principal es entre las afirmaciones de algunos documentos y lo que implementan los archivos ejecutables. Ya hay notas de auditoría en el propio repo que reconocen varias de estas brechas. Deben tratarse como límites vigentes, no como correcciones ya realizadas.

## Baseline y evidencia observada

- HEAD del worktree: `3a88c664f771ddc0c266e757583032691437711c`; sustituye el SHA anterior `8abe872` como baseline de este diagnóstico.
- GitHub muestra `main` como rama por defecto, visibilidad `PUBLIC`, una estrella y cero forks al momento de la consulta. El worktree local está en `improved-carnival`.
- GitHub reporta el PR #5 fusionado y las cinco ejecuciones más recientes consultadas aparecen exitosas (CodeQL, Guardian-01, Guardian-02 y Pages). Esto no equivale a ocho checks ni demuestra que cada componente sea seguro o válido para producción.
- El árbol contiene `README.md`, `MANIFESTO.md`, código bajo `src/`, prototipos raíz, contratos, pruebas, workflows, documentos legales y paquetes de evidencia en `forense/`, `paper/`, `funding/` y `legal/`.
- El manifiesto de trazabilidad declara 69 archivos y contiene hashes SHA-256 y compromisos. Su contenido muestra el estado registrado por ese manifiesto; no verifica por sí mismo la veracidad de identidad, autoría o afirmaciones legales.
- Se confirmó `sha256sum -c forense/traceability.json.sha256` como `OK` en este checkout.
- La verificación GPG no se pudo completar: `gpg --verify` informó que no hay clave pública para el firmante. El archivo `.sig` está presente, pero su identidad no queda autenticada en este entorno.
- OTS no se pudo verificar localmente: el comando `ots` no está instalado. Hay archivos `.ots`, pero la documentación (`docs/VERIFICAR-OTS.md`) registra estados pendientes y discrepancias previas entre el sello de `traceability.json` y el archivo actual. No afirmar confirmación de Bitcoin sin una verificación actual y reproducible.
- Los 34 archivos Markdown rastreados comienzan con el header estándar CC BY-NC-ND 4.0. Esto confirma presencia del header, no la interpretación legal de cada artefacto ni titularidad.
- `python -m compileall -q .` terminó sin errores. `pytest` no está disponible en este entorno (`pytest: command not found`), así que no hay resultado local de la suite. No se ejecutó ni se divulga salida de un escaneo de secretos; la solicitud de gitleaks fue denegada para evitar revelar hallazgos.

## Mapa claim → evidencia → brecha

| Claim o mensaje | Evidencia en el repo / entorno | Brecha y formulación segura |
|---|---|---|
| “Sellar autoría sin revelar identidad” (`README.md`) | `arkhe_orquestador.py`, `forense/traceability.json`, firma y sello; documentos declaran seudónimo. | Un hash, una firma y un timestamp pueden apoyar integridad, atribución a una clave y existencia temporal; no demuestran por sí solos quién creó una obra ni preservan anonimato operacional. Decir “prototipo de registro de integridad y trazabilidad con seudónimo”, no “prueba legal de autoría”. |
| “100% desde teléfono en Termux” (`README.md`) | README y manifiesto narran ese proceso. | No hay una prueba reproducible en el repositorio que confirme todo el proceso en Termux. Tratarlo como relato del autor, no como propiedad técnica validada independientemente. |
| Manifiesto/archivos “sellados” | `forense/traceability.json`, `.sha256`, `.sig`, `.ots`; hash del JSON comprobado como correcto en este checkout. | GPG no verificó identidad porque falta la clave pública confiable; OTS no se pudo ejecutar y la documentación registra sellos pendientes/discrepancias. Diferenciar “artefactos presentes” de “firma autenticada” y “timestamp confirmado”. |
| “ML-KEM-768 real” (`README.md`, `MANIFESTO.md`) | `src/crypto/pqc_vault.py` invoca `oqs.KeyEncapsulation("ML-KEM-768")`; `docs/AUDIT-CONTRATOS.md` identifica limitaciones. | La función obtiene un secreto compartido pero no lo usa para cifrar `mensaje`; el mensaje sale en Base64, y no devuelve una ruta útil de descifrado ni persiste la clave privada. El código demuestra una llamada a liboqs, no un flujo de cifrado de mensajes listo para producción. |
| `ml-kem.py` / `ml-dsa.py` como PQC | Ambos archivos declaran explícitamente que son demos. `ml-kem.py` deriva un secreto de forma que no coincide con el encapsulado; `ml-dsa.py` usa HMAC y `dsa_verify` solo comprueba longitud. | No son implementaciones FIPS 203/204 ni sirven para seguridad. El README advierte demo; conservar la advertencia y no presentarlos como criptografía PQC funcional. |
| “ML-DSA-87” o firma poscuántica, mencionado en materiales del baseline | No existe implementación ML-DSA de producción en `src/crypto/`; `ml-dsa.py` es demo HMAC. | Claim no respaldado. No hay ML-DSA de producción; no publicar compatibilidad ni firma poscuántica. |
| “ZKP” (`zkp_commitment.py`, tabla de módulos) | El código genera un hash/commitment; `docs/AUDIT-ORQUESTADOR.md` nota que el nonce está en claro. | No hay prueba de conocimiento cero. Llamarlo “compromiso hash experimental” hasta implementar y revisar un protocolo ZK apropiado. |
| “Gobernanza 51/49 on-chain” (`MANIFESTO.md`) | `src/core/ArkheDAO.sol` permite crear propuestas, votar y ejecutar; autor único controla creación y ejecución. | No codifica porcentajes 51/49; no limita un voto por dirección; votación admite IDs no existentes; no hay evidencia de despliegue. Es un contrato de demostración centralizado, no gobernanza efectiva. |
| Licenciamiento automático / comercial (`ArkheLicense.sol`) | Contrato con precio fijo de `0.1 ether`, marca direcciones como licenciadas y emite evento. | No hay despliegue documentado ni auditoría; no hay retiro de fondos ni manejo de sobrepago o revocación, según `docs/AUDIT-CONTRATOS.md`. No venderlo como servicio operativo. |
| DAO LLC / personalidad jurídica en Marshall Islands (`MANIFESTO.md`, `legal/ACTA_CONSTITUTIVA.md`) | Existe un borrador de acta y menciones en pitch/paquetes legales. | No se encontró evidencia de constitución, registro, agente o asesoría legal completada. Presentarlo como borrador/propuesta, no como entidad constituida. |
| Solicitud de marca / registro de autor | Hay borradores y paquetes bajo `legal/impi/` y `legal/indautor/`. | No se observó acuse, número de expediente ni certificado. No afirmar que la marca u obra ya está registrada. |
| “Convenio de Berna”, protección o evidencia utilizable ante tribunal | `docs/LEGAL-BERNA.md` y otros textos contienen explicaciones y descargos “no soy abogado”. | Este diagnóstico no valida interpretaciones jurídicas ni admisibilidad. Un timestamp/hash no equivale a decisión judicial, asesoría legal ni certificación oficial. Someter claims y trámites a abogado competente. |
| Licencia CC BY-NC-ND 4.0 | Existe `LICENSE` y el header aparece en 34/34 archivos `.md` rastreados. | El header no es evidencia de titularidad y no establece por sí solo el estado de registros. Confirmar que la licencia aplica al código/artefactos deseados y que las licencias de dependencias y contenido son compatibles. |
| GitHub Actions “verde” / controles | Cinco últimas ejecuciones consultadas fueron exitosas; hay workflows de CodeQL, integridad, OpSec, legal y Pages. | CI valida solo los checks configurados en esas ejecuciones; no sustituye pruebas completas, auditoría externa ni verificación criptográfica. La suite local no se ejecutó por falta de `pytest`. |
| Producto/servicio y adopción | Hay páginas, paquetes de pitch y un release referenciado en README. | No se observó API/SaaS operativa, SLA, términos comerciales, caso de uso externo ni adopción demostrada. No asumir mercado o ingresos. |

## Estado por conversión

| Conversión | Estado sustentado por evidencia |
|---|---|
| C1 — Conceptos → software confiable | **Abierta / prototipo.** Hay código, pruebas y CI; las demos PQC no son cripto, el flujo ML-KEM no cifra el mensaje, contratos no auditados/desplegados y los tests locales no corrieron. |
| C2 — Claims → claims respaldados | **Abierta / prioridad inmediata.** README contiene algunas advertencias útiles, pero manifiesto, pitch y textos legales mantienen afirmaciones que exceden la evidencia. |
| C3 — Adopción → casos reales | **Abierta.** Sin uso externo verificable identificado en este inventario. |
| C4 — Auditoría independiente | **Abierta.** No se encontró auditoría externa independiente de contratos, criptografía o claims legales. |

No se asignan porcentajes de avance: el baseline anterior “20% / 10%” no tiene una métrica reproducible asociada.

## Hallazgos E01–E12

Los hallazgos están abiertos hasta que exista evidencia que cierre cada brecha. “Parcial” indica evidencia parcial, no resolución.

| ID | Severidad | Área | Estado | Hallazgo |
|---|---|---|---|---|
| E01 | Crítica | Negocio | Abierto | No se encontró oferta de producto operativa, precios aprobados, SLA ni términos de servicio. No inventar ni publicar pricing. |
| E02 | Crítica | Claims / técnico-legal | Abierto | Algunos textos presentan capacidades legales, DAO, PQC y prueba de autoría más allá de lo que código y evidencia sostienen. Revisar claim por claim antes de promoción. |
| E03 | Alta | Producto | Abierto | No se identificó un caso de uso externo validado ni adopción verificable. |
| E04 | Alta | Estándar | Abierto | No hay perfil de interoperabilidad completo ni una especificación estable implementada y probada de extremo a extremo. |
| E05 | Alta | Auditoría | Abierto | No se encontró auditoría independiente de contratos o criptografía. |
| E06 | Alta | Marca | Abierto | ARKHE-ZERO / VAULT-GLOBAL / SYCRO aparecen como jerarquía propuesta, no como arquitectura de marca aprobada. |
| E07 | Medio | Negocio | Abierto | No se halló un modelo de ingresos validado; los materiales de funding son propuestas, no evidencia de ingresos. |
| E08 | Medio | Legal / privacidad | Abierto | Hay documentos legales y borradores, pero no se verificó un paquete vigente de ToS, DPA y análisis LFPDPPP para un servicio real. |
| E09 | Medio | Operación | Abierto | No se identificaron soporte operativo, SLA, respuesta a incidentes ni continuidad de un servicio en producción. |
| E10 | Medio | Integridad | Parcial / abierto | SHA-256 del manifiesto coincide; existen `.sig` y `.ots`, pero falta verificar firma con clave pública confiable y OTS actual. Documentación contiene notas de estado/discrepancia que requieren reconciliarse. |
| E11 | Bajo | Comunidad / estándar | Abierto | No se identificó un proceso público de RFC o gobernanza de cambios del protocolo. |
| E12 | Bajo | Documentación | Abierto | Hay documentación útil, pero presenta afirmaciones y estados contradictorios entre README, MANIFESTO, docs, pitch y código; la fecha/estado de algunos reportes es anterior al baseline. |

## Semáforo al cierre de Etapa 0

| Producto | Legal | Estándar | Auditoría | Marca | Negocio | Técnico |
|---|---|---|---|---|---|---|
| 🔴 Prototipo | 🔴 No validado | 🟡 Parcial | 🔴 Sin tercero | 🟡 Propuesta | 🔴 Sin modelo validado | 🟡 Código/CI parcial |

## Decisiones que requieren aprobación humana

1. **A — Visibilidad:** el repo ya está público en GitHub. Decidir si se mantiene público o si el propietario cambia visibilidad; el diagnóstico no cambia esa configuración.
2. **B — Marca:** decidir si ARKHE-ZERO será marca paraguas, con VAULT-GLOBAL como infraestructura y SYCRO como interfaz comercial, o elegir otra jerarquía.
3. **C — Orden:** propuesta: primero C2 (matriz de claims y correcciones documentales), luego C1 (correcciones de software). No modificar criptografía, contratos ni claims legales sin el APRUEBO requerido.

## Siguiente etapa sugerida

Etapa 1 — Matriz de claims: registrar cada afirmación pública, su archivo, evidencia reproducible, limitación, texto seguro propuesto y responsable de aprobación. Las correcciones de textos legales deben revisarse con asesoría legal; no convertir borradores en asesoría o garantía.

No se requieren comandos Termux para cerrar Etapa 0. Para comprobaciones posteriores, ejecutar solo con herramientas instaladas y sin publicar datos sensibles:

```bash
git status --short
sha256sum -c forense/traceability.json.sha256
gpg --verify forense/traceability.json.sig forense/traceability.json
ots info forense/traceability.json.ots
```

La comprobación GPG requiere importar y confiar por un canal independiente la clave pública correcta; `ots info` no sustituye verificar la prueba en la red/calendario. No compartir salida que contenga secretos.
