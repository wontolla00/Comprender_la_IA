
    let currentMode = 'byte';

    const pipelineData = {
        raw: "<strong>Raw Text:</strong> El punto de entrada original proporcionado por el usuario en lenguaje humano plano (string). Sin estructura vectorial ni mapeo numérico inteligible para las matrices de pesos.",
        tok: "<strong>Tokenization:</strong> El procesador divide la cadena en fragmentos óptimos. Si es un tokenizador moderno de nivel de byte, descompone los caracteres Unicode especiales en sus respectivos componentes binarios independientes.",
        ids: "<strong>Token IDs:</strong> Cada fragmento obtenido se empareja unívocamente con un índice numérico entero dentro del vocabulario estático del modelo (ej. tiktoken mapea miles de combinaciones estables).",
        emb: "<strong>Embeddings:</strong> Los Token IDs pasan por una capa de lookup que los transforma en vectores continuos de alta dimensión dense (ej: 4096 dimensiones en Llama 3), capturando la semántica inicial latente.",
        pos: "<strong>Positional Encoding:</strong> Se inyecta información matemática posicional sobre los vectores de embedding para asegurar que el mecanismo de atención conozca el orden exacto de aparición de cada token.",
        trans: "<strong>Transformer Layers:</strong> Los vectores enriquecidos cruzan múltiples capas de Self-Attention de múltiples cabezas y capas Feed-Forward, calculando dinámicamente el peso contextual de cada elemento con el resto.",
        pred: "<strong>Next Token Prediction:</strong> Tras el procesamiento matricial final, la capa lineal mapea los pesos latentes de vuelta al tamaño del vocabulario pasándolos por una función Softmax para predecir la probabilidad matemática exacta del siguiente token de salida."
    };

    // Simulated lookup tables for clean visual demos
    const bpeMocks = {
        "unbelievable": ["un", "believ", "able"],
        "hola": ["h", "ola"],
        "mundo": ["mun", "do"],
        "coste": ["cos", "te"],
        "español": ["espa", "ñol"],
        "token": ["tok", "en"]
    };

    function setMode(mode) {
        currentMode = mode;
        document.querySelectorAll('.token-btn').forEach(b => b.classList.remove('active'));
        document.getElementById(`btn-${mode}`).classList.add('active');
        document.getElementById('subword-disclaimer').style.display = (mode === 'subword') ? 'block' : 'none';
        processTokenization();
    }

    function showPipelineDesc(stepNum, key) {
        document.querySelectorAll('.pipeline-step').forEach((s, idx) => {
            if(idx === (stepNum - 1)) s.classList.add('active');
            else s.classList.remove('active');
        });
        document.getElementById('pipeline-desc').innerHTML = pipelineData[key];
    }

    function stringToUtf8Bytes(str) {
        const encoder = new TextEncoder();
        return Array.from(encoder.encode(str));
    }

    function processTokenization() {
        const text = document.getElementById('input-text').value;
        const outputContainer = document.getElementById('tokens-output');
        outputContainer.innerHTML = '';
        
        let tokens = [];
        let totalCount = 0;
        let impactText = "Eficiencia Óptima";

        if (!text) {
            document.getElementById('stat-count').innerText = `Total Tokens / Bytes: 0`;
            document.getElementById('stat-impact').innerText = `Impacto: N/A`;
            return;
        }

        if (currentMode === 'char') {
            tokens = Array.from(text).map((char, index) => ({
                display: char === " " ? "␣" : char,
                id: char.charCodeAt(0)
            }));
            totalCount = tokens.length;
            impactText = "⚠️ Secuencia Larga (Costoso)";
            
            tokens.forEach((t, i) => {
                const badge = document.createElement('span');
                badge.className = `token-badge c-${i % 9}`;
                badge.innerHTML = `${t.display}<span class="sub-id">#${t.id}</span>`;
                outputContainer.appendChild(badge);
            });

        } else if (currentMode === 'word') {
            const wordArr = text.match(/\b\w+\b|[^\w\s]|\s+/g) || [];
            tokens = wordArr.map((word, index) => ({
                display: word.trim() === "" ? "␣" : word,
                id: 1000 + index
            }));
            totalCount = tokens.length;
            impactText = "❌ Riesgo Crítico de &lt;unk&gt;";

            tokens.forEach((t, i) => {
                const badge = document.createElement('span');
                badge.className = `token-badge c-${i % 9}`;
                badge.innerHTML = `${t.display}<span class="sub-id">id:${t.id}</span>`;
                outputContainer.appendChild(badge);
            });

        } else if (currentMode === 'subword') {
            // Smart layout fallback simulation for BPE
            const cleanWords = text.toLowerCase().split(/([^a-zA-ZáéíóúñÁÉÍÓÚÑ])+/);
            let colorIdx = 0;
            
            cleanWords.forEach(word => {
                if(!word) return;
                if(bpeMocks[word]) {
                    bpeMocks[word].forEach(sub => {
                        tokens.push({ display: sub, id: Math.floor(Math.random() * 50000) });
                    });
                } else if(word.trim() === "") {
                    tokens.push({ display: "␣", id: 220 });
                } else {
                    // split arbitrary strings roughly
                    let index = 0;
                    while (index < word.length) {
                        let chunk = word.substr(index, Math.min(3, word.length - index));
                        tokens.push({ display: chunk, id: Math.floor(Math.random() * 50000) });
                        index += 3;
                    }
                }
            });
            
            totalCount = tokens.length;
            impactText = "✓ Estándar Equilibrado";

            tokens.forEach((t, i) => {
                const badge = document.createElement('span');
                badge.className = `token-badge c-${i % 9}`;
                badge.innerHTML = `${t.display}<span class="sub-id">${t.id}</span>`;
                outputContainer.appendChild(badge);
            });

        } else if (currentMode === 'byte') {
            // Real physical dynamic mapping of characters to UTF-8 raw bytes
            let colorIdx = 0;
            let byteCount = 0;
            let hasMultiByte = false;

            for (let i = 0; i < text.length; i++) {
                const char = text[i];
                const bytes = stringToUtf8Bytes(char);
                byteCount += bytes.length;
                
                if(bytes.length > 1) hasMultiByte = true;

                bytes.forEach((b) => {
                    const badge = document.createElement('span');
                    badge.className = `token-badge c-${colorIdx % 9}`;
                    let visualRep = char;
                    if(char === " ") visualRep = "␣";
                    if(bytes.length > 1) visualRep = `${char} (b)`;
                    
                    badge.innerHTML = `${b}<span class="sub-id">${visualRep}</span>`;
                    outputContainer.appendChild(badge);
                });
                colorIdx++;
            }
            totalCount = byteCount;
            impactText = hasMultiByte ? "💥 Coste Multilingüe Activado (Bytes &gt; Chars)" : "Cero Ineficiencia Idiomática";
        }

        document.getElementById('stat-count').innerText = `Total Elementos / Bytes: ${totalCount}`;
        document.getElementById('stat-impact').innerHTML = `Efecto de Red: ${impactText}`;
    }

    // Initialize layout execution
    window.onload = function() {
        processTokenization();
    };
