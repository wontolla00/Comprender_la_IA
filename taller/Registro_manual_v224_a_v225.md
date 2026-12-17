# Registro v224 → v225 (17/12/2026)

Hallazgos B7–B17 del informe del Cap. 6 (`Informe_revision_cap6.md`), aplicados tras leer los PDF aportados por el autor.

## Contraste con las fuentes
- Wrenn et al. 2010 (JAMIA 17:49-53): redundancia media 78 % (relevos) y 54 % (notas de evolución), 100 ingresos de Columbia; algoritmo de distancia de edición. «Pueden promover» la duplicación: las normas de facturación; no se demuestra causa.
- Steinkamp et al. 2022 (JAMA Netw Open 5(9):e2233348, PMID 36156143): 104.456.653 notas, 1.960.689 pacientes, 50,1 % del texto duplicado; 33,0 % en 2015 → 54,2 % en 2020; solo duplicación literal (ventanas de 10 palabras), un único centro. Atribuyen la duplicación al paradigma de la nota, no a la facturación.
- Cormack et al. 2009: k=60 fijado en estudio piloto; compara con Condorcet y métodos de aprendizaje de ranking, no con la combinación lineal.
- Carbonell y Goldstein 1998: λ=1 relevancia pura; λ≈0,3 explorar, ≈0,7 centrarse.
- Jina Reranker v3 (arXiv 2509.25085): BEIR 61,85; MIRACL 66,83 (18 idiomas) frente a 69,32 de bge-reranker-v2-m3; MKQA 26 idiomas; sin latencias. La ficha de HF da 61,94 (dos cifras para BEIR).
- Calderon et al. (arXiv 2602.14080): el ejemplo Oasis/Boardwalk de la maldición de la inversión sí está; 4 M de respuestas, 13 modelos, 95–98 %.
- RAPTOR (arXiv 2401.18059): +20 puntos absolutos en QuALITY con GPT-4; 82,6 %.
- Reglamento (UE) 2024/1689: art. 6(3)(b) correcto; arts. 19 (proveedores) y 26(6) (responsables del despliegue), ambos mínimo seis meses de conservación de registros → para el Cap. 16.
- Van Stijn, Wensley y Wijnhoven (manuscrito, bibliografía hasta 2000): sin año; la frase del manual sobre rutinas ilegibles y «capacidad de negociarlo» no aparece (búsqueda por palabras clave, no lectura completa).
- Daly (4/06/2026, Oracle Developers Blog): cinco tipos de memoria, puerta de promoción, `provisional` transitorio (hechos y políticas con ámbito de tenant), fusión 0,6/0,4, umbral 0,4, niveles 0,7/0,5.

## No verificado
- LlamaIndex: API de MMR (no se pudo abrir la documentación).
- MCAS 0,6°→2,5°: solo prensa (KNKT, Seattle Times); sin informe primario leído.
- «Van Stijn y Wensley, 2005».
- Costes y latencias de GraphRAG (0,8–5 USD/1.000 págs.; +150–400 ms): orientativos, sin fuente.
- Ejercicio de 6.x: etiquetas BM25/embedding no ejecutadas.

## Decisiones del autor aplicadas
- Reescritura de la frase de duplicación en 6.13.6 (Penn + Wrenn, sin la causa de facturación).
- Referencia a Daly añadida en 6.13.2.

## Pendiente
B6 (cerrado con esta referencia de Daly), C18–C21, contraste de 6.13 con el artículo de Daly, MCAS.
