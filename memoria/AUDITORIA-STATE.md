# AUDITORIA-STATE
fase: 0-reconocimiento
commit: 82a2bae
cadena: 61e57a -> 000017 -> 00000303 -> 00000011 VERIFICADA
ots: daaad32e attestations 980126 + 980131
balance_deployer: 77360449693407 wei = 0.000077 ETH
bloqueo: LIMON falta faucet para registrar ARKHE-0001
sucio: M sellar.py + ?? abi_min_backup.json
gates_APRUEBO_pendientes: squash, force-push, rm-versionados, rotacion-llaves, rewrite-historia
hallazgos:
  A01: save_sk NoEncryption en ~/.arkhe/keys
  A02: load_sk fallback a llave por defecto
  A03: anti-replay clear() a 10000 permite replay
  A04: guardian redacta payload/contexto
  A05: _get_sig hex/base64 ambiguo
  A06: core ABF 24 lineas sin integracion
  A07: kronos index.js solo re-exporta
  A08: tests 5 archivos <800B cobertura insuficiente
  A09: merkle proof null en impar, verificar manejo null en verifier
  A10: store readJsonl omite corruptas ultimas 2 lineas, recoverTail trunca sin backup
  A11: lock stale 5min pid reuse race en store.js
  A12: test_fuzz solo hashlib, no fuzz signer/verifier/guardian
  A13: dilithium-py 1.5.1 vs ML-DSA-87 usado en tests, verificar version real
fase: 1-consistencia-cripto
  A14: anchor.js codigo muerto sin caller, appendFile sin fsync/lock
  A15: verifyInclusion null continue OK, A09 resuelto
  A16: domain separation hashLeaf != plain OK, verificar prefijo 0x00/0x01
  pytest: 11 passed
  A17: JS tests 0/2 fail ERR_MODULE_NOT_FOUND @kronos/sha256-verifier workspace sin link
  A18: anchor confirmado muerto, sin caller, sin fsync/lock
fase: 1-cerrada domain-separation 0x00/0x01 OK
  A19: CI sin JS, test.yml solo pytest, pnpm install nunca corrido, node_modules ausente
fase: 2-hardening signer/guardian/verifier
  A19-CORREGIDO: CI SI cubre JS via kronos-ci.yml pnpm install + pnpm test, fallo solo local sin pnpm install
fase: 2-hardening guardian
  A03-CONFIRMADO: api/guardian.py:52-53 clear() anti-replay
  A03-REFINADO: clear() solo fallback memoria, Redis setex 60s OK
  A20: GENESIS_HASH hardcodeado GENESIS_HASH_00000000, no hash real
  GOOD: compare_digest admin+token, XFF solo si TRUSTED_PROXY, fail-closed env
fase: 2-hardening guardian CERRADA
  GOOD: flock+fsync+replace atomico, HMAC+compare_digest, redaccion token/payload, ventana 60s
  A03-RACE: check-then-mark no atomico, usar Redis SET NX EX 60
  A03-CLEAR: fallback memoria clear() >10000 re-permite replay
  A23-BLIND: defensa OFF no loguea acciones, solo toggle
  A20: GENESIS literal no hash
  A24-LOW: honeypot substring evitable
fase: 3-higiene repo INICIO
  REGLA: squash 82ed0de..4ca8050 solo con APRUEBO, no ejecutado
  REGLA: abi_min_backup.json NO commitear
  PENDIENTE: decidir AUDITORIA-SATOSHI.txt, generar_certificado_html.py, satoshi-sentinel.md/.sha256, solfeggio.ots/.bak
  FASE3-CLASIFICAR: status solo abi_min_backup.json, resto tracked o ignorado por verificar
  FASE3-LIMON: satoshi-sentinel.sha256 0 bytes, no commitear vacio
  FASE3-CERRADA-PARCIAL: 5 archivos ya tracked, unico untracked abi_min_backup.json NO commitear
  F3-1 LIMON: satoshi-sentinel.sha256 tracked vacio 0 bytes
  F3-2 SUPOSICION: satoshi-sentinel.md 1312/2420 = ML-DSA-44, conflicto con ML-DSA-65 1952/3309
  F3-3: generar_certificado_html.py es stub, no genera HTML
  F3-4 SUPOSICION: Genesis 57.83 BTC sin fuente
  SQUASH 82ed0de..4ca8050 = 3 commits, sin APRUEBO no ejecutado
fase: 4-CI/CD INICIO
  F3-CIERRE: sha real satoshi-sentinel.md cf7fd431e972ac39739650a071d68c81eae41f0445a0f64d90fe6046b8b2b2ea, .sha256 vacio
  F3-CIERRE: certificado_oro_animado.html NO existe, QR hash es solfeggio daaad32e, no certificado
  F3-CIERRE: ARKHE-0002-PQC firma 3309B ML-DSA-65, conflicto 2420 resuelto a favor evidencia
  FASE4-PARCIAL: lock.yml pinning SHA OK, permissions minimos OK salvo agent write
  FASE4-PENDIENTE: pinning no-lock workflows, test negativo PQC en CI
  FASE4-CERRADA: pinning SHA OK salvo scorecard.yml tag sin SHA
  F4-1: scorecard.yml checkout@v4, scorecard-action@v2.5.0, upload-sarif@v3 sin SHA
  F4-2: setup-python SHA distinto publish vs test, attest SHA distinto release vs build-binaries
  F4-3: python 3.12 test vs 3.11 fuzz
  FASE4-PENDIENTE: confirmar test negativo firma PQC en test_signer/offline_verify
  FASE4-CIERRE-REAL: test_tampered_fails negativo SI en CI
  F4-4: test_offline_verify ML-DSA-87 vs evidencia ML-DSA-65, documentar mapeo
fase: 5-docs INICIO arquitectura.md paths reales + receipt versionado propuesto
  FASE5-0: docs/ARCHITECTURE.md YA existe, NO crear arquitectura.md duplicado
  FASE5-PATHS: api/main+guardian, arkhe_auth/arkhe_invariants solo, kronos monorepo pnpm, evidencia-solfeggio bloques+PQC+pacto
  FASE5-1: ARCHITECTURE.md desactualizado, dice /v1/audit + PostgreSQL que no existen, real keys/sign/verify + guardian + ledger jsonl
  FASE5-2: mapeo PQC API ML-DSA-87 vs evidencia ML-DSA-65 vs satoshi 44 sin documentar
  FASE5-ALERTA: verificar arkhe-key*.pem tracked, no imprimir llaves
  FASE5-CERRADA: ARCHITECTURE.md corregida con realidad auditada, arquitectura.md NO creado para no duplicar
  F5-3: CORS * en api/main.py
  F5-4: GET / x3 duplicado en main.py
  F5-KEYS: privadas NO en git, solo .pub
  F5-PG: PostgreSQL no existe, ledger jsonl
  PROPUESTO: arkhe-receipt-v1 + kronos-receipt-v1, no implementado
  FASE6-INICIO: cierre global auditoria + re-chequeo faucet solo-lectura, sin tx sin APRUEBO
  FASE5-OK: dedup 5df2f42, STATE limpio
  F6-1: sellar.py sin abort si existe True, revert gastando gas
  F6-2: guard bal<need sin gas, falta need+gas*gasPrice
  F6-3: sellar.py hardcode 0001, parametrizar para 0002
  F6-4: abi desde ~/abi_local.json, abi_min_backup.json es backup local
  F6-CIERRE: balance 0.000077 ETH verificado, existe False 0001+0002, falta 0.000924 ETH para need+gas
  F6-FAUCET: QuickNode/thirdweb primero, CDP 0.0001 x10-11 claims, Alchemy 0.1 solo si mainnet califica
  F6-GATES-SIN-APRUEBO: squash, force push, rm versioned, rotacion llaves, rewrite historia, sellar.py tx
  FASE7-INICIO: fixes pendientes F3+F4 verificacion solo-lectura, sin editar sin APRUEBO
  F7-1: satoshi-sentinel.sha256 vacio 0 bytes
  F7-2: satoshi 1312/2420 = ML-DSA-44 en conflicto con API 87 y evidencia 65
  F7-3: generar_certificado_html.py stub 810 bytes, no genera HTML
  F7-4: scorecard.yml sin SHA, 3 actions por tag
  F7-5: setup-python SHA dividido a26af69 vs 0b93645, Python 3.11 vs 3.12
  F7-1-RESUELTO: satoshi-sentinel.sha256 llenado con cf7fd431... verificado por sha256sum -c
  F7-3-LIMON: certificado_oro_animado.html no existe en repo ni downloads, no inventar
  F7-6-CRITICO: API etiqueta Ed25519 32B como ML-DSA-87 2592B, API no hace PQC, signer real Ed25519+GPG
  F7-3-LIMON: certificado_oro_animado.html sigue faltante
  F7-6-REFINADO: ML-DSA-87 real en launcher.py oqs 4896B + tests dilithium_py, API/core Ed25519 mislabeled, 2 impl paralelas sin unificar
  F7-6-CERRADO-MAPEO: launcher --pq ML-DSA-87 real, API/MCP etiquetan Ed25519 como ML-DSA-87
  F7-7-PENDIENTE: verificar tipo retorno load_pk vs b64encode, posible TypeError en /v1/keys y MCP
  F7-7-CONFIRMADO: load_pk devuelve objeto Ed25519, b64encode en api/main.py:23 y mcp_server/server.py:23 da TypeError, keys roto
  F7-7-FIX-PENDIENTE: public_bytes Raw antes de b64encode, sin APRUEBO no aplicar
  F5-CONFIRMADO: CORS * en api/main.py
  F7-7-FIX: api+mcp keys Ed25519 raw 32B, sin TypeError, sin etiqueta ML-DSA-87
  F7-7-CERRADO: 5a03c00 api+mcp Ed25519 raw 32B
  ABI-BACKUP-PENDIENTE: abi_min_backup.json sin trackear, revisar antes de pushear
  F5-CONFIRMADO: 3x GET / en api/main.py 66,76,82, 2x root 77,83, gana ultima, resto muerto
  ABI-BACKUP-SEGURO: 491B solo ABI registrar+existe, 0 secretos, sin trackear
  F5-FIX: api/main.py 1x GET / FileResponse web/index.html, guardian SI montado, import duplicado limpio
  F5-PENDIENTE-REAL: f4d25c8 solo STATE, api sin cambio, parche fallo por indent en linea 66 dentro de if WEB_DIR
  F5-CORRECCION: FastAPI gana primera ruta, no ultima, WEB_DIR existe->/app/, no existe->web/index.html, 3er / muerto borrado
  F5-FIX-REAL: api/main.py 2x GET / condicionales, 3er duplicado borrado
  F5-CERRADO: 40ec754 2x GET / condicionales, 3er muerto borrado
  F5-RESTO: CORS * pendiente decision origenes PWA, no restringido
  F6-PENDIENTE: sellar.py existe abort, gas guard, hard-coded 0001
  F6-CORRECCION: sellar.py no existe en repo, F6 era script propuesto no commiteado, crear desde cero con existe+gas+sin hard-code si se decide
  F6-CORRECCION2: sellar.py SI existe en docs/evidencia-solfeggio/sellar.py, 049c0bb mensaje erroneo, leer completo para existe/gas/hard-code
  F6-FIX: sellar.py argv moneda + abort existe + guard need+gas + check cuenta + ABI repo primero, sin tx sin APRUEBO
  F6-CERRADO: 73378c4 sellar guards existe+gas+argv+cuenta
  F4-PENDIENTE: scorecard SHA pinning, setup-python SHA, python 3.11 vs 3.12
  F4-CONFIRMADO: scorecard tags v4/v2.5.0/v3 sin SHA, setup-python 2 SHA distintos, python 3.11 vs 3.12 split
  F4-MAPA: scorecard unico con tags, checkout 2 SHA, attest 2 SHA, setup-python 2 SHA, python split 3.11/3.12, requires >=3.10
  F4-REGLA: no inventar SHA scorecard, resolver con ls-remote
  F4-SCORECARD-CERRADO: ed2f01f pin sha verificado
  F4-SETUP-PYTHON: publish sha a v5, build/fuzz python 3.11->3.12 pendiente verificar
  F4-SETUP-CERRADO: f02e3aa setup-python v5 + python 3.12 en 4 workflows
  F4-PENDIENTE: checkout split + attest split, verificar v4.2.2/v2 con ls-remote
  F4-CHECKOUT-ATTEST: unificado a checkout v4.2.2 + attest v2 verificado ls-remote
  F4-CERRADO: scorecard pin + setup-python v5/3.12 + checkout v4.2.2 + attest v2
  F3-ABIERTO: satoshi ML-DSA mapa pendiente
  F4-CERRADO-COMPLETO: f1e470d comentario publish
  F3-MAPA: satoshi 1312/2420=ML-DSA-44, evidencia=ML-DSA-65, API=ML-DSA-87, 3 niveles sin justificacion
  F3-DUPLICADO: 2 satoshi-sentinel.md raiz 480B vs workflows 2310B, cierre solo en STATE no en archivo
  F3-EVIDENCIA: JSON ML-DSA-65 campo real pendiente ver, cert 810B pendiente ver
  F3-DUPLICADO-MAPA: workflows .md no corre como workflow, raiz sin tarea agente, cert stub hash hardcodeado, JSON usa firma_hex/pubkey_hex
  F3-RAIZ-CERRADO: satoshi 1312/2420 etiquetado ML-DSA-44, mapa 44/65/87, hueco3 verificar, workflows .md no corre
  F3-PENDIENTE: workflows satoshi etiquetar + cert stub marcar
  F3-CERRADO: raiz + workflows etiquetado ML-DSA-44, cert marcado STUB, workflows .md no corre sin APRUEBO
  F3-CERRADO-COMPLETO: 7d3e6be workflows + cert stub
  F5-ABIERTO: CORS * pendiente decision origenes PWA
  F5-CORS-MAPA: api/main.py:17 CORS * x3, F5 GET cerrado 40ec754, resto solo CORS
  F5-CORS-DECISION: configurable por env, sin inventar origenes PWA
  F5-CORS-FIX: api/main.py ARKHE_CORS_ORIGINS por coma, default ["*"], sin origenes inventados
  F5-CORS-FIX: api/main.py ARKHE_CORS_ORIGINS por coma, default ["*"], sin origenes inventados
  F5-CORS-VERIFICADO: env a.test/b.test -> lista, default -> ["*"], guardian exige ARKHE_SECRET+ADMIN_TOKEN
  F5-CERRADO: CORS env verificado a.test/b.test + default *, 50adb67 STATE
  F7-6-ABIERTO-DECISION: 2 impl paralelas sin unificar, mapeo cerrado, falta decision
  F7-6-MAPA: launcher ML-DSA-87 oqs 4896B real, API/core Ed25519 solo, MCP docstring 20 mislabel ML-DSA-87 vs return Ed25519
  F7-6-DECISION: no unificar ahora, 2 caminos separados, solo corregir etiqueta MCP
  F5-998418a-ACLARADO: solo STATE, no duplico parche
  F7-6-FIX: mcp_server/server.py docstrings PQC/ML-DSA-87 -> Ed25519, retorno ya era Ed25519, sin cambio logica
  F7-6-CERRADO: 410f9ec MCP docstrings Ed25519, COMPILE-OK, grep verificado
  F7-6-BARRIDO: .py sin mislabel API/MCP/core, launcher ML-DSA-87 oqs real, test_offline_verify pendiente verificar import PQC real
  F7-6-TEST-REAL: test_offline_verify dilithium_py ML_DSA_87 real, no mislabel
  FASE7-CODIGO-CERRADO: F3+F4+F5+F7-6 cerrados, solo F6 tx pendiente faucet
  F6-BALANCE-RECHECK-15DIC: 77360449693407 wei = 0.000077 ETH, sin cambio, falta 0.000924 ETH, LIMON falta faucet, sin tx
