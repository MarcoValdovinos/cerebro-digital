# ARKHE-ZERO - Doble licencia: PolyForm Noncommercial 1.0.0 + Licencia Comercial Propietaria [PROPUESTA]
# 51% Humano / 49% IA - Gobernanza algoritmica, propuesta, no coautoria legal [PROPUESTA]
# Autor humano: ARKHE-ZERO - Seudonimo publico, identidad real en sobre cerrado INDAUTOR
# CC BY-NC-ND 4.0 solo para documentacion, no para codigo
# SLSA v1.2 Build Provenance - Guia NHI Mgmt Group actualizada 24 oct 2026, texto proporcionado por usuario. URL [SIN VERIFICAR]. Guia dice: general information only, not professional advice.
- SLSA v1.2 aprobada, Build L0-L3, Source L1-L4.
- Build L1 provenance existe, L2 hosted firma provenance, L3 endurecido, secretos fuera de pasos usuario.
- Source L1 versionado, L2 historia y provenance, L3 controles continuos, L4 revision dos personas.
- Provenance: predicate in-toto, tipo exacto https://slsa.dev/provenance/v1, envelope DSSE.
- Keyless Sigstore: Fulcio certificado 10 min, Rekor ledger append-only, pinnear identidad, no solo issuer.
- GitHub: actions/attest, permisos id-token: write, contents: read, attestations: write.
- Verificacion: comparar builder, repo, buildType, externalParameters, fallar en desconocidos, desplegar por digest, no tag.
- Integracion ARKHE-ZERO [PROPUESTA]: Orquestador genera SHA256 + reporte, 【entity-GitHub¦canonical_name=GitHub】 genera provenance SLSA con actions/attest-build-provenance, reusable workflow para L3, verificar con gh attestation verify con signer-workflow y certificate-identity pinneados. SLSA prueba donde y como se construyo, no si codigo es seguro. Combinar: SLSA para build, OTS para indicio, NOM-151 PSC para constancia legal. Ninguno sustituye a otro.
