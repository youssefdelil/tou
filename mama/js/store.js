// Store - LocalStorage Database for MAMA Shop
// Free database solution with notifications

const STORE_KEYS = {
    PRODUCTS: 'mama_products',
    ORDERS: 'mama_orders',
    SETTINGS: 'mama_settings',
    LAST_ORDER_CHECK: 'mama_last_order_check'
};

// Default settings
const defaultSettings = {
    whatsappNumber: '+213555123456',
    currency: 'DZD',
    storeName: 'MAMA'
};

// ========== PRODUCTS ==========

function getProducts() {
    const data = localStorage.getItem(STORE_KEYS.PRODUCTS);
    return data ? JSON.parse(data) : [];
}

function saveProducts(products) {
    localStorage.setItem(STORE_KEYS.PRODUCTS, JSON.stringify(products));
}

function addProduct(product) {
    const products = getProducts();
    product.id = Date.now().toString();
    product.createdAt = new Date().toISOString();
    products.unshift(product);
    saveProducts(products);
    return product;
}

function updateProduct(id, updatedProduct) {
    const products = getProducts();
    const index = products.findIndex(p => p.id === id);
    if (index !== -1) {
        products[index] = { ...products[index], ...updatedProduct };
        saveProducts(products);
        return products[index];
    }
    return null;
}

function deleteProduct(id) {
    const products = getProducts();
    const filtered = products.filter(p => p.id !== id);
    saveProducts(filtered);
}

function getProductById(id) {
    const products = getProducts();
    return products.find(p => p.id === id);
}

function getProductsByCategory(category) {
    const products = getProducts();
    if (category === 'all') return products;
    return products.filter(p => p.category === category);
}

function getProductsCount() {
    const products = getProducts();
    return {
        total: products.length,
        women: products.filter(p => p.category === 'women').length,
        men: products.filter(p => p.category === 'men').length,
        kids: products.filter(p => p.category === 'kids').length
    };
}

// ========== ORDERS ==========

function getOrders() {
    const data = localStorage.getItem(STORE_KEYS.ORDERS);
    return data ? JSON.parse(data) : [];
}

function saveOrders(orders) {
    localStorage.setItem(STORE_KEYS.ORDERS, JSON.stringify(orders));
}

function addOrder(order) {
    const orders = getOrders();
    order.id = Date.now().toString();
    order.createdAt = new Date().toISOString();
    order.status = 'new';
    order.isRead = false;
    orders.unshift(order);
    saveOrders(orders);

    // Trigger notification
    notifyNewOrder(order);

    return order;
}

function updateOrderStatus(id, status) {
    const orders = getOrders();
    const index = orders.findIndex(o => o.id === id);
    if (index !== -1) {
        orders[index].status = status;
        orders[index].isRead = true;
        saveOrders(orders);
        return orders[index];
    }
    return null;
}

function markOrderAsRead(id) {
    const orders = getOrders();
    const index = orders.findIndex(o => o.id === id);
    if (index !== -1) {
        orders[index].isRead = true;
        saveOrders(orders);
    }
}

function deleteOrder(id) {
    const orders = getOrders();
    const filtered = orders.filter(o => o.id !== id);
    saveOrders(filtered);
}

function getNewOrdersCount() {
    const orders = getOrders();
    return orders.filter(o => o.status === 'new' && !o.isRead).length;
}

function getOrdersStats() {
    const orders = getOrders();
    return {
        total: orders.length,
        new: orders.filter(o => o.status === 'new').length,
        pending: orders.filter(o => o.status === 'pending').length,
        completed: orders.filter(o => o.status === 'completed').length
    };
}

// ========== SETTINGS ==========

function getSettings() {
    const data = localStorage.getItem(STORE_KEYS.SETTINGS);
    return data ? JSON.parse(data) : defaultSettings;
}

function saveSettings(settings) {
    localStorage.setItem(STORE_KEYS.SETTINGS, JSON.stringify(settings));
}

function getWhatsAppNumber() {
    const settings = getSettings();
    return settings.whatsappNumber || defaultSettings.whatsappNumber;
}

function getCurrency() {
    const settings = getSettings();
    return settings.currency || defaultSettings.currency;
}

// ========== NOTIFICATIONS ==========

function notifyNewOrder(order) {
    // Check if browser supports notifications
    if ('Notification' in window) {
        if (Notification.permission === 'granted') {
            showNotification(order);
        } else if (Notification.permission !== 'denied') {
            Notification.requestPermission().then(permission => {
                if (permission === 'granted') {
                    showNotification(order);
                }
            });
        }
    }

    // Also play sound if available
    playNotificationSound();

    // Store event for polling
    localStorage.setItem('mama_new_order_event', Date.now().toString());
}

function showNotification(order) {
    const notification = new Notification('MAMA - طلب جديد!', {
        body: `طلب جديد من ${order.customerName}`,
        icon: 'images/logo.png',
        badge: 'images/logo.png',
        tag: 'new-order',
        requireInteraction: true
    });

    notification.onclick = function () {
        window.focus();
        window.location.href = 'admin.html';
    };
}

function playNotificationSound() {
    try {
        const audio = new Audio('data:audio/wav;base64,UklGRnoGAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQoGAACBhYqFbF1fdJivrJBhNjVgodDbq2EcBj+a2teleBoAAABD');
        audio.volume = 0.5;
        audio.play().catch(() => { });
    } catch (e) { }
}

// ========== POLLING FOR NEW ORDERS (Admin) ==========

let lastOrderCheck = null;

function startOrderPolling(callback) {
    lastOrderCheck = localStorage.getItem('mama_new_order_event');

    setInterval(() => {
        const currentEvent = localStorage.getItem('mama_new_order_event');
        if (currentEvent && currentEvent !== lastOrderCheck) {
            lastOrderCheck = currentEvent;
            callback();
        }
    }, 2000);
}

// ========== WHATSAPP INTEGRATION ==========

function generateWhatsAppLink(message) {
    const number = getWhatsAppNumber().replace(/[^0-9]/g, '');
    const encodedMessage = encodeURIComponent(message);
    return `https://wa.me/${number}?text=${encodedMessage}`;
}

function createOrderMessage(orderData) {
    const lang = getCurrentLang ? getCurrentLang() : 'ar';
    const currency = getCurrency();

    let message = '';

    if (lang === 'ar') {
        message = `🛍️ *طلب جديد من MAMA*\n\n`;
        message += `👤 الاسم: ${orderData.customerName}\n`;
        message += `📱 الهاتف: ${orderData.customerPhone}\n`;
        if (orderData.productName) {
            message += `👗 المنتج: ${orderData.productName}\n`;
            message += `💰 السعر: ${orderData.price} ${currency}\n`;
        }
        if (orderData.size) message += `📐 المقاس: ${orderData.size}\n`;
        if (orderData.color) message += `🎨 اللون: ${orderData.color}\n`;
        if (orderData.details) message += `📝 التفاصيل: ${orderData.details}\n`;
        message += `\n⏰ الوقت: ${new Date().toLocaleString('ar-DZ')}`;
    } else if (lang === 'fr') {
        message = `🛍️ *Nouvelle commande MAMA*\n\n`;
        message += `👤 Nom: ${orderData.customerName}\n`;
        message += `📱 Téléphone: ${orderData.customerPhone}\n`;
        if (orderData.productName) {
            message += `👗 Produit: ${orderData.productName}\n`;
            message += `💰 Prix: ${orderData.price} ${currency}\n`;
        }
        if (orderData.size) message += `📐 Taille: ${orderData.size}\n`;
        if (orderData.details) message += `📝 Détails: ${orderData.details}\n`;
        message += `\n⏰ Heure: ${new Date().toLocaleString('fr-FR')}`;
    } else {
        message = `🛍️ *New Order from MAMA*\n\n`;
        message += `👤 Name: ${orderData.customerName}\n`;
        message += `📱 Phone: ${orderData.customerPhone}\n`;
        if (orderData.productName) {
            message += `👗 Product: ${orderData.productName}\n`;
            message += `💰 Price: ${orderData.price} ${currency}\n`;
        }
        if (orderData.size) message += `📐 Size: ${orderData.size}\n`;
        if (orderData.details) message += `📝 Details: ${orderData.details}\n`;
        message += `\n⏰ Time: ${new Date().toLocaleString('en-US')}`;
    }

    return message;
}

// ========== IMAGE HANDLING ==========

function imageToBase64(file) {
    return new Promise((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => resolve(reader.result);
        reader.onerror = reject;
        reader.readAsDataURL(file);
    });
}

// ========== DEMO DATA ==========

function loadDemoProducts() {
    const products = getProducts();
    if (products.length === 0) {
        const demoProducts = [
            {
                id: '1',
                nameAr: 'فستان سهرة أنيق',
                nameEn: 'Elegant Evening Dress',
                nameFr: 'Robe de Soirée Élégante',
                descAr: 'فستان سهرة فاخر مناسب للمناسبات الخاصة',
                price: 15000,
                category: 'women',
                sizes: ['S', 'M', 'L'],
                colors: ['#000000', '#800080', '#FF0000'],
                image: '',
                createdAt: new Date().toISOString()
            },
            {
                id: '2',
                nameAr: 'بدلة رجالية كلاسيكية',
                nameEn: 'Classic Men Suit',
                nameFr: 'Costume Classique Homme',
                descAr: 'بدلة رجالية أنيقة للمناسبات الرسمية',
                price: 25000,
                category: 'men',
                sizes: ['M', 'L', 'XL'],
                colors: ['#000000', '#1a1a2e'],
                image: '',
                createdAt: new Date().toISOString()
            },
            {
                id: '3',
                nameAr: 'طقم أطفال ملون',
                nameEn: 'Colorful Kids Set',
                nameFr: 'Ensemble Enfants Coloré',
                descAr: 'طقم ملابس مريح وملون للأطفال',
                price: 5000,
                category: 'kids',
                sizes: ['XS', 'S', 'M'],
                colors: ['#FF0000', '#00FF00', '#0000FF'],
                image: '',
                createdAt: new Date().toISOString()
            }
        ];
        saveProducts(demoProducts);
    }
}

// Initialize demo data
loadDemoProducts();
