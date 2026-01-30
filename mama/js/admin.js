// Admin Dashboard JavaScript

document.addEventListener('DOMContentLoaded', () => {
    initSidebar();
    initSections();
    loadDashboard();
    initProductForm();
    initSettingsForm();
    initNotifications();
    startOrderPolling(onNewOrder);

    // Request notification permission
    if ('Notification' in window && Notification.permission === 'default') {
        Notification.requestPermission();
    }
});

// ========== SIDEBAR ==========

function initSidebar() {
    const menuBtn = document.getElementById('menuBtn');
    const sidebar = document.getElementById('sidebar');

    if (menuBtn && sidebar) {
        menuBtn.addEventListener('click', () => {
            sidebar.classList.toggle('active');
        });
    }

    // Nav items
    document.querySelectorAll('.nav-item').forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            const section = item.dataset.section;
            showSection(section);

            // Update active state
            document.querySelectorAll('.nav-item').forEach(i => i.classList.remove('active'));
            item.classList.add('active');

            // Close sidebar on mobile
            if (window.innerWidth < 992) {
                sidebar.classList.remove('active');
            }
        });
    });
}

// ========== SECTIONS ==========

function initSections() {
    // Show dashboard by default
    showSection('dashboard');
}

function showSection(sectionName) {
    // Hide all sections
    document.querySelectorAll('.section').forEach(s => s.classList.remove('active'));

    // Show selected section
    const section = document.getElementById(`${sectionName}-section`);
    if (section) {
        section.classList.add('active');
    }

    // Update page title
    const pageTitle = document.getElementById('pageTitle');
    if (pageTitle) {
        const titleKey = `nav-${sectionName === 'add-product' ? 'add' : sectionName}`;
        pageTitle.textContent = t(titleKey);
    }

    // Load section data
    switch (sectionName) {
        case 'dashboard':
            loadDashboard();
            break;
        case 'orders':
            loadAllOrders();
            break;
        case 'products':
            loadAdminProducts();
            break;
        case 'settings':
            loadSettings();
            break;
    }
}

// ========== DASHBOARD ==========

function loadDashboard() {
    const counts = getProductsCount();
    const orderStats = getOrdersStats();

    // Update stats
    document.getElementById('totalProducts').textContent = counts.total;
    document.getElementById('totalOrders').textContent = orderStats.total;
    document.getElementById('newOrders').textContent = orderStats.new;

    // Load recent orders
    loadRecentOrders();

    // Update badges
    updateBadges();
}

function loadRecentOrders() {
    const container = document.getElementById('recentOrdersList');
    if (!container) return;

    const orders = getOrders().slice(0, 5);

    if (orders.length === 0) {
        container.innerHTML = `<p class="empty-text">${t('no-orders')}</p>`;
        return;
    }

    container.innerHTML = orders.map(order => createOrderCard(order)).join('');
}

// ========== ORDERS ==========

function loadAllOrders() {
    const container = document.getElementById('allOrdersList');
    const emptyState = document.getElementById('ordersEmpty');

    if (!container) return;

    const orders = getOrders();

    if (orders.length === 0) {
        container.style.display = 'none';
        if (emptyState) emptyState.style.display = 'block';
        return;
    }

    container.style.display = 'flex';
    if (emptyState) emptyState.style.display = 'none';

    container.innerHTML = orders.map(order => createOrderCard(order)).join('');
}

function createOrderCard(order) {
    const date = new Date(order.createdAt).toLocaleDateString(getCurrentLang() === 'ar' ? 'ar-DZ' : 'en-US');
    const statusClass = order.status || 'new';
    const statusText = t(`order-${statusClass}`);

    return `
        <div class="order-card ${order.status === 'new' && !order.isRead ? 'new' : ''}">
            <div class="order-info">
                <h4>${order.customerName || 'عميل'}</h4>
                <p>📱 ${order.customerPhone || '-'} | 📅 ${date}</p>
                ${order.details ? `<p>📝 ${order.details.substring(0, 50)}...</p>` : ''}
            </div>
            <span class="order-status ${statusClass}">${statusText}</span>
            <div class="order-actions">
                <button class="btn-view" onclick="viewOrder('${order.id}')">${t('view')}</button>
                ${order.status !== 'completed' ?
            `<button class="btn-complete" onclick="completeOrder('${order.id}')">${t('complete')}</button>` : ''}
                <button class="btn-delete" onclick="removeOrder('${order.id}')">${t('delete')}</button>
            </div>
        </div>
    `;
}

function viewOrder(id) {
    const order = getOrders().find(o => o.id === id);
    if (!order) return;

    markOrderAsRead(id);
    updateBadges();

    // Show order details in alert (can be improved with modal)
    const details = `
الاسم: ${order.customerName}
الهاتف: ${order.customerPhone}
التفاصيل: ${order.details || '-'}
الحالة: ${t(`order-${order.status}`)}
التاريخ: ${new Date(order.createdAt).toLocaleString()}
    `;
    alert(details);
}

function completeOrder(id) {
    updateOrderStatus(id, 'completed');
    showToast(t('order-completed-msg'));
    loadDashboard();
    loadAllOrders();
}

function removeOrder(id) {
    if (confirm(t('confirm-delete'))) {
        deleteOrder(id);
        showToast(t('product-deleted'));
        loadDashboard();
        loadAllOrders();
    }
}

// ========== PRODUCTS ==========

function loadAdminProducts() {
    const container = document.getElementById('adminProductsGrid');
    const emptyState = document.getElementById('productsEmpty');

    if (!container) return;

    const products = getProducts();
    const lang = getCurrentLang();
    const currency = getCurrency();

    if (products.length === 0) {
        container.style.display = 'none';
        if (emptyState) emptyState.style.display = 'block';
        return;
    }

    container.style.display = 'grid';
    if (emptyState) emptyState.style.display = 'none';

    container.innerHTML = products.map(product => {
        const name = lang === 'ar' ? product.nameAr : (lang === 'fr' ? product.nameFr : product.nameEn);

        return `
            <div class="admin-product-card">
                <div class="product-image">
                    ${product.image ? `<img src="${product.image}" alt="${name}">` : '<span style="font-size:3rem;">👗</span>'}
                </div>
                <div class="product-info">
                    <h4>${name}</h4>
                    <p class="price">${product.price.toLocaleString()} ${currency}</p>
                    <div class="actions">
                        <button class="btn-edit" onclick="editProduct('${product.id}')">${t('edit')}</button>
                        <button class="btn-delete" onclick="removeProduct('${product.id}')">${t('delete')}</button>
                    </div>
                </div>
            </div>
        `;
    }).join('');
}

function editProduct(id) {
    const product = getProductById(id);
    if (!product) return;

    // Fill form
    document.getElementById('productId').value = product.id;
    document.getElementById('nameAr').value = product.nameAr || '';
    document.getElementById('nameEn').value = product.nameEn || '';
    document.getElementById('nameFr').value = product.nameFr || '';
    document.getElementById('descAr').value = product.descAr || '';
    document.getElementById('price').value = product.price || '';
    document.getElementById('category').value = product.category || 'women';

    // Sizes
    document.querySelectorAll('.sizes-check input').forEach(cb => {
        cb.checked = product.sizes && product.sizes.includes(cb.value);
    });

    // Image preview
    if (product.image) {
        document.getElementById('imagePreview').innerHTML = `<img src="${product.image}" alt="Preview">`;
    }

    // Show add product section
    showSection('add-product');
    document.querySelector('[data-section="add-product"]').classList.add('active');
}

function removeProduct(id) {
    if (confirm(t('confirm-delete'))) {
        deleteProduct(id);
        showToast(t('product-deleted'));
        loadAdminProducts();
        loadDashboard();
    }
}

// ========== PRODUCT FORM ==========

function initProductForm() {
    const form = document.getElementById('productForm');
    const imageInput = document.getElementById('productImage');
    const preview = document.getElementById('imagePreview');

    if (!form) return;

    // Image preview
    if (imageInput) {
        imageInput.addEventListener('change', async (e) => {
            const file = e.target.files[0];
            if (file) {
                const base64 = await imageToBase64(file);
                preview.innerHTML = `<img src="${base64}" alt="Preview">`;
                preview.dataset.image = base64;
            }
        });
    }

    // Form submit
    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        const id = document.getElementById('productId').value;

        // Get sizes
        const sizes = [];
        document.querySelectorAll('.sizes-check input:checked').forEach(cb => {
            sizes.push(cb.value);
        });

        const productData = {
            nameAr: document.getElementById('nameAr').value,
            nameEn: document.getElementById('nameEn').value,
            nameFr: document.getElementById('nameFr').value,
            descAr: document.getElementById('descAr').value,
            price: parseFloat(document.getElementById('price').value),
            category: document.getElementById('category').value,
            sizes: sizes,
            image: preview.dataset.image || ''
        };

        if (id) {
            // Update existing
            updateProduct(id, productData);
        } else {
            // Add new
            addProduct(productData);
        }

        showToast(t('product-saved'));
        form.reset();
        preview.innerHTML = '';
        preview.dataset.image = '';
        document.getElementById('productId').value = '';

        loadAdminProducts();
        loadDashboard();
    });
}

// ========== SETTINGS ==========

function loadSettings() {
    const settings = getSettings();

    document.getElementById('whatsappNumber').value = settings.whatsappNumber || '';
    document.getElementById('currency').value = settings.currency || 'DZD';
}

function initSettingsForm() {
    const form = document.getElementById('settingsForm');

    if (form) {
        form.addEventListener('submit', (e) => {
            e.preventDefault();

            const settings = {
                whatsappNumber: document.getElementById('whatsappNumber').value,
                currency: document.getElementById('currency').value
            };

            saveSettings(settings);
            showToast(t('settings-saved'));
        });
    }
}

// ========== NOTIFICATIONS ==========

function initNotifications() {
    updateBadges();

    // Notification bell click
    const bell = document.getElementById('notificationBell');
    if (bell) {
        bell.addEventListener('click', () => {
            showSection('orders');
            document.querySelector('[data-section="orders"]').classList.add('active');
            document.querySelectorAll('.nav-item').forEach(i => i.classList.remove('active'));
        });
    }
}

function updateBadges() {
    const newCount = getNewOrdersCount();

    const ordersBadge = document.getElementById('ordersBadge');
    const notifBadge = document.getElementById('notifBadge');

    if (ordersBadge) {
        ordersBadge.textContent = newCount;
        ordersBadge.style.display = newCount > 0 ? 'inline' : 'none';
    }

    if (notifBadge) {
        notifBadge.textContent = newCount;
        notifBadge.style.display = newCount > 0 ? 'inline' : 'none';
    }
}

function onNewOrder() {
    // Refresh data
    loadDashboard();
    loadAllOrders();
    updateBadges();

    // Show notification toast
    showToast(t('new-order-alert'), 'success');

    // Play sound
    playNotificationSound();
}

// ========== TOAST ==========

function showToast(message, type = '') {
    const toast = document.getElementById('toast');
    if (!toast) return;

    toast.textContent = message;
    toast.className = 'toast active';
    if (type) toast.classList.add(type);

    setTimeout(() => {
        toast.classList.remove('active');
    }, 3000);
}

// Make showSection global for inline onclick
window.showSection = showSection;
