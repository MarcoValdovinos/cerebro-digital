<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# CONTRIBUTING

1. Usa seudónimo, nunca nombre real.
2. No subas secretos, usa `cut` para verificar.
3. Firma commits con GPG.
4. Corre `python3 arkhe_orquestador.py --dir . --out ./forense` antes de push.
5. Verifica `sha256sum -c forense/traceability.json.sha256` y `gpg --verify`.

Gobernanza: 51% Humano / 49% IA [PROPUESTA]
Licencia: CC BY-NC-ND 4.0
