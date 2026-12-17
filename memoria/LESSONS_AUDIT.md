# ARKHE-AUTH - Reglas de audit verificadas en Termux

- Python llama a Python, shell solo llama a python3
- Ed25519, no RSA
- verify_artifact con payload b"test_data" bytes, no con hash
- signer = ARKHE-AUTH, no test_signer
- signature_hash = sha256(signature_bytes), no sha256(texto hex)
- merkle_root = hash(json.dumps(leaves, sort_keys=True)), leaves sin timestamp
- leaves = artifact_hash + signer + signature_hash + metadata
- Prueba real: real == json True con c4df4145..., claude concat == json False con 7514d810...
- Si no sabes di limon
