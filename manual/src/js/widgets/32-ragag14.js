
    (function () {
      var root = document.getElementById("ragag14");
      if (!root) return;

      var SCENARIOS = {
        easy: {
          question: "¿Cuál es la política de retención de logs en el data lake de producción?",
          linear: {
            query: "\"política de retención de logs data lake producción\"",
            context: "[Doc: Gobernanza_Datos_v4.md] Los logs de ingestión del data lake de producción se retienen 90 días en almacenamiento caliente y 1 año en archivo frío.",
            result: "✓ Correcto (×1): «Los logs de producción se retienen 90 días en caliente y 1 año en frío.» Al ser una búsqueda directa de un solo salto, el RAG lineal acierta sin coste adicional.",
            verdictClass: "rag-verdict-ok"
          },
          buildSteps: function () {
            return [
              {
                node: 1,
                edge: null,
                status: "active",
                iter: 0,
                calls: 0,
                cost: "×0",
                decision: "Recepción de la consulta del usuario.",
                query: "—",
                context: "Aún no se ha ejecutado ninguna búsqueda.",
                verdict: "Pendiente de planificación.",
                verdictClass: ""
              },
              {
                node: 2,
                edge: "e-1-2",
                status: "active",
                iter: 0,
                calls: 1,
                cost: "×0.3",
                decision: "Pregunta factual interna. Se requiere recuperación en la fuente «Manuales de Gobernanza».",
                query: "Fuente seleccionada: Índice Gobernanza_Datos",
                context: "Sin fragmentos recuperados todavía.",
                verdict: "Plan: 1 búsqueda directa.",
                verdictClass: ""
              },
              {
                node: 3,
                edge: "e-2-3",
                status: "active",
                iter: 1,
                calls: 1,
                cost: "×0.5",
                decision: "Ejecución de recuperación híbrida (léxica + semántica).",
                query: "\"política retención logs data lake producción\"",
                context: "[Gobernanza_Datos_v4.md] «Los logs de ingestión del data lake de producción se retienen 90 días en almacenamiento caliente y 1 año en archivo frío.»",
                verdict: "1 fragmento relevante recuperado.",
                verdictClass: ""
              },
              {
                node: 4,
                edge: "e-3-4",
                status: "ok",
                iter: 1,
                calls: 2,
                cost: "×0.7",
                decision: "El evaluador comprueba si el fragmento responde a toda la pregunta.",
                query: "Evaluación sobre fragmento [Gobernanza_Datos_v4.md]",
                context: "Cubre entorno (producción), objeto (logs) y plazos (90 días / 1 año).",
                verdict: "✓ Suficiente: el contexto basta para responder. No hace falta bucle.",
                verdictClass: "rag-verdict-ok"
              },
              {
                node: 6,
                edge: "e-4-6",
                status: "active",
                iter: 1,
                calls: 3,
                cost: "×1.1",
                decision: "Redacción de respuesta ceñida estrictamente al fragmento recuperado.",
                query: "Generación condicionada al contexto aprobado",
                context: "Borrador: «En el data lake de producción, los logs se conservan 90 días en caliente y 1 año en frío.»",
                verdict: "Borrador listo para verificar.",
                verdictClass: ""
              },
              {
                node: 7,
                edge: "e-6-7",
                status: "ok",
                iter: 1,
                calls: 4,
                cost: "×1.4",
                decision: "Comprobación de fundamentación (groundedness): cada cifra coincide con la fuente.",
                query: "Verificación cita ↔ afirmación",
                context: "90 días = respaldado | 1 año = respaldado.",
                verdict: "✓ Fundamentada: sin afirmaciones externas al contexto.",
                verdictClass: "rag-verdict-ok"
              },
              {
                node: 8,
                edge: "e-7-8",
                status: "ok",
                iter: 1,
                calls: 4,
                cost: "×1.4",
                decision: "Condición de salida cumplida (contexto suficiente y verificado en 1 iteración).",
                query: "Salida entregada al usuario",
                context: "Respuesta final: «En el data lake de producción, los logs se conservan 90 días en almacenamiento caliente y 1 año en archivo frío.»",
                verdict: "✓ Completado en 1 iteración.",
                verdictClass: "rag-verdict-ok"
              }
            ];
          }
        },

        hard: {
          question: "¿Qué tablas del dominio Ventas incumplen hoy el SLA acordado con Finanzas tras el cambio de marzo?",
          linear: {
            query: "\"tablas dominio Ventas incumplen SLA Finanzas cambio marzo\"",
            context: "[Acta_Finanzas_Marzo.md] «A partir de marzo, el SLA de cierre diario para informes financieros exige disponibilidad antes de las 07:00 UTC.» (No menciona nombres de tablas ni estado actual).",
            result: "✗ Falla o alucina (×1): El documento recuperado define la hora del SLA (07:00 UTC), pero no qué tablas pertenecen a Ventas ni sus horas reales de carga. El modelo inventa nombres de tablas o da una respuesta incompleta.",
            verdictClass: "rag-verdict-bad"
          },
          buildSteps: function () {
            return [
              {
                node: 1,
                edge: null,
                status: "active",
                iter: 0,
                calls: 0,
                cost: "×0",
                decision: "Recepción de pregunta multi-salto (exige cruzar definición de SLA + catálogo + telemetría).",
                query: "—",
                context: "Aún no se ha ejecutado ninguna búsqueda.",
                verdict: "Pendiente de planificación.",
                verdictClass: ""
              },
              {
                node: 2,
                edge: "e-1-2",
                status: "active",
                iter: 0,
                calls: 1,
                cost: "×0.3",
                decision: "Descomposición: primero localizar el acuerdo de SLA de marzo en documentación de negocio.",
                query: "Fuente 1: Documentación_Negocio",
                context: "Sin fragmentos recuperados todavía.",
                verdict: "Plan inicial: buscar regla de SLA.",
                verdictClass: ""
              },
              {
                node: 3,
                edge: "e-2-3",
                status: "active",
                iter: 1,
                calls: 1,
                cost: "×0.6",
                decision: "Primera recuperación sobre acuerdos de servicio.",
                query: "\"SLA cierre diario Ventas Finanzas marzo\"",
                context: "[Acta_Finanzas_Marzo.md] «Desde marzo, las tablas críticas de Ventas para Finanzas deben estar cargadas antes de las 07:00 UTC.»",
                verdict: "1 fragmento recuperado.",
                verdictClass: ""
              },
              {
                node: 4,
                edge: "e-3-4",
                status: "loop",
                iter: 1,
                calls: 2,
                cost: "×0.9",
                decision: "Evaluación de suficiencia: conocemos el umbral (07:00 UTC), pero faltan los nombres de tablas y la hora de carga de hoy.",
                query: "Comprobación de cobertura de la pregunta",
                context: "Falta: listado de tablas críticas de Ventas y registro de ejecuciones de hoy.",
                verdict: "✗ Insuficiente: se activa el bucle para buscar inventario y ejecuciones.",
                verdictClass: "rag-verdict-warn"
              },
              {
                node: 5,
                edge: "e-4-5",
                status: "loop",
                iter: 1,
                calls: 3,
                cost: "×1.2",
                decision: "Reformulación de consulta y cambio de fuente hacia el Catálogo de Datos y Logs de Orquestación.",
                query: "Nueva consulta: \"tablas críticas Ventas Finanzas hora última carga hoy\" en Catálogo_ETL",
                context: "Preparando segunda iteración de búsqueda.",
                verdict: "↻ Vuelta al nodo 3 (Recuperar).",
                verdictClass: "rag-verdict-warn"
              },
              {
                node: 3,
                edge: "e-5-3",
                status: "active",
                iter: 2,
                calls: 3,
                cost: "×1.5",
                decision: "Segunda recuperación en Catálogo_ETL y telemetría diaria.",
                query: "\"tablas críticas Ventas Finanzas hora última carga hoy\"",
                context: "[Catalogo_Ventas.json] Críticas Finanzas: fct_pedidos, dim_clientes. [Logs_Orquestador_Hoy] fct_pedidos finalizó 06:42 UTC; dim_clientes finalizó 07:28 UTC.",
                verdict: "2 nuevos fragmentos recuperados.",
                verdictClass: ""
              },
              {
                node: 4,
                edge: "e-3-4",
                status: "ok",
                iter: 2,
                calls: 4,
                cost: "×1.8",
                decision: "Segunda evaluación: ahora se dispone de umbral (07:00 UTC), inventario y horas reales.",
                query: "Cruce: umbral 07:00 UTC vs. fct_pedidos (06:42) y dim_clientes (07:28)",
                context: "Toda la evidencia necesaria está presente en el contexto acumulado.",
                verdict: "✓ Suficiente: se sale del bucle hacia generación.",
                verdictClass: "rag-verdict-ok"
              },
              {
                node: 6,
                edge: "e-4-6",
                status: "active",
                iter: 2,
                calls: 5,
                cost: "×2.3",
                decision: "Generación sintetizando los tres fragmentos.",
                query: "Síntesis multi-fuente",
                context: "Borrador: «Según el SLA de marzo (07:00 UTC), hoy incumple dim_clientes (cargada a las 07:28 UTC). fct_pedidos cumplió (06:42 UTC).»",
                verdict: "Borrador generado.",
                verdictClass: ""
              },
              {
                node: 7,
                edge: "e-6-7",
                status: "ok",
                iter: 2,
                calls: 6,
                cost: "×2.6",
                decision: "Verificación de fundamentación contra las tres fuentes.",
                query: "Auditoría de citas y horas",
                context: "07:00 UTC (Acta) · dim_clientes 07:28 UTC (Logs) · fct_pedidos 06:42 UTC (Logs).",
                verdict: "✓ Fundamentada: 100% respaldada por las fuentes.",
                verdictClass: "rag-verdict-ok"
              },
              {
                node: 8,
                edge: "e-7-8",
                status: "ok",
                iter: 2,
                calls: 6,
                cost: "×2.6",
                decision: "Salida final tras 2 iteraciones.",
                query: "Respuesta entregada al usuario",
                context: "Respuesta final: «Hoy incumple dim_clientes (finalizó a las 07:28 UTC frente al límite de las 07:00 UTC fijado en marzo). fct_pedidos cumplió el SLA (06:42 UTC).»",
                verdict: "✓ Completado en 2 iteraciones.",
                verdictClass: "rag-verdict-ok"
              }
            ];
          }
        },

        unanswerable: {
          question: "¿Cuál fue el presupuesto aprobado para migrar el clúster antiguo a la nueva región cloud en Q4?",
          linear: {
            query: "\"presupuesto aprobado migrar clúster nueva región cloud Q4\"",
            context: "[Propuesta_Arquitectura_Q3.md] «Se estima un esfuerzo de 4 meses para evaluar la migración de región cloud, pendiente de aprobación presupuestaria.»",
            result: "✗ Riesgo alto de alucinación (×1): No existe cifra aprobada en los documentos, pero el RAG lineal fuerza una generación y puede inventar un importe o confundir plazos con presupuesto.",
            verdictClass: "rag-verdict-bad"
          },
          buildSteps: function (maxIter) {
            var steps = [
              {
                node: 1,
                edge: null,
                status: "active",
                iter: 0,
                calls: 0,
                cost: "×0",
                decision: "Recepción de pregunta sobre un dato financiero específico (presupuesto aprobado).",
                query: "—",
                context: "Aún no se ha ejecutado ninguna búsqueda.",
                verdict: "Pendiente de planificación.",
                verdictClass: ""
              },
              {
                node: 2,
                edge: "e-1-2",
                status: "active",
                iter: 0,
                calls: 1,
                cost: "×0.3",
                decision: "Enrutado hacia documentación de arquitectura y actas de comité.",
                query: "Fuente: Índice Proyectos_Cloud",
                context: "Sin fragmentos recuperados todavía.",
                verdict: "Plan: buscar partida presupuestaria Q4.",
                verdictClass: ""
              }
            ];

            var variants = [
              {
                q: "\"presupuesto aprobado migrar clúster región cloud Q4\"",
                ctx: "[Propuesta_Arquitectura_Q3.md] «Se estima un esfuerzo de 4 meses para evaluar la migración, pendiente de aprobación presupuestaria.»",
                reform: "\"acta comité inversiones Q4 partida migración nube\""
              },
              {
                q: "\"acta comité inversiones Q4 partida migración nube\"",
                ctx: "[Actas_Comite_Octubre.md] «Se revisaron proyectos de seguridad y gobernanza. El punto de migración cloud se pospone sin dotación.»",
                reform: "\"anexo financiero CAPEX cloud clúster región\""
              },
              {
                q: "\"anexo financiero CAPEX cloud clúster región\"",
                ctx: "[Resumen_CAPEX_Anual.xlsx] No figuran partidas asignadas a migración de región cloud.",
                reform: "\"solicitud compra infraestructura región alternativa\""
              },
              {
                q: "\"solicitud compra infraestructura región alternativa\"",
                ctx: "[Portal_Compras] 0 resultados coinciden con la consulta.",
                reform: "\"presupuesto TI Q4 clúster\" (búsqueda amplia)"
              },
              {
                q: "\"presupuesto TI Q4 clúster\" (búsqueda amplia)",
                ctx: "[Presupuesto_TI_General.md] Solo contiene licencias recurrentes; sin mención a migración.",
                reform: "—"
              }
            ];

            var calls = 1;
            var costNum = 0.3;

            for (var i = 1; i <= maxIter; i++) {
              var v = variants[Math.min(i - 1, variants.length - 1)];
              calls += 1;
              costNum += 0.4;
              steps.push({
                node: 3,
                edge: i === 1 ? "e-2-3" : "e-5-3",
                status: "active",
                iter: i,
                calls: calls,
                cost: "×" + costNum.toFixed(1),
                decision: "Iteración " + i + " de " + maxIter + ": recuperación de documentos.",
                query: v.q,
                context: v.ctx,
                verdict: "Fragmento recuperado; pendiente de evaluar.",
                verdictClass: ""
              });

              calls += 1;
              costNum += 0.3;
              var isLast = (i === maxIter);

              if (!isLast) {
                steps.push({
                  node: 4,
                  edge: "e-3-4",
                  status: "loop",
                  iter: i,
                  calls: calls,
                  cost: "×" + costNum.toFixed(1),
                  decision: "Evaluación: no hay cifra de presupuesto aprobado. Aún quedan iteraciones (" + i + "/" + maxIter + ").",
                  query: "Comprobación de evidencia de importe aprobado",
                  context: "Evidencia ausente en los fragmentos actuales.",
                  verdict: "✗ Insuficiente: reformular consulta y reintentar.",
                  verdictClass: "rag-verdict-warn"
                });

                calls += 1;
                costNum += 0.3;
                steps.push({
                  node: 5,
                  edge: "e-4-5",
                  status: "loop",
                  iter: i,
                  calls: calls,
                  cost: "×" + costNum.toFixed(1),
                  decision: "Reformulación de búsqueda para explorar sinónimos o actas contables.",
                  query: "Siguiente consulta: " + v.reform,
                  context: "Preparando iteración " + (i + 1) + " de " + maxIter + ".",
                  verdict: "↻ Vuelta al nodo 3 (Recuperar).",
                  verdictClass: "rag-verdict-warn"
                });
              } else {
                steps.push({
                  node: 4,
                  edge: "e-3-4",
                  status: "bad",
                  iter: i,
                  calls: calls,
                  cost: "×" + costNum.toFixed(1),
                  decision: "Evaluación: sigue sin existir presupuesto aprobado y se alcanzó el límite máximo (" + maxIter + "/" + maxIter + ").",
                  query: "Comprobación de condición de parada",
                  context: "Se activa la parada por límite máximo de iteraciones sin contexto suficiente.",
                  verdict: "✗ Insuficiente + Límite alcanzado (" + maxIter + "/" + maxIter + "): activar abstención.",
                  verdictClass: "rag-verdict-bad"
                });

                steps.push({
                  node: 8,
                  edge: "e-4-8",
                  status: "bad",
                  iter: i,
                  calls: calls,
                  cost: "×" + costNum.toFixed(1),
                  decision: "Abstención controlada: se evita generar sin respaldo documental.",
                  query: "Salida de abstención entregada al usuario",
                  context: "Respuesta final: «No dispongo de información suficiente en las fuentes consultadas para indicar un presupuesto aprobado de migración en Q4 (consta como pendiente o pospuesto).»",
                  verdict: "✗ Abstención ejecutada (sin alucinación).",
                  verdictClass: "rag-verdict-bad"
                });
              }
            }

            return steps;
          }
        }
      };

      var currentScen = "easy";
      var maxIter = 3;
      var steps = [];
      var stepIdx = 0;
      var timer = null;

      var scenBtns = root.querySelectorAll(".rag-scen-btn");
      var maxIterSelect = root.querySelector("#ragag14-maxiter");
      var btnStep = root.querySelector("#ragag14-step");
      var btnPlay = root.querySelector("#ragag14-play");
      var btnReset = root.querySelector("#ragag14-reset");
      var btnLinear = root.querySelector("#ragag14-linear-toggle");
      var panelsWrap = root.querySelector("#ragag14-panels-wrap");
      var linearPanel = root.querySelector("#ragag14-linear-panel");

      var elMIter = root.querySelector("#ragag14-m-iter");
      var elMCalls = root.querySelector("#ragag14-m-calls");
      var elMCost = root.querySelector("#ragag14-m-cost");

      var elStepTag = root.querySelector("#ragag14-step-tag");
      var elPQuestion = root.querySelector("#ragag14-p-question");
      var elPDecision = root.querySelector("#ragag14-p-decision");
      var elPQuery = root.querySelector("#ragag14-p-query");
      var elPContext = root.querySelector("#ragag14-p-context");
      var elPVerdict = root.querySelector("#ragag14-p-verdict");

      var elLinQuery = root.querySelector("#ragag14-lin-query");
      var elLinContext = root.querySelector("#ragag14-lin-context");
      var elLinResult = root.querySelector("#ragag14-lin-result");

      function stopAutoplay() {
        if (timer) {
          clearInterval(timer);
          timer = null;
        }
        btnPlay.textContent = "⏵ Reproducir";
      }

      function clearDiagramHighlights() {
        for (var n = 1; n <= 8; n++) {
          var g = root.querySelector("#ragag14-n-" + n);
          if (g) {
            g.classList.remove("node-active", "node-loop", "node-ok", "node-bad");
          }
        }
        var edges = root.querySelectorAll(".edge-path, .edge-loop");
        for (var i = 0; i < edges.length; i++) {
          edges[i].classList.remove("edge-active", "edge-loop-active");
          if (edges[i].classList.contains("edge-loop")) {
            edges[i].setAttribute("marker-end", "url(#ragag14-arr-warn)");
          } else {
            edges[i].setAttribute("marker-end", "url(#ragag14-arr-muted)");
          }
        }
      }

      function render() {
        var scenObj = SCENARIOS[currentScen];
        var st = steps[stepIdx];

        elPQuestion.textContent = scenObj.question;
        elLinQuery.textContent = scenObj.linear.query;
        elLinContext.textContent = scenObj.linear.context;
        elLinResult.textContent = scenObj.linear.result;
        elLinResult.className = "rag-field-val " + scenObj.linear.verdictClass;

        elMIter.textContent = st.iter + " / " + maxIter;
        elMCalls.textContent = String(st.calls);
        elMCost.textContent = st.cost;

        elStepTag.textContent = "Paso " + (stepIdx + 1) + " de " + steps.length;
        elPDecision.textContent = st.decision;
        elPQuery.textContent = st.query;
        elPContext.textContent = st.context;
        elPVerdict.textContent = st.verdict;
        elPVerdict.className = "rag-field-val " + (st.verdictClass || "");

        clearDiagramHighlights();
        var activeNode = root.querySelector("#ragag14-n-" + st.node);
        if (activeNode) {
          activeNode.classList.add("node-" + st.status);
        }
        if (st.edge) {
          var activeEdge = root.querySelector("#ragag14-" + st.edge);
          if (activeEdge) {
            if (activeEdge.classList.contains("edge-loop")) {
              activeEdge.classList.add("edge-loop-active");
              activeEdge.setAttribute("marker-end", "url(#ragag14-arr-warn)");
            } else {
              activeEdge.classList.add("edge-active");
              activeEdge.setAttribute("marker-end", "url(#ragag14-arr)");
            }
          }
        }

        var atEnd = stepIdx >= steps.length - 1;
        btnStep.disabled = atEnd;
        if (atEnd) {
          stopAutoplay();
        }
      }

      function rebuildSimulation(resetToStart) {
        stopAutoplay();
        var scenObj = SCENARIOS[currentScen];
        steps = scenObj.buildSteps(maxIter);
        if (resetToStart || stepIdx >= steps.length) {
          stepIdx = 0;
        }
        render();
      }

      for (var i = 0; i < scenBtns.length; i++) {
        scenBtns[i].addEventListener("click", function () {
          currentScen = this.getAttribute("data-scen");
          for (var j = 0; j < scenBtns.length; j++) {
            scenBtns[j].setAttribute("aria-pressed", scenBtns[j] === this ? "true" : "false");
          }
          rebuildSimulation(true);
        });
      }

      maxIterSelect.addEventListener("change", function () {
        maxIter = parseInt(this.value, 10) || 3;
        rebuildSimulation(true);
      });

      btnStep.addEventListener("click", function () {
        if (stepIdx < steps.length - 1) {
          stepIdx++;
          render();
        }
      });

      btnPlay.addEventListener("click", function () {
        if (timer) {
          stopAutoplay();
          return;
        }
        if (stepIdx >= steps.length - 1) {
          stepIdx = 0;
          render();
        }
        btnPlay.textContent = "⏸ Pausar";
        timer = setInterval(function () {
          if (stepIdx < steps.length - 1) {
            stepIdx++;
            render();
          } else {
            stopAutoplay();
          }
        }, 1600);
      });

      btnReset.addEventListener("click", function () {
        stopAutoplay();
        stepIdx = 0;
        render();
      });

      btnLinear.addEventListener("click", function () {
        var isShown = btnLinear.getAttribute("aria-pressed") === "true";
        var nextState = !isShown;
        btnLinear.setAttribute("aria-pressed", nextState ? "true" : "false");
        if (nextState) {
          linearPanel.classList.remove("rag-hidden");
          panelsWrap.classList.add("two-cols");
        } else {
          linearPanel.classList.add("rag-hidden");
          panelsWrap.classList.remove("two-cols");
        }
      });

      rebuildSimulation(true);
    })();
  