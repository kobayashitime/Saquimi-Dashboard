import re
import os

os.chdir("c:/Users/Equipo/OneDrive/Documentos/PROYECTOS/STRATA/Antigravity/02. Saquimi/Reels/2026/02. Febrero/version 2")

with open('index.html', 'r', encoding='utf-8') as f:
    v2 = f.read()

# 1. Fix branding paths
v2 = v2.replace('../../../../Landing Page/version 2/assets', './assets')

# 2. Delete backgrounds
v2 = re.sub(r'<div class="page-blobs">.*?</div>', '', v2, flags=re.DOTALL)
v2 = re.sub(r'<div class="page-grid"></div>', '', v2)
v2 = re.sub(r'\.page-blobs \{.*?\n  \}', '', v2, flags=re.DOTALL)
v2 = re.sub(r'\.blob \{.*?\}', '', v2, flags=re.DOTALL)
v2 = re.sub(r'\.blob-[123] \{.*?\}', '', v2, flags=re.DOTALL)
v2 = re.sub(r'@keyframes blobFloat \{.*?\}', '', v2, flags=re.DOTALL)
v2 = re.sub(r'\.page-grid \{.*?\}', '', v2, flags=re.DOTALL)

# 3. Insert 5 reels
with open('../index.html', 'r', encoding='utf-8') as f:
    orig = f.read()

# Extract Reel 1 to 5 from orig
match = re.search(r'(<!-- REEL 1 -->.*<!-- ══════════ REEL 5 ══════════ -->.*?</div>\n    </div>\n  </div>)', orig, re.DOTALL)
if match:
    reels_blocks = match.group(1)
    # Ensure correct inner HTML replaced
    v2 = re.sub(r'<!-- REEL 1 -->.*?(?=<!-- ==============================================)', reels_blocks + '\n\n</div>\n\n', v2, count=1, flags=re.DOTALL)

# 4. Replace WhatsApp and Mailing modules completely
new_whatsapp = """<!-- ==============================================
     MÓDULO 2: PROPUESTAS WHATSAPP
     ============================================== -->
<div id="module-whatsapp" class="module-panel">
  <div class="hero">
    <div class="hero-tag">Contacto directo</div>
    <h1>Propuestas de <span>WhatsApp</span></h1>
    <p>Secuencia de toques por WhatsApp estructurada para el seguimiento de solicitudes.</p>
  </div>
  
  <div class="container">
    <div style="display: flex; flex-direction: column; gap: 24px;">
      
      <div class="card-box">
        <div class="badge-sm badge-teal">TOQUE 1 — INMEDIATO</div>
        <div class="copy-text-area" id="wa-1">Hola {{Nombre}}, soy {{TuNombre}} de SAQUIMI. Gracias por tu solicitud. Para ubicar tu caso rápido: ¿el sistema que quieres revisar es chiller, torre, caldera o equipo periférico?
        
*Diseño sugerido: Título: 'Solicitud recibida', Bullets: 'Sistema • Síntoma • Urgencia', Visual: Ing. Luis + diagrama simple de circuito de agua.*</div>
        <button class="copy-btn" onclick="copyText('wa-1', this)"><span>⎘</span> Copiar mensaje</button>
      </div>

      <div class="card-box">
        <div class="badge-sm badge-teal">TOQUE 2 — +6 HORAS</div>
        <div class="copy-text-area" id="wa-2">Hola {{Nombre}}. Para avanzar: cuando el tratamiento químico del agua se desajusta, lo primero que se nota es más consumo o más variación de parámetros. ¿Qué estás viendo tú: consume más, tarda más, o se desestabiliza?</div>
        <button class="copy-btn" onclick="copyText('wa-2', this)"><span>⎘</span> Copiar mensaje</button>
      </div>

      <div class="card-box">
        <div class="badge-sm badge-teal">TOQUE 3 — +24 HORAS</div>
        <div class="copy-text-area" id="wa-3">Hola {{Nombre}}. Te comparto un dato rápido: un chiller con incrustaciones de apenas 1mm puede consumir hasta un 10% más de energía. ¿Te gustaría que revisemos si tus parámetros actuales están optimizados?</div>
        <button class="copy-btn" onclick="copyText('wa-3', this)"><span>⎘</span> Copiar mensaje</button>
      </div>

      <div class="card-box">
        <div class="badge-sm badge-teal">TOQUE 4 — +48 HORAS</div>
        <div class="copy-text-area" id="wa-4">Hola {{Nombre}}. Solo quería confirmar si lograste revisar la info que te envié ayer. Si tienes dudas con los alcances técnicos o el tiempo de entrega, avísame y lo resolvemos.</div>
        <button class="copy-btn" onclick="copyText('wa-4', this)"><span>⎘</span> Copiar mensaje</button>
      </div>

      <div class="card-box">
        <div class="badge-sm badge-teal">TOQUE 5 — +72 HORAS (CIERRE)</div>
        <div class="copy-text-area" id="wa-5">{{Nombre}}, entiendo que puedes estar ocupado. Voy a dejar tu solicitud en pausa por ahora para no saturar tu chat. Si decides retomar el diagnóstico de {{Sistema}}, aquí seguimos listos para apoyarte. ¡Saludos!</div>
        <button class="copy-btn" onclick="copyText('wa-5', this)"><span>⎘</span> Copiar mensaje</button>
      </div>

    </div>
  </div>
</div>
"""

new_mailing = """<!-- ==============================================
     MÓDULO 3: PROPUESTAS MAILING
     ============================================== -->
<div id="module-mailing" class="module-panel">
  <div class="hero">
    <div class="hero-tag">Email Marketing</div>
    <h1>Propuestas de <span>Mailing</span></h1>
    <p>Secuencia de correos para nutrición y seguimiento de leads (Workflow 72 hrs).</p>
  </div>

  <div class="container">
    <div style="display: flex; flex-direction: column; gap: 32px; max-width: 800px; margin: 0 auto;">
      
      <!-- MAIL 1 -->
      <div class="card-box">
        <div class="badge-sm">AL MOMENTO</div>
        <div class="section-label" style="margin-top:16px;">Asunto</div>
        <div class="copy-text-area" id="mail-sub-1" style="font-weight:600; font-size:18px; color: #fff; margin-bottom: 24px;">Recibimos tu solicitud — el siguiente paso es agendar una visita de diagnóstico</div>
        <div class="section-label">Cuerpo del correo</div>
        <div class="copy-text-area" id="mail-body-1">Hola {{Nombre}},

Gracias por completar el formulario con tu interés en [Servicio/Equipo].

Para avanzar rápido, el siguiente paso es una llamada de 15 minutos para entender la situación técnica de tu planta y coordinar la visita de uno de nuestros ingenieros.

¿Qué te parece [Mañana a las 10:00 AM] o [Pasado mañana a la misma hora]?

Saludos,
Ingeniero experto SAQUIMI</div>
        <button class="copy-btn" onclick="copyText('mail-body-1', this)"><span>⎘</span> Copiar cuerpo</button>
      </div>

      <!-- MAIL 2 -->
      <div class="card-box">
        <div class="badge-sm">6 HORAS DESPUÉS</div>
        <div class="section-label" style="margin-top:16px;">Asunto</div>
        <div class="copy-text-area" id="mail-sub-2" style="font-weight:600; font-size:18px; color: #fff; margin-bottom: 24px;">Seguimiento: Con tu confirmación avanzamos al diagnóstico de [Sistema]</div>
        <div class="section-label">Cuerpo del correo</div>
        <div class="copy-text-area" id="mail-body-2">Hola {{Nombre}},

Entiendo que el día a día en planta es pesado. Te escribo solo para asegurarme de que recibiste mi correo anterior.

Queremos evitar que [Problema típico: incrustación/corrosión] afecte la eficiencia de tu operación.

Quedo atento a tu respuesta para cerrar el horario de la llamada técnica.

Saludos,
Ingeniero experto SAQUIMI</div>
        <button class="copy-btn" onclick="copyText('mail-body-2', this)"><span>⎘</span> Copiar cuerpo</button>
      </div>

      <!-- MAIL 3 -->
      <div class="card-box">
        <div class="badge-sm">24 HORAS DESPUÉS</div>
        <div class="section-label" style="margin-top:16px;">Asunto</div>
        <div class="copy-text-area" id="mail-sub-3" style="font-weight:600; font-size:18px; color: #fff; margin-bottom: 24px;">¿Sigues con problemas en [Sistema]?</div>
        <div class="section-label">Cuerpo del correo</div>
        <div class="copy-text-area" id="mail-body-3">Hola {{Nombre}},

Normalmente cuando nos contactan es por una de estas tres razones:
1. El equipo está fallando y urge diagnóstico.
2. Los costos de energía por agua no tratada se dispararon.
3. Se requiere un reporte de cumplimiento ambiental o técnico.

¿Cuál es tu prioridad hoy? Responder a este correo nos ayuda a asignar al especialista correcto para tu llamada.

Saludos,
Ingeniero experto SAQUIMI</div>
        <button class="copy-btn" onclick="copyText('mail-body-3', this)"><span>⎘</span> Copiar cuerpo</button>
      </div>

      <!-- MAIL 4 -->
      <div class="card-box">
        <div class="badge-sm">48 HORAS DESPUÉS</div>
        <div class="section-label" style="margin-top:16px;">Asunto</div>
        <div class="copy-text-area" id="mail-sub-4" style="font-weight:600; font-size:18px; color: #fff; margin-bottom: 24px;">Info rápida: El costo oculto del agua no optimizada</div>
        <div class="section-label">Cuerpo del correo</div>
        <div class="copy-text-area" id="mail-body-4">Hola {{Nombre}},

Te comparto un dato crítico: una caldera o chiller sin el tratamiento químico adecuado puede perder hasta un 15% de vida útil cada año.

Queremos ayudarte a proteger esa inversión.

¿Podemos conversar 10 minutos mañana? Solo necesitamos saber:
1. ¿Tipo de equipo?
2. ¿Qué está pasando? (consumos altos / tarda en estabilizar / paros / parámetros fuera de rango)
3. ¿En qué ciudad o planta te encuentras?

Puedes enviarnos un mensaje rápido por WhatsApp para conversar brevemente:
👉 [Enlace a WhatsApp]

Saludos,
Ingeniero experto SAQUIMI</div>
        <button class="copy-btn" onclick="copyText('mail-body-4', this)"><span>⎘</span> Copiar cuerpo</button>
      </div>

      <!-- MAIL 5 -->
      <div class="card-box">
        <div class="badge-sm">72 HORAS DESPUÉS (CIERRE)</div>
        <div class="section-label" style="margin-top:16px;">Asunto</div>
        <div class="copy-text-area" id="mail-sub-5" style="font-weight:600; font-size:18px; color: #fff; margin-bottom: 24px;">Último seguimiento: ¿Avanzamos con el diagnóstico o cerramos tu solicitud?</div>
        <div class="section-label">Cuerpo del correo</div>
        <div class="copy-text-area" id="mail-body-5">Hola {{Nombre}},

Este es nuestro último intento de contacto por el momento; no queremos ser intrusivos ni saturar tu bandeja.

Si no tenemos respuesta tuya hoy, pausaremos el seguimiento de la solicitud. Pero antes de cerrarla, si aún tienes interés, por favor responde a este correo o escríbenos por WhatsApp con una de estas tres opciones:

A) Me interesa y quiero avanzar pronto -> te contactaremos de inmediato.
B) Me interesa, pero en [1-3 meses] -> dinos cuándo y te buscaremos en esa fecha exacta.
C) Por ahora no es prioridad -> sin problema, cerramos el seguimiento aquí.

Con una sola de estas opciones que nos indiques, tendremos tu respuesta y sabremos cómo proceder.

Quedamos atentos,
Ingeniero experto SAQUIMI</div>
        <button class="copy-btn" onclick="copyText('mail-body-5', this)"><span>⎘</span> Copiar cuerpo</button>
      </div>

    </div>
  </div>
</div>
"""

new_artes = """<!-- ==============================================
     MÓDULO 4: PROPUESTA DE ARTES Y COPYS
     ============================================== -->
<div id="module-artes" class="module-panel">
  <div class="hero">
    <div class="hero-tag">Social Media</div>
    <h1>Artes y <span>Copys</span></h1>
    <p>Visualiza el enfoque de diseño y copia los textos complementarios para las publicaciones (Ads y Orgánico).</p>
  </div>

  <div class="container">
    <div class="filter-group">
      <select class="select-filter" id="arte-tipo" onchange="updateArtes()" style="margin-bottom:0;">
        <option value="paga">Ads (Campaña de Paga - Meta)</option>
        <option value="organico">Post Orgánico</option>
      </select>
      <select class="select-filter" id="arte-formato" onchange="updateArtes()" style="margin-bottom:0;">
        <option value="carrusel">Carrusel</option>
        <option value="estatico">Estático</option>
        <option value="video">Video</option>
      </select>
    </div>

    <div class="grid-2">
      <!-- Visor interactivo -->
      <div>
        <div class="section-label">Visualizador de Arte</div>
        <div class="arte-preview-box" id="drop-zone">
          <input type="file" class="upload-input" accept="image/*" id="file-input">
          <div class="arte-placeholder" id="placeholder-content">
            <span>🖼️</span>
            Arrastra tu diseño aquí<br>o haz click para subir
          </div>
          <img id="preview-img" alt="Arte Preview" src="">
        </div>
        <p style="font-size:11px; color:var(--muted); margin-top:8px; text-align:center;">Recomendado: 1080x1080px para estáticos/carrusel</p>
      </div>

      <!-- Copys dinámicos -->
      <div>
        <div class="card-box" style="height: 100%;">
          <div class="badge-sm badge-teal" id="copy-arte-badge">COPY PARA PAGA - CARRUSEL</div>
          
          <div class="section-label" style="margin-top:16px;">Título (Gráfico/Video)</div>
          <div class="copy-text-area" id="copy-arte-title" style="font-weight:600; color:#fff; margin-bottom: 20px;">[Carrusel] 3 señales de incrustación que te están elevando el recibo</div>
          
          <div class="section-label">Copy (Caption)</div>
          <div class="copy-text-area" id="copy-arte-body" style="margin-bottom: 20px;">Tu equipo de enfriamiento no solo requiere funcionar; requiere ser eficiente. Desliza para conocer las 3 señales ocultas de incrustación en tu circuito. 👉

Con SAQUIMI tienes diagnóstico de laboratorio, formulación específica y póliza ISO 9001:2025. 

Agenda tu diagnóstico sin costo hoy mismo dando click abajo. 👇</div>
          
          <div class="section-label">Llamado a la acción (Botón de Meta)</div>
          <div class="copy-text-area" id="copy-arte-cta" style="font-weight:600; color:var(--mint);">Más información / Enviar Mensaje</div>

          <button class="copy-btn" onclick="copyText('copy-arte-body', this)"><span>⎘</span> Copiar Caption</button>
        </div>
      </div>
    </div>
  </div>
</div>
"""

v2 = re.sub(r'<!-- ==+ *\n *MÓDULO 2: PROPUESTAS WHATSAPP.*?(?=<!-- ==+ *\n *MÓDULO 3:)', new_whatsapp, v2, flags=re.DOTALL)
v2 = re.sub(r'<!-- ==+ *\n *MÓDULO 3: PROPUESTAS MAILING.*?(?=<!-- ==+ *\n *MÓDULO 4:)', new_mailing, v2, flags=re.DOTALL)
v2 = re.sub(r'<!-- ==+ *\n *MÓDULO 4: PROPUESTA DE ARTES Y COPYS.*?(?=<!-- ==+ *\n *MÓDULO 5:)', new_artes, v2, flags=re.DOTALL)

# Delete updateWA y updateMail javascript as we don't need them (they are static now).
v2 = re.sub(r'// Lógica de WhatsApp.*?// Lógica Mailing', '// Lógica Mailing\\n  ', v2, flags=re.DOTALL)
v2 = re.sub(r'// Lógica Mailing.*?// Lógica Artes', '// Lógica Artes\\n  ', v2, flags=re.DOTALL)

# Replace updateArtes logic
new_update_artes = """// Lógica Artes
  function updateArtes() {
    const tipo = document.getElementById('arte-tipo').value;
    const formato = document.getElementById('arte-formato').value;
    const badge = document.getElementById('copy-arte-badge');
    const t = document.getElementById('copy-arte-title');
    const b = document.getElementById('copy-arte-body');
    const c = document.getElementById('copy-arte-cta');

    badge.innerText = `COPY PARA ${tipo.toUpperCase()} - ${formato.toUpperCase()}`;
    
    if(tipo === 'organico') {
      t.innerText = 'Sin propuestas disponibles';
      b.innerText = `Por el momento no tenemos propuestas de contenido orgánico desarrolladas. Todas las campañas activas sugeridas están enfocadas en pauta digital (Ads) para un retorno medible e inmediato.`;
      c.innerText = '-';
      return;
    }
    
    // Si es paga
    if(formato === 'carrusel') {
      t.innerText = '[Carrusel] 3 señales de incrustación que te están elevando el recibo';
      b.innerText = `Tu equipo de enfriamiento no solo requiere funcionar; requiere ser eficiente. Desliza para conocer las 3 señales ocultas de incrustación en tu circuito. 👉\\n\\nCon SAQUIMI tienes diagnóstico de laboratorio, formulación específica y póliza ISO 9001:2025.\\n\\nAgenda tu diagnóstico sin costo hoy mismo dando click abajo. 👇`;
      c.innerText = 'Más información / Enviar Mensaje';
    } else if(formato === 'estatico') {
      t.innerText = '¿Cuánto te cuesta silenciosamente un mal tratamiento?';
      b.innerText = `El sobreconsumo energético provocado por la incrustación no perdonará tu próximo recibo.\\n\\nProtegemos tu capital y tus operaciones con un servicio químico-técnico que incluye formulación a la medida, visitas mensuales y análisis certificados ISO.\\n\\nNo dejes tus chillers o calderas a la suerte.\\nAgenda tu diagnóstico gratuito en el enlace. 👇`;
      c.innerText = 'Más información / Contactar';
    } else {
      t.innerText = '[Video] El agua de tu planta exige control';
      b.innerText = `Un sistema de enfriamiento sin parámetros controlados es un paro no programado a punto de ocurrir.\\n\\nEn SAQUIMI llevamos más de 30 años previniendo fallas y reduciendo el consumo eléctrico en la industria de Jalisco. \\n\\nAcompáñanos a descubrir en 60 segundos por qué las empresas clase mundial migran a nuestro programa de tratamiento con ISO 9001:2025.\\n\\n👉 Envíanos un mensaje y programa tu diagnóstico sin costo.`;
      c.innerText = 'Ver video / Enviar WhatsApp';
    }
  }"""

v2 = re.sub(r'// Lógica Artes.*?  // Interacción Drag & Drop', new_update_artes + "\\n\\n  // Interacción Drag & Drop", v2, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(v2)
print("File rewritten successfully")
