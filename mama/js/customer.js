// Customer Page JavaScript

document.addEventListener('DOMContentLoaded', () => {
    initNavigation();
    loadProducts();
    initFilters();
    initOrderForm();
    initModal();
    updateWhatsAppLinks();
});

// ========== NAVIGATION ==========

function initNavigation() {
    const menuToggle = document.getElementById('menuToggle');
    const mobileMenu = document.getElementById('mobileMenu');

    if (menuToggle && mobileMenu) {
        menuToggle.addEventListener('click', () => {
            mobileMenu.classList.toggle('active');
            menuToggle.classList.toggle('active');
        });

        // Close menu on link click
        mobileMenu.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', () => {
                mobileMenu.classList.remove('active');
                menuToggle.classList.remove('active');
            });
        });
    }

    // Navbar scroll effect
    window.addEventListener('scroll', () => {
        const navbar = document.getElementById('navbar');
        if (navbar) {
            navbar.classList.toggle('scrolled', window.scrollY > 50);
        }
    });
}

// ========== PRODUCTS ==========

function loadProducts(category = 'all') {
    const grid = document.getElementById('productsGrid');
    const emptyState = document.getElementById('emptyState');

    if (!grid) return;

    const products = getProductsByCategory(category);
    const lang = getCurrentLang();
    const currency = getCurrency();

    if (products.length === 0) {
        grid.style.display = 'none';
        if (emptyState) emptyState.style.display = 'block';
        return;
    }

    grid.style.display = 'grid';
    if (emptyState) emptyState.style.display = 'none';

    grid.innerHTML = products.map(product => {
        const name = lang === 'ar' ? product.nameAr : (lang === 'fr' ? product.nameFr : product.nameEn);
        const categoryLabel = t(`filter-${product.category}`);

        return `
            <div class="product-card" data-id="${product.id}" onclick="openProductModal('${product.id}')">
                <div class="product-image ${!product.image ? 'no-image' : ''}">
                    ${product.image ? `<img src="${product.image}" alt="${name}">` : ''}
                    <span class="category-badge ${product.category}">${categoryLabel}</span>
                </div>
                <div class="product-info">
                    <h3>${name}</h3>
                    <p class="product-price">${product.price.toLocaleString()} ${currency}</p>
                </div>
            </div>
        `;
    }).join('');
}

// ========== FILTERS ==========

function initFilters() {
    const filterBtns = document.querySelectorAll('.filter-btn');

    filterBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            filterBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            loadProducts(btn.dataset.category);
        });
    });
}

// ========== PRODUCT MODAL ==========

function initModal() {
    const modal = document.getElementById('productModal');
    const closeBtn = document.getElementById('modalClose');

    if (closeBtn) {
        closeBtn.addEventListener('click', () => {
            modal.classList.remove('active');
        });
    }

    if (modal) {
        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                modal.classList.remove('active');
            }
        });
    }
}

function openProductModal(productId) {
    const product = getProductById(productId);
    if (!product) return;

    const modal = document.getElementById('productModal');
    const lang = getCurrentLang();
    const currency = getCurrency();

    const name = lang === 'ar' ? product.nameAr : (lang === 'fr' ? product.nameFr : product.nameEn);
    const desc = product.descAr || '';

    document.getElementById('modalImage').src = product.image || '';
    document.getElementById('modalImage').alt = name;
    document.getElementById('modalTitle').textContent = name;
    document.getElementById('modalPrice').textContent = `${product.price.toLocaleString()} ${currency}`;
    document.getElementById('modalDescription').textContent = desc;

    // Sizes
    const sizesContainer = document.getElementById('modalSizes');
    if (product.sizes && product.sizes.length) {
        sizesContainer.innerHTML = product.sizes.map(size => `<span>${size}</span>`).join('');
    } else {
        sizesContainer.innerHTML = '';
    }

    // Colors
    const colorsContainer = document.getElementById('modalColors');
    if (product.colors && product.colors.length) {
        colorsContainer.innerHTML = product.colors.map(color =>
            `<span style="background: ${color}; width: 30px; height: 30px; border-radius: 50%; display: inline-block; border: 2px solid #ddd;"></span>`
        ).join('');
    } else {
        colorsContainer.innerHTML = '';
    }

    // Order button
    const orderBtn = document.getElementById('modalOrderBtn');
    orderBtn.onclick = () => {
        const orderData = {
            customerName: '',
            customerPhone: '',
            productName: name,
            price: product.price,
            details: ''
        };

        // Save to orders database
        addOrder({
            ...orderData,
            productId: product.id,
            customerName: 'عميل',
            customerPhone: '-'
        });

        const message = createOrderMessage({
            customerName: '',
            customerPhone: '',
            productName: name,
            price: product.price
        });
        window.open(generateWhatsAppLink(message), '_blank');
    };

    modal.classList.add('active');
}

// ========== ORDER FORM ==========

function initOrderForm() {
    const form = document.getElementById('orderForm');

    if (form) {
        form.addEventListener('submit', (e) => {
            e.preventDefault();

            const customerName = document.getElementById('customerName').value;
            const customerPhone = document.getElementById('customerPhone').value;
            const details = document.getElementById('orderDetails').value;

            // Save order to database
            const order = addOrder({
                customerName,
                customerPhone,
                details,
                source: 'form'
            });

            // Generate WhatsApp message
            const message = createOrderMessage({
                customerName,
                customerPhone,
                details
            });

            // Open WhatsApp
            window.open(generateWhatsAppLink(message), '_blank');

            // Reset form
            form.reset();

            // Show success message
            showToast(t('order-sent') || 'تم إرسال الطلب!');
        });
    }
}

// ========== WHATSAPP LINKS ==========

function updateWhatsAppLinks() {
    const number = getWhatsAppNumber().replace(/[^0-9]/g, '');

    // Update float button
    const floatBtn = document.getElementById('whatsappFloat');
    if (floatBtn) {
        floatBtn.href = `https://wa.me/${number}`;
    }

    // Update main button
    const mainBtn = document.getElementById('whatsappBtn');
    if (mainBtn) {
        mainBtn.href = `https://wa.me/${number}`;
    }
}

// ========== TOAST ==========

function showToast(message) {
    const toast = document.getElementById('toast');
    if (!toast) return;

    toast.textContent = message;
    toast.classList.add('active');

    setTimeout(() => {
        toast.classList.remove('active');
    }, 3000);
}

// ========== SCROLL ANIMATION ==========

function initScrollAnimation() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('revealed');
            }
        });
    }, { threshold: 0.1 });

    document.querySelectorAll('.scroll-reveal').forEach(el => {
        observer.observe(el);
    });
}

// Initialize scroll animation
initScrollAnimation();

// ========== MOBILE BOTTOM NAVIGATION ==========

function initBottomNav() {
    const navItems = document.querySelectorAll('.bottom-nav-item');

    if (navItems.length === 0) return;

    // Update active state on click
    navItems.forEach(item => {
        item.addEventListener('click', (e) => {
            navItems.forEach(i => i.classList.remove('active'));
            item.classList.add('active');
        });
    });

    // Update active state on scroll
    const sections = ['home', 'products', 'about', 'contact'];

    window.addEventListener('scroll', () => {
        let current = '';

        sections.forEach(sectionId => {
            const section = document.getElementById(sectionId);
            if (section) {
                const sectionTop = section.offsetTop;
                const sectionHeight = section.clientHeight;
                if (window.pageYOffset >= sectionTop - 200) {
                    current = sectionId;
                }
            }
        });

        navItems.forEach(item => {
            item.classList.remove('active');
            if (item.getAttribute('href') === `#${current}`) {
                item.classList.add('active');
            }
        });
    });
}

// Initialize bottom navigation
initBottomNav();
