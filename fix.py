import re

ORIG = "../index.html"
V2   = "index.html"

with open(ORIG, 'r', encoding='utf-8') as f:
    orig = f.read()

with open(V2, 'r', encoding='utf-8') as f:
    v2 = f.read()

# ─────────────────────────────────────────────────────────────
# 1. EXTRAER REELS 3-5 DEL ORIGINAL (reel-2, reel-3, reel-4)
# ─────────────────────────────────────────────────────────────
reel3_match = re.search(r'(<!-- ══════════ REEL 3 ══════════ -->.*?)(  <!-- ══════════ REEL 4)', orig, re.DOTALL)
reel4_match = re.search(r'(<!-- ══════════ REEL 4 ══════════ -->.*?)(  <!-- ══════════ REEL 5)', orig, re.DOTALL)
reel5_match = re.search(r'(<!-- ══════════ REEL 5 ══════════ -->.*?)(\n\n</div><!-- /tabs-wrapper -->)', orig, re.DOTALL)

reel3 = reel3_match.group(1).strip() if reel3_match else ""
reel4 = reel4_match.group(1).strip() if reel4_match else ""
reel5 = reel5_match.group(1).strip() if reel5_match else ""

print("Reels extracted:", bool(reel3), bool(reel4), bool(reel5))

# ─────────────────────────────────────────────────────────────
# 2. REEMPLAZAR los reels limitados por los 5 completos
# ─────────────────────────────────────────────────────────────
# En v2 los tabs dicen data-reel="2","3","4" pero el HTML solo tiene 2 reel-panel
# El bloque actual termina en  </div>\n        </div>\n    </div>  (cierre de module-reels)
# Buscamos el lugar justo antes del cierre de module-reels

insert_marker = '        </div>\n    </div>\n\n    <!-- ==============================================\n     MÓDULO 2: PROPUESTAS WHATSAPP'

reels_to_insert = "\n\n" + reel3 + "\n\n" + reel4 + "\n\n" + reel5 + "\n\n        </div>\n    </div>\n\n    <!-- ==============================================\n     MÓDULO 2: PROPUESTAS WHATSAPP"

# Reemplaza el primer cierre + inicio módulo 2
v2 = v2.replace(insert_marker, reels_to_insert, 1)

# ─────────────────────────────────────────────────────────────
# 3. CENTRADO CORRECTO EN CSS
# ─────────────────────────────────────────────────────────────
# Asegurar que .tabs-wrapper, .container, .hero usen margin:0 auto y max-width

css_center_patch = """
        /* ── CENTRADO GLOBAL ── */
        .tabs-wrapper {
            max-width: 1100px;
            margin: 0 auto;
            padding: 0 40px;
            position: relative;
            z-index: 1;
        }
        .container {
            max-width: 1100px;
            margin: 0 auto;
            padding: 40px 40px 0;
            position: relative;
            z-index: 1;
        }
        .hero {
            max-width: 780px;
            margin: 0 auto;
            padding: 40px 40px 20px;
            text-align: center;
            position: relative;
            z-index: 1;
        }
        .module-panel {
            padding-bottom: 60px;
        }
"""
# Inject before </style>
v2 = v2.replace("    </style>", css_center_patch + "\n    </style>", 1)

# ─────────────────────────────────────────────────────────────
# 4. ADMIN GATING — Materiales Independientes
# ─────────────────────────────────────────────────────────────
# a) Quitar el botón de Diseños Independientes de la barra pública
old_btn = """        <button class="main-tab-btn" onclick="switchMainTab('module-disenos', this)">
            <span>✨</span> Diseños Independientes
        </button>"""
v2 = v2.replace(old_btn, "")

# b) Convertir el panel de diseños a oculto con class 'admin-only'
v2 = v2.replace('<div id="module-disenos" class="module-panel">', '<div id="module-disenos" class="module-panel" style="display:none;">')

# c) Agregar CSS para admin
admin_css = """
        /* ── ADMIN ── */
        .admin-nav-btn { display: none; }
        body.is-admin .admin-nav-btn { display: flex !important; }
"""
v2 = v2.replace("    </style>", admin_css + "\n    </style>", 1)

# d) Agregar botón admin en header
admin_header_inject = """<button id="admin-btn" class="copy-btn" onclick="toggleAdminLogin()" style="padding:7px 14px; margin-left:8px; font-size:11px;">🔒 Admin</button>"""
v2 = v2.replace('        <div style="display:flex; gap:16px; align-items:center;">', '        <div style="display:flex; gap:16px; align-items:center;">\n            ' + admin_header_inject)

# e) Agregar modal + JS de admin al final, antes de </body>
admin_script = """
    <!-- ADMIN MODAL -->
    <div id="admin-login-modal" style="display:none; position:fixed; inset:0; background:rgba(7,20,35,0.92); backdrop-filter:blur(12px); z-index:1000; align-items:center; justify-content:center;">
      <div style="background:#0e2440; border:1px solid rgba(41,222,161,0.3); border-radius:16px; padding:36px; width:340px; position:relative;">
        <button onclick="toggleAdminLogin()" style="position:absolute; top:14px; right:16px; background:none; border:none; color:#6b8fa8; cursor:pointer; font-size:18px;">✕</button>
        <h3 style="margin-bottom:24px; font-family:'Special Gothic',sans-serif; font-size:18px;">Acceso Administrador</h3>
        <input id="admin-pass-input" type="password" placeholder="Contraseña" class="select-filter" style="width:100%; max-width:100%; margin-bottom:16px;" onkeydown="if(event.key==='Enter') checkAdminPass()">
        <button onclick="checkAdminPass()" class="tab-btn active" style="width:100%; padding:12px; font-size:14px;">Ingresar</button>
        <p id="admin-err" style="color:#ef4444; font-size:12px; margin-top:10px; display:none;">Contraseña incorrecta.</p>
      </div>
    </div>

    <script>
      const ADMIN_PASS = 'saquimi2026';
      let isAdmin = false;

      function toggleAdminLogin() {
        const m = document.getElementById('admin-login-modal');
        if(isAdmin) {
          logoutAdmin(); return;
        }
        m.style.display = m.style.display === 'flex' ? 'none' : 'flex';
        setTimeout(() => document.getElementById('admin-pass-input').focus(), 100);
      }

      function checkAdminPass() {
        const val = document.getElementById('admin-pass-input').value;
        if(val === ADMIN_PASS) {
          document.getElementById('admin-login-modal').style.display = 'none';
          document.getElementById('admin-err').style.display = 'none';
          isAdmin = true;
          document.body.classList.add('is-admin');
          // Mostrar tab de Diseños
          const nav = document.querySelector('.main-nav');
          const btn = document.createElement('button');
          btn.className = 'main-tab-btn admin-nav-btn';
          btn.innerHTML = '<span>✨</span> Diseños Independientes';
          btn.onclick = function() { switchMainTab('module-disenos', btn); };
          nav.appendChild(btn);
          document.getElementById('admin-btn').innerHTML = '🔓 Admin';
          document.getElementById('module-disenos').style.display = '';
        } else {
          document.getElementById('admin-err').style.display = 'block';
        }
      }

      function logoutAdmin() {
        isAdmin = false;
        document.body.classList.remove('is-admin');
        document.getElementById('admin-btn').innerHTML = '🔒 Admin';
        // Ocultar tab y panel
        document.querySelectorAll('.admin-nav-btn').forEach(b => b.remove());
        document.getElementById('module-disenos').style.display = 'none';
        // Si estaba en diseños, volver a reels
        const p = document.getElementById('module-disenos');
        if(p.classList.contains('active')) {
          switchMainTab('module-reels', document.querySelector('[onclick*="module-reels"]'));
        }
      }
    </script>
"""
v2 = v2.replace("</body>", admin_script + "\n</body>", 1)

with open(V2, 'w', encoding='utf-8') as f:
    f.write(v2)

print("Done! All fixes applied.")
