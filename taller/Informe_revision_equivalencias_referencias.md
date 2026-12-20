# Informe de revisión — Tabla de equivalencias (0432) y Apéndice R, referencias rápidas (0433–0439)
Fecha: 20/12/2026. Solo lectura; ningún texto modificado. Propuestas P1–P6 a la espera de aprobación.

## Hallazgos
- P1 (0432, remisiones erróneas; comprobadas contra los ids del cuerpo): «Patrón sándwich → Cap. 9.10.3» apunta a la neurosimbólica implícita (§9.10.3, solo lo menciona); el concepto se define en §10.5 (id s105) y se implementa en §12.3. «Deriva de identidad → Cap. 4.3» apunta a «El problema de la reproducibilidad»; el concepto está en §0.4.3 (id s043, «Marco propio de este manual»). «Doble vía de promoción → Cap. 4.6» no existe en ese lugar; el nombre aparece en §6.13 (cierre y §6.13.6), junto a la puerta de promoción (§6.13.4). Sin comprobar que 6.13.4 formule las dos vías con ese nombre.
- P2 (0432): la tabla recoge 9 de los 43 conceptos del índice; el subtítulo no lo dice.
- P3 (0435, R.2): «LLM frontera (GPT-4o, Claude)» y «Modelos de razonamiento (o3, R1)» son ejemplos obsoletos a 20/12/2026; los multiplicadores de coste (×5–20 … ×2000–10000) no tienen fuente. Contraste: en A.2 la distancia entre el modelo más barato (Haiku 5.5, 0,10 $/M entrada) y el de frontera (Fable 5.2, 8 $/M) es ≈80× en precio de lista, lejos de ×500–2000 (los modelos de razonamiento añaden tokens de razonamiento, que explicarían parte).
- P4 (0434, R.1): «Mínimo 10k pares QA» (RAFT) y «≥30% de preguntas multi-documento o multi-hop» sin respaldo en el cuerpo (grep en frag/volatil: solo aparece 10.000 ejemplos como ejemplo de coste de fine-tuning, §1.8-adyacente).
- P5 (0436, R.3): umbrales de supervisión (≥5%), rollback (<1h, <5min), «<2% con error >5%», «divergen >20%» sin fuente; la tabla de métricas ya dice «orientativo (ajustar por dominio)», pero la de criticidad y la de anti-patrones no.
- P6 (0438, R.5): «3-10× más tokens y coste (Anthropic, sus pruebas)» coincide con §10.2 (que añade «sin metodología»); correcto. Sin hallazgos. 0433, 0437 y 0439 sin hallazgos (0437 remite a §16.1; contenido normativo con aviso de vigencia).

## Aplicado P1–P5 (20/12/2026, tras «si»)
- 0432: sándwich → §10.5 (impl. §12.3, enlace #s105/#s123); doble vía → §6.13.4 y 6.13.6 (enlace a la puerta de promoción); deriva de identidad → §0.4.3 (enlace al recuadro #ca-deriva-identidad); subtítulo aclara que es una selección.
- 0434: «orientativo, criterio del autor» en ≥30 % multi-hop y 10k pares QA.
- 0435: cabecera «Coste relativo» marcada como orden de magnitud sin fuente con remisión a A.2; ejemplos de modelos (GPT-4o, o3, R1) sustituidos por categorías.
- 0436: títulos de las tablas de criticidad y anti-patrones marcados «orientativos, criterio del autor».
- Pruebas locales: fragmentos 0 problemas; remisiones 33/0; cifras y accesibilidad OK. Entra en v251.
