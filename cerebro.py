import os, sys, glob, re, json, requests
from collections import Counter
BASE = os.path.expanduser("~/cerebro-digital/memoria")
def cargar_memoria():
    chunks = []
    files = glob.glob(os.path.join(BASE, "**/*.md"), recursive=True) + glob.glob(os.path.join(BASE, "**/*.txt"), recursive=True)
    for path in files:
        try:
            texto = open(path, encoding="utf-8", errors="ignore").read()
        except:
            continue
        for i, parte in enumerate([p.strip() for p in texto.split("\n\n") if len(p.strip()) > 40]):
            chunks.append({"file": os.path.basename(path), "id": i, "text": parte})
    return chunks
def tokenizar(t):
    t = t.lower()
    t = re.sub(r'[^a-z0-9áéíóúñü ]', ' ', t)
    return [w for w in t.split() if len(w) > 2]
def recuperar(pregunta, chunks, k=3):
    q = Counter(tokenizar(pregunta))
    scored = []
    for c in chunks:
        tokens = Counter(tokenizar(c["text"]))
        score = sum(q[w] * tokens[w] for w in q)
        if score > 0:
            scored.append((score, c))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [c for _, c in scored[:k]]
def llamar_llm(prompt):
    try:
        r = requests.post("http://localhost:11434/api/generate", json={"model": "llama3.2", "prompt": prompt, "stream": False}, timeout=5)
        if r.status_code == 200:
            return r.json().get("response", "")
    except:
        pass
    key = os.environ.get("OPENROUTER_API_KEY", "")
    if not key:
        return "LIMON: no hay LLM. Levanta Ollama o exporta OPENROUTER_API_KEY."
    r = requests.post("https://openrouter.ai/api/v1/chat/completions", headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"}, json={"model": "meta-llama/llama-3.2-3b-instruct", "messages": [{"role": "user", "content": prompt}]}, timeout=60)
    return r.json()["choices"][0]["message"]["content"]
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python cerebro.py 'tu pregunta'")
        sys.exit(0)
    pregunta = " ".join(sys.argv[1:])
    chunks = cargar_memoria()
    if not chunks:
        print("LIMON: memoria vacia. Siembra archivos en ~/cerebro-digital/memoria/")
        sys.exit(0)
    contexto = recuperar(pregunta, chunks)
    ctx_txt = "\n\n".join([f"[{c['file']}] {c['text']}" for c in contexto])
    prompt = f"Eres gemelo digital construido solo con textos de abajo.\nReglas: 51% humano decide, 49% IA propone. Propones, no decides.\nNo inventes. Si no esta en contexto, di LIMON y di que falta.\n\nCONTEXTO:\n{ctx_txt}\n\nPREGUNTA:\n{pregunta}\n"
    print(llamar_llm(prompt))
