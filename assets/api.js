// ─────────────────────────────────────────────
// CONFIG & STATE
// ─────────────────────────────────────────────
const API_URL = 'http://localhost:8000';
const CLIENT_ACCOUNT_ID = 1; // Hardcoded para Saquimi; en multicliente esto viene de la URL o perfil

let token = localStorage.getItem('saquimi_token');
let currentUser = null;

// ─────────────────────────────────────────────
// INIT
// ─────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', async () => {
    if (token) {
        await fetchCurrentUser();
    }
    updateAuthUI();
    await loadCreatives();
});

// ─────────────────────────────────────────────
// AUTH
// ─────────────────────────────────────────────
async function fetchCurrentUser() {
    try {
        const res = await apiFetch('/auth/me');
        if (res.ok) {
            currentUser = await res.json();
        } else {
            logout(false);
        }
    } catch (e) {
        console.warn('No se pudo conectar al backend. Operando en modo offline.');
    }
}

async function login(email, password) {
    const formData = new URLSearchParams();
    formData.append('username', email);
    formData.append('password', password);

    try {
        const res = await fetch(`${API_URL}/auth/token`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
            body: formData
        });

        if (res.ok) {
            const data = await res.json();
            token = data.access_token;
            localStorage.setItem('saquimi_token', token);
            currentUser = data.user;
            document.getElementById('auth-modal').style.display = 'none';
            updateAuthUI();
            await loadCreatives();
            showToast('Sesión iniciada correctamente');
        } else {
            showToast('Credenciales incorrectas', 'error');
        }
    } catch (e) {
        showToast('No se pudo conectar al servidor', 'error');
    }
}

function logout(notify = true) {
    token = null;
    currentUser = null;
    localStorage.removeItem('saquimi_token');
    updateAuthUI();
    loadCreatives();
    if (notify) showToast('Sesión cerrada');
}

function updateAuthUI() {
    const btn = document.getElementById('auth-btn');
    if (!btn) return;
    if (currentUser) {
        const role = currentUser.is_admin ? 'Admin' : 'Cliente';
        btn.innerHTML = `<span>👤</span> ${currentUser.email} <span style="color:var(--muted); font-size:10px;">[${role}]</span> · Salir`;
        btn.onclick = () => logout();
    } else {
        btn.innerHTML = `<span>🔑</span> Iniciar sesión`;
        btn.onclick = () => { document.getElementById('auth-modal').style.display = 'flex'; };
    }

    // Mostrar / ocultar panel admin
    const adminPanel = document.getElementById('admin-upload-panel');
    if (adminPanel) {
        adminPanel.style.display = (currentUser && currentUser.is_admin) ? 'block' : 'none';
    }
}

// ─────────────────────────────────────────────
// API HELPER
// ─────────────────────────────────────────────
function apiFetch(path, options = {}) {
    const headers = { ...options.headers };
    if (token) headers['Authorization'] = `Bearer ${token}`;
    return fetch(`${API_URL}${path}`, { ...options, headers });
}

// ─────────────────────────────────────────────
// LOAD CREATIVES (GRID DINÁMICO)
// ─────────────────────────────────────────────
async function loadCreatives() {
    const container = document.getElementById('dynamic-creatives-grid');
    if (!container) return;

    if (!token) {
        container.innerHTML = `
            <div class="empty-state">
                <span>🔐</span>
                <p>Inicia sesión para ver los materiales de tu cuenta.</p>
            </div>`;
        return;
    }

    container.innerHTML = `<div class="loading-spinner"><div class="spinner"></div><p>Cargando contenido…</p></div>`;

    try {
        const res = await apiFetch(`/creatives/client/${CLIENT_ACCOUNT_ID}`);
        if (!res.ok) { container.innerHTML = `<p style="color:var(--muted)">Error al cargar creativos.</p>`; return; }
        const creatives = await res.json();

        if (creatives.length === 0) {
            container.innerHTML = `
                <div class="empty-state">
                    <span>📭</span>
                    <p>Aún no hay materiales subidos para esta cuenta.<br>
                    ${currentUser && currentUser.is_admin ? 'Usa el panel de administrador para subir el primer archivo.' : 'El equipo de Strata está preparando tus materiales.'}</p>
                </div>`;
            return;
        }

        // Agrupar por categoría
        const groups = creatives.reduce((acc, item) => {
            acc[item.category] = acc[item.category] || [];
            acc[item.category].push(item);
            return acc;
        }, {});

        const categoryLabels = {
            reel: '🎬 Reels',
            script: '📝 Guiones',
            waba: '💬 WhatsApp',
            mailing: '📧 Mailing',
            carousel: '🃏 Carruseles',
            arte: '🎨 Artes'
        };

        let html = '';
        for (const [cat, items] of Object.entries(groups)) {
            const label = categoryLabels[cat] || `📁 ${cat}`;
            html += `<div class="section-label">${label}</div>
                     <div class="creatives-row" id="row-${cat}">`;
            items.forEach(item => {
                html += buildCreativeCard(item);
            });
            html += `</div>`;
        }
        container.innerHTML = html;

    } catch (e) {
        container.innerHTML = `<div class="empty-state"><span>⚠️</span><p>No se pudo conectar al servidor.</p></div>`;
    }
}

// ─────────────────────────────────────────────
// CARD BUILDER
// ─────────────────────────────────────────────
function buildCreativeCard(item) {
    const isAdmin = currentUser && currentUser.is_admin;
    const statusColors = {
        pending: 'var(--yellow)',
        approved: 'var(--green)',
        rejected: 'var(--red)'
    };
    const statusLabels = { pending: '⏳ Pendiente', approved: '✅ Aprobado', rejected: '❌ Rechazado' };
    const statusColor = statusColors[item.status] || statusColors.pending;
    const statusLabel = statusLabels[item.status] || item.status;

    const filePreview = item.file_path
        ? `<div class="card-file-preview">
               <a href="${API_URL}${item.file_path}" target="_blank" class="copy-btn" style="margin-top:0;">
                   <span>📎</span> Ver archivo
               </a>
           </div>`
        : '';

    const adminActions = isAdmin ? `
        <div class="card-admin-actions">
            <button onclick="deleteCreative(${item.id})" class="action-btn danger" title="Eliminar">🗑️</button>
        </div>` : '';

    const clientActions = !isAdmin && currentUser ? `
        <div class="card-status-actions">
            <button onclick="changeStatus(${item.id}, 'approved')" class="action-btn approve" title="Aprobar">✅ Aprobar</button>
            <button onclick="changeStatus(${item.id}, 'rejected')" class="action-btn reject" title="Rechazar">❌ Rechazar</button>
        </div>` : '';

    return `
        <div class="creative-card" id="card-${item.id}" draggable="${isAdmin}">
            ${adminActions}
            <div class="creative-card-header">
                <div>
                    <div class="creative-card-title">${item.title}</div>
                    ${item.description ? `<div class="creative-card-desc">${item.description}</div>` : ''}
                </div>
                <span class="creative-status-badge" style="color:${statusColor}; border-color:${statusColor};">
                    ${statusLabel}
                </span>
            </div>
            ${filePreview}
            ${clientActions}
            <div class="comments-toggle" onclick="toggleComments(${item.id}, this)">
                💬 Ver / agregar comentarios
            </div>
            <div class="comments-section" id="comments-${item.id}" style="display:none;">
                <div class="comments-list" id="comments-list-${item.id}">
                    <div class="loading-spinner small"><div class="spinner"></div></div>
                </div>
                ${currentUser ? `
                <form class="comment-form" onsubmit="submitComment(event, ${item.id})">
                    <textarea class="comment-input" placeholder="Escribe tu comentario..." required></textarea>
                    <button type="submit" class="copy-btn" style="margin-top:8px;"><span>💬</span> Enviar</button>
                </form>` : '<p class="muted-text">Inicia sesión para comentar.</p>'}
            </div>
        </div>`;
}

// ─────────────────────────────────────────────
// COMMENTS
// ─────────────────────────────────────────────
async function toggleComments(itemId, btn) {
    const section = document.getElementById(`comments-${itemId}`);
    const isHidden = section.style.display === 'none';
    section.style.display = isHidden ? 'block' : 'none';
    btn.textContent = isHidden ? '💬 Ocultar comentarios' : '💬 Ver / agregar comentarios';
    if (isHidden) {
        await loadComments(itemId);
    }
}

async function loadComments(itemId) {
    const list = document.getElementById(`comments-list-${itemId}`);
    if (!list || !token) {
        if (list) list.innerHTML = '<p class="muted-text">Inicia sesión para ver los comentarios.</p>';
        return;
    }
    list.innerHTML = `<div class="loading-spinner small"><div class="spinner"></div></div>`;
    try {
        const res = await apiFetch(`/creatives/${itemId}/comments`);
        const comments = await res.json();
        if (comments.length === 0) {
            list.innerHTML = `<p class="muted-text">Aún no hay comentarios. ¡Sé el primero!</p>`;
            return;
        }
        list.innerHTML = comments.map(c => `
            <div class="comment-item">
                <div class="comment-author">👤 Usuario #${c.user_id}</div>
                <div class="comment-text">${c.content}</div>
            </div>`).join('');
    } catch (e) {
        list.innerHTML = `<p class="muted-text">Error al cargar comentarios.</p>`;
    }
}

async function submitComment(event, itemId) {
    event.preventDefault();
    const form = event.target;
    const textarea = form.querySelector('textarea');
    const content = textarea.value.trim();
    if (!content) return;

    try {
        const res = await apiFetch(`/creatives/${itemId}/comments`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ content, creative_item_id: itemId, user_id: null })
        });
        if (res.ok) {
            textarea.value = '';
            await loadComments(itemId);
            showToast('Comentario enviado');
        } else {
            showToast('Error al enviar comentario', 'error');
        }
    } catch (e) {
        showToast('No se pudo conectar al servidor', 'error');
    }
}

// ─────────────────────────────────────────────
// STATUS CHANGE
// ─────────────────────────────────────────────
async function changeStatus(itemId, newStatus) {
    try {
        const res = await apiFetch(`/creatives/${itemId}/status?status=${newStatus}`, {
            method: 'PATCH'
        });
        if (res.ok) {
            showToast(`Estado actualizado a "${newStatus}" ✔️`);
            await loadCreatives();
        } else {
            showToast('Error al actualizar estado', 'error');
        }
    } catch (e) {
        showToast('Sin conexión al servidor', 'error');
    }
}

// ─────────────────────────────────────────────
// DELETE CREATIVE
// ─────────────────────────────────────────────
async function deleteCreative(itemId) {
    if (!confirm('¿Eliminar este material? Esta acción no se puede deshacer.')) return;
    // Si en el futuro necesitas el endpoint de delete, agrégalo aquí
    showToast('Función de eliminación próximamente', 'error');
}

// ─────────────────────────────────────────────
// ADMIN UPLOAD
// ─────────────────────────────────────────────
async function handleCreativeUpload(event) {
    event.preventDefault();
    const form = event.target;
    const submitBtn = form.querySelector('button[type="submit"]');
    submitBtn.disabled = true;
    submitBtn.textContent = 'Subiendo…';

    const formData = new FormData();
    formData.append('title', form.querySelector('#upload-title').value);
    formData.append('category', form.querySelector('#upload-category').value);
    formData.append('description', form.querySelector('#upload-desc').value);
    formData.append('client_account_id', CLIENT_ACCOUNT_ID);

    const fileInput = form.querySelector('#upload-file');
    if (fileInput.files[0]) {
        formData.append('file', fileInput.files[0]);
    }

    try {
        const res = await apiFetch('/creatives/', {
            method: 'POST',
            body: formData
        });

        if (res.ok) {
            showToast('✅ Archivo subido correctamente');
            form.reset();
            await loadCreatives();
        } else {
            const err = await res.json();
            showToast(`Error: ${err.detail || 'No se pudo subir'}`, 'error');
        }
    } catch (e) {
        showToast('No se pudo conectar al servidor', 'error');
    } finally {
        submitBtn.disabled = false;
        submitBtn.textContent = 'Subir Material';
    }
}

// ─────────────────────────────────────────────
// MODALES & UTILIDADES
// ─────────────────────────────────────────────
function closeAuthModal() {
    document.getElementById('auth-modal').style.display = 'none';
}

function submitLogin(e) {
    e.preventDefault();
    const email = document.getElementById('auth-email').value;
    const pass = document.getElementById('auth-pass').value;
    login(email, pass);
}

function showToast(message, type = 'success') {
    const existing = document.getElementById('saquimi-toast');
    if (existing) existing.remove();

    const toast = document.createElement('div');
    toast.id = 'saquimi-toast';
    toast.textContent = message;
    toast.style.cssText = `
        position: fixed; bottom: 32px; right: 32px; z-index: 9999;
        padding: 14px 24px; border-radius: 12px; font-size: 14px; font-weight: 600;
        font-family: 'Teachers', sans-serif; max-width: 340px;
        backdrop-filter: blur(10px);
        background: ${type === 'error' ? 'rgba(239,68,68,0.15)' : 'rgba(16,185,129,0.15)'};
        border: 1px solid ${type === 'error' ? 'var(--red)' : 'var(--mint)'};
        color: ${type === 'error' ? 'var(--red)' : 'var(--mint)'};
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        animation: slideInToast 0.3s ease;
    `;
    document.body.appendChild(toast);
    setTimeout(() => toast.remove(), 3500);
}

// ─────────────────────────────────────────────
// GOOGLE OAUTH — Manejo del token en URL
// (Google redirige a /?auth_token=XXX&user_email=YYY&is_admin=ZZZ)
// ─────────────────────────────────────────────
(function handleGoogleTokenFromURL() {
    const params = new URLSearchParams(window.location.search);
    const googleToken = params.get('auth_token');
    const googleEmail = params.get('user_email');
    const isAdminStr = params.get('is_admin');

    if (googleToken) {
        token = googleToken;
        localStorage.setItem('saquimi_token', googleToken);
        // Limpiar la URL sin reloadar
        window.history.replaceState({}, document.title, window.location.pathname);
        fetchCurrentUser().then(() => {
            updateAuthUI();
            loadCreatives();
            showToast(`¡Bienvenido! Sesión iniciada con Google 🎉`);
        });
    }
})();

function loginWithGoogle() {
    // Redirige al flujo OAuth de Google via el backend
    window.location.href = `${API_URL}/auth/google/login`;
}

// ─────────────────────────────────────────────
// BRAND / ACCOUNT SWITCHER
// ─────────────────────────────────────────────
let activeAccountId = 1;

async function loadBrandSwitcher() {
    if (!currentUser || !currentUser.is_admin) return;
    try {
        const res = await apiFetch('/admin/accounts');
        if (!res.ok) return;
        const accounts = await res.json();
        const select = document.getElementById('brand-switcher');
        if (!select) return;
        select.innerHTML = accounts.map(a =>
            `<option value="${a.id}" ${a.id === activeAccountId ? 'selected' : ''}>${a.name}</option>`
        ).join('');
    } catch (e) {
        console.error('Error cargando cuentas:', e);
    }
}

function switchBrand(val) {
    const newId = parseInt(val);
    if (newId === activeAccountId) return;
    activeAccountId = newId;
    loadCreatives();
    showToast(`Cuenta activa cambiada ✔️`);
}

// Sobreescribir loadCreatives para usar activeAccountId
const _origLoadCreatives = loadCreatives;
loadCreatives = async function () {
    const container = document.getElementById('dynamic-creatives-grid');
    if (!container) return;

    if (!token) {
        container.innerHTML = `<div class="empty-state"><span>🔐</span><p>Inicia sesión para ver los materiales de tu cuenta.</p></div>`;
        return;
    }

    container.innerHTML = `<div class="loading-spinner"><div class="spinner"></div><p>Cargando contenido…</p></div>`;
    try {
        const accountId = activeAccountId;
        const res = await apiFetch(`/creatives/client/${accountId}`);
        if (!res.ok) { container.innerHTML = `<p style="color:var(--muted)">Error al cargar creativos.</p>`; return; }
        const creatives = await res.json();

        if (creatives.length === 0) {
            container.innerHTML = `<div class="empty-state"><span>📭</span><p>Aún no hay materiales.<br>${currentUser && currentUser.is_admin ? 'Sube el primer archivo desde el panel de administrador.' : 'El equipo de Strata está preparando tus materiales.'}</p></div>`;
            return;
        }

        const catLabels = { reel: '🎬 Reels', script: '📝 Guiones', waba: '💬 WhatsApp', mailing: '📧 Mailing', carousel: '🃏 Carruseles', arte: '🎨 Artes' };
        const groups = creatives.reduce((acc, item) => { acc[item.category] = acc[item.category] || []; acc[item.category].push(item); return acc; }, {});
        let html = '';
        for (const [cat, items] of Object.entries(groups)) {
            html += `<div class="section-label">${catLabels[cat] || '📁 ' + cat}</div><div class="creatives-row">`;
            items.forEach(item => { html += buildCreativeCard(item); });
            html += `</div>`;
        }
        container.innerHTML = html;
    } catch (e) {
        container.innerHTML = `<div class="empty-state"><span>⚠️</span><p>No se pudo conectar al servidor.</p></div>`;
    }
};

// ─────────────────────────────────────────────
// ADMIN PANEL FUNCTIONS
// ─────────────────────────────────────────────
async function loadAdminPanel() {
    const panel = document.getElementById('admin-panel-content');
    if (!panel || !currentUser || !currentUser.is_admin) return;

    panel.innerHTML = `<div class="loading-spinner"><div class="spinner"></div><p>Cargando usuarios…</p></div>`;

    // Cargar usuarios y cuentas en paralelo
    const [usersRes, accountsRes] = await Promise.all([
        apiFetch('/admin/users'),
        apiFetch('/admin/accounts')
    ]);
    const users = await usersRes.json();
    const accounts = await accountsRes.json();

    const accountOptions = accounts.map(a => `<option value="${a.id}">${a.name}</option>`).join('');

    const rows = users.map(u => `
        <tr id="user-row-${u.id}">
            <td>${u.id}</td>
            <td>
                ${u.avatar_url ? `<img src="${u.avatar_url}" style="width:24px;height:24px;border-radius:50%;vertical-align:middle;margin-right:6px;">` : '👤'}
                ${u.email}
            </td>
            <td>${u.full_name || '—'}</td>
            <td>
                <select class="admin-select" id="role-${u.id}" onchange="updateUserRole(${u.id})">
                    <option value="client" ${!u.is_admin ? 'selected' : ''}>Cliente</option>
                    <option value="admin"  ${u.is_admin ? 'selected' : ''}>Admin</option>
                </select>
            </td>
            <td>
                <select class="admin-select" id="account-${u.id}" onchange="updateUserRole(${u.id})">
                    <option value="">Sin asignación</option>
                    ${accounts.map(a => `<option value="${a.id}" ${u.client_account_id === a.id ? 'selected' : ''}>${a.name}</option>`).join('')}
                </select>
            </td>
            <td>
                <span class="user-status-badge ${u.is_active ? 'active' : 'inactive'}">
                    ${u.is_active ? '● Activo' : '○ Inactivo'}
                </span>
            </td>
            <td>
                <button class="action-btn danger" onclick="deleteUserAdmin(${u.id})">🗑️</button>
            </td>
        </tr>`).join('');

    panel.innerHTML = `
        <!-- Tabla de usuarios -->
        <div class="admin-panel-box">
            <h3>👥 Usuarios registrados (${users.length})</h3>
            <div style="overflow-x:auto;">
                <table class="admin-table">
                    <thead>
                        <tr>
                            <th>ID</th><th>Email</th><th>Nombre</th>
                            <th>Rol</th><th>Cuenta asignada</th><th>Estado</th><th></th>
                        </tr>
                    </thead>
                    <tbody>${rows}</tbody>
                </table>
            </div>
        </div>

        <!-- Crear nueva cuenta/marca -->
        <div class="admin-panel-box">
            <h3>🏢 Marcas / Cuentas</h3>
            <div class="upload-form-grid" style="grid-template-columns:1fr 1fr auto; align-items:end;">
                <div class="form-field">
                    <label>Nombre de la marca</label>
                    <input type="text" id="new-account-name" placeholder="Ej: Cliente Nuevo S.A.">
                </div>
                <div class="form-field">
                    <label>Descripción</label>
                    <input type="text" id="new-account-desc" placeholder="Descripción breve">
                </div>
                <button class="upload-submit-btn" onclick="createAccount()">+ Crear</button>
            </div>
            <div style="margin-top:20px;">
                ${accounts.map(a => `
                    <div style="display:flex;align-items:center;gap:12px;padding:10px 0;border-bottom:1px solid var(--border);">
                        <span style="font-size:18px;">🏢</span>
                        <div style="flex:1"><strong>${a.name}</strong><br><span style="color:var(--muted);font-size:12px;">${a.description || 'Sin descripción'}</span></div>
                        <span style="font-size:11px;color:var(--muted);">ID: ${a.id}</span>
                    </div>`).join('')}
            </div>
        </div>`;
}

async function updateUserRole(userId) {
    const roleSelect = document.getElementById(`role-${userId}`);
    const accountSelect = document.getElementById(`account-${userId}`);
    const is_admin = roleSelect.value === 'admin';
    const client_account_id = accountSelect.value ? parseInt(accountSelect.value) : null;

    try {
        const res = await apiFetch(`/admin/users/${userId}/role`, {
            method: 'PATCH',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ is_admin, is_active: true, client_account_id })
        });
        if (res.ok) {
            showToast('Usuario actualizado ✔️');
        } else {
            showToast('Error al actualizar', 'error');
        }
    } catch (e) {
        showToast('Sin conexión', 'error');
    }
}

async function deleteUserAdmin(userId) {
    if (!confirm('¿Eliminar este usuario permanentemente?')) return;
    try {
        const res = await apiFetch(`/admin/users/${userId}`, { method: 'DELETE' });
        if (res.ok) {
            showToast('Usuario eliminado');
            await loadAdminPanel();
        } else {
            showToast('Error al eliminar', 'error');
        }
    } catch (e) {
        showToast('Sin conexión', 'error');
    }
}

async function createAccount() {
    const name = document.getElementById('new-account-name').value.trim();
    const desc = document.getElementById('new-account-desc').value.trim();
    if (!name) { showToast('Escribe un nombre para la cuenta', 'error'); return; }

    try {
        const res = await apiFetch(`/admin/accounts?name=${encodeURIComponent(name)}&description=${encodeURIComponent(desc)}`, {
            method: 'POST'
        });
        if (res.ok) {
            showToast('Cuenta creada ✔️');
            await loadAdminPanel();
            await loadBrandSwitcher();
        } else {
            const err = await res.json();
            showToast(err.detail || 'Error al crear cuenta', 'error');
        }
    } catch (e) {
        showToast('Sin conexión', 'error');
    }
}

// Actualizar updateAuthUI para incluir el brand switcher y cargar el admin panel
const _origUpdateAuthUI = updateAuthUI;
updateAuthUI = function () {
    _origUpdateAuthUI();
    const adminNavTab = document.getElementById('admin-nav-tab');
    if (currentUser && currentUser.is_admin) {
        const brandBox = document.getElementById('brand-switcher-box');
        if (brandBox) brandBox.style.display = 'flex';
        if (adminNavTab) adminNavTab.style.display = '';  // show Admin tab
        loadBrandSwitcher();

        // Cargar panel de admin si está activo
        const adminTab = document.getElementById('module-admin');
        if (adminTab && adminTab.classList.contains('active')) {
            loadAdminPanel();
        }
    } else {
        const brandBox = document.getElementById('brand-switcher-box');
        if (brandBox) brandBox.style.display = 'none';
        if (adminNavTab) adminNavTab.style.display = 'none';  // hide Admin tab
    }
};

// Interceptar switchMainTab para cargar el panel admin cuando se active
const _origSwitchMainTab = window.switchMainTab;
window.switchMainTab = function (moduleId, btnElement) {
    if (typeof _origSwitchMainTab === 'function') _origSwitchMainTab(moduleId, btnElement);
    if (moduleId === 'module-admin') loadAdminPanel();
    if (moduleId === 'module-creativos') loadCreatives();
};

