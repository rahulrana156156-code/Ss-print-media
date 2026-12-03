/**
 * VistaPrint India Clone - SS Print Media
 * Application Logic & Interactivity
 */

(function () {
  'use strict';

  // Data from data.js
  const data = window.VISTAPRINT_DATA || {};

  // App State
  let cart = [];
  let favorites = new Set();
  let currentCustomizingProduct = null;

  // DOM Elements
  const searchInput = document.getElementById('siteSearchInput');
  const searchResultsBox = document.getElementById('searchAutocompleteBox');
  const cartDrawer = document.getElementById('cartDrawer');
  const cartOverlay = document.getElementById('cartOverlay');
  const cartBadge = document.getElementById('cartBadgeCount');
  const cartItemsList = document.getElementById('cartItemsList');
  const cartSubtotalEl = document.getElementById('cartSubtotalAmount');
  const favCountEl = document.getElementById('favCount');
  const customizerModal = document.getElementById('customizerModal');
  const toastEl = document.getElementById('toastNotice');

  // Initialize
  document.addEventListener('DOMContentLoaded', () => {
    initNavigation();
    initCarousels();
    initSearch();
    initCart();
    initCustomizer();
    initFavButtons();
  });

  // Toast Helper
  function showToast(message) {
    if (!toastEl) return;
    toastEl.querySelector('.toast-msg').textContent = message;
    toastEl.classList.add('show');
    setTimeout(() => {
      toastEl.classList.remove('show');
    }, 2800);
  }

  // 1. Navigation & Mega Menu setup
  function initNavigation() {
    const navList = document.getElementById('mainNavList');
    if (!navList || !data.navigation) return;

    // Render nav items with mega menu
    const megaMap = data.megaMenus || {};

    navList.innerHTML = data.navigation.map(nav => {
      const isRed = nav.text === 'Offers' || nav.text.includes('Calendars');
      const megaGroups = megaMap[nav.text] || null;

      let megaHtml = '';
      if (megaGroups && megaGroups.length > 0) {
        megaHtml = `
          <div class="mega-menu-panel">
            <div class="container mega-menu-inner">
              <div class="mega-menu-grid">
                ${megaGroups.map(group => `
                  <div class="mega-menu-column">
                    <h4>${group.group}</h4>
                    <ul>
                      ${group.items.map(it => `
                        <li>
                          <a href="#" onclick="openQuickView('${escapeHtml(it.title)}', '₹150'); return false;">
                            ${escapeHtml(it.title)}
                            ${it.badge ? `<span class="menu-badge ${it.badge.toLowerCase()}">${it.badge}</span>` : ''}
                          </a>
                        </li>
                      `).join('')}
                    </ul>
                  </div>
                `).join('')}
              </div>
              <div class="mega-menu-footer">
                <a href="#" class="see-all-link">See all ${escapeHtml(nav.text)} &rarr;</a>
              </div>
            </div>
          </div>
        `;
      }

      return `
        <li class="nav-item">
          <a href="#" class="nav-link ${isRed ? 'highlight-red' : ''}">${escapeHtml(nav.text)}</a>
          ${megaHtml}
        </li>
      `;
    }).join('');
  }

  // 2. Carousel Horizontal Scroll Controls
  function initCarousels() {
    document.querySelectorAll('.carousel-wrapper').forEach(wrapper => {
      const track = wrapper.querySelector('.products-carousel-track');
      const prevBtn = wrapper.querySelector('.arrow-prev');
      const nextBtn = wrapper.querySelector('.arrow-next');

      if (!track || !prevBtn || !nextBtn) return;

      const updateArrows = () => {
        prevBtn.disabled = track.scrollLeft <= 10;
        nextBtn.disabled = track.scrollLeft >= track.scrollWidth - track.clientWidth - 10;
      };

      prevBtn.addEventListener('click', () => {
        track.scrollBy({ left: -340, behavior: 'smooth' });
      });

      nextBtn.addEventListener('click', () => {
        track.scrollBy({ left: 340, behavior: 'smooth' });
      });

      track.addEventListener('scroll', updateArrows);
      updateArrows();
    });
  }

  // 3. Search & Autocomplete
  function initSearch() {
    if (!searchInput || !searchResultsBox) return;

    // Build search pool from all sections
    const pool = [];
    const collectProducts = (list, categoryName) => {
      if (!list) return;
      list.forEach(p => {
        pool.push({
          title: p.title,
          badge: p.badge || categoryName || 'Product',
          image: p.image || '',
          url: p.url || '#'
        });
      });
    };

    if (data.popularProducts) collectProducts(data.popularProducts.products, 'Popular');
    if (data.trending) collectProducts(data.trending.products, 'Trending');
    if (data.labelsStickersPackaging) collectProducts(data.labelsStickersPackaging.products, 'Labels & Packaging');
    if (data.exploreMore) collectProducts(data.exploreMore.products, 'Explore');
    if (data.newArrivals) collectProducts(data.newArrivals.products, 'New Arrival');

    searchInput.addEventListener('input', (e) => {
      const q = e.target.value.trim().toLowerCase();
      if (!q || q.length < 2) {
        searchResultsBox.classList.remove('active');
        return;
      }

      const matches = pool.filter(item => item.title.toLowerCase().includes(q)).slice(0, 7);

      if (matches.length === 0) {
        searchResultsBox.innerHTML = `
          <div style="padding: 16px; text-align: center; color: #6b7280; font-size: 13.5px;">
            No products found matching "<strong>${escapeHtml(q)}</strong>"
          </div>
        `;
      } else {
        searchResultsBox.innerHTML = matches.map(item => `
          <div class="autocomplete-item" onclick="openProductCustomizer('${escapeHtml(item.title)}', '${escapeHtml(item.badge)}', '${item.image}');">
            <img src="${item.image}" alt="${escapeHtml(item.title)}" onerror="this.src='https://via.placeholder.com/60?text=VP'">
            <div class="item-info">
              <div class="item-title">${escapeHtml(item.title)}</div>
              <div class="item-badge">${escapeHtml(item.badge)}</div>
            </div>
          </div>
        `).join('');
      }

      searchResultsBox.classList.add('active');
    });

    document.addEventListener('click', (e) => {
      if (!e.target.closest('.search-container')) {
        searchResultsBox.classList.remove('active');
      }
    });
  }

  // 4. Shopping Cart Drawer
  function initCart() {
    const openCartBtn = document.getElementById('openCartBtn');
    const closeCartBtn = document.getElementById('closeCartBtn');

    if (openCartBtn) {
      openCartBtn.addEventListener('click', () => toggleCart(true));
    }
    if (closeCartBtn) {
      closeCartBtn.addEventListener('click', () => toggleCart(false));
    }
    if (cartOverlay) {
      cartOverlay.addEventListener('click', () => toggleCart(false));
    }

    const whatsappOrderBtn = document.getElementById('btnProceedCheckout');
    if (whatsappOrderBtn) {
      whatsappOrderBtn.addEventListener('click', () => {
        if (cart.length === 0) {
          showToast('Your cart is empty! Add items to order.');
          return;
        }
        let total = cart.reduce((s, i) => s + (i.price * i.quantity), 0);
        let itemsSummary = cart.map(i => `- ${i.title} (Finish: ${i.finish}) x ${i.quantity} = ₹${(i.price * i.quantity).toLocaleString('en-IN')}`).join('\n');
        let msg = `*Order Inquiry - SS Print Media*\n\n${itemsSummary}\n\n*Estimated Total: ₹${total.toLocaleString('en-IN')}*\n\nPlease let me know production & delivery details.`;
        let waUrl = `https://api.whatsapp.com/send?phone=919876543210&text=${encodeURIComponent(msg)}`;
        window.open(waUrl, '_blank');
        showToast('Opening WhatsApp with your order details...');
      });
    }

    const requestQuoteBtn = document.getElementById('btnRequestQuote');
    if (requestQuoteBtn) {
      requestQuoteBtn.addEventListener('click', () => {
        if (cart.length === 0) {
          showToast('Your cart is empty! Add items to order.');
          return;
        }
        let total = cart.reduce((s, i) => s + (i.price * i.quantity), 0);
        let customerName = prompt('Please enter your Name & Phone Number for the order inquiry:');
        if (customerName) {
          alert(`Thank you, ${customerName}!\n\nYour order request for ₹${total.toLocaleString('en-IN')} has been submitted successfully.\nOur SS Print Media team will contact you shortly.`);
          cart = [];
          updateCartUI();
          toggleCart(false);
        }
      });
    }
  }

  function toggleCart(open) {
    if (open) {
      cartDrawer.classList.add('active');
      cartOverlay.classList.add('active');
    } else {
      cartDrawer.classList.remove('active');
      cartOverlay.classList.remove('active');
    }
  }

  window.addToCart = function (title, priceStr, image, finish, qty) {
    const rawPrice = parseInt(priceStr.replace(/[^0-9]/g, '')) || 250;
    const quantity = parseInt(qty) || 1;

    // Check if item exists
    const existing = cart.find(i => i.title === title && i.finish === finish);
    if (existing) {
      existing.quantity += quantity;
    } else {
      cart.push({
        id: Date.now() + Math.random(),
        title: title,
        price: rawPrice,
        image: image,
        finish: finish || 'Standard',
        quantity: quantity
      });
    }

    updateCartUI();
    showToast(`Added "${title}" to Cart!`);
    toggleCart(true);
  };

  window.updateCartQty = function (id, delta) {
    const item = cart.find(i => i.id === id);
    if (!item) return;

    item.quantity += delta;
    if (item.quantity <= 0) {
      cart = cart.filter(i => i.id !== id);
    }
    updateCartUI();
  };

  function updateCartUI() {
    if (!cartBadge || !cartItemsList || !cartSubtotalEl) return;

    const totalCount = cart.reduce((sum, item) => sum + item.quantity, 0);
    cartBadge.textContent = totalCount;

    if (cart.length === 0) {
      cartItemsList.innerHTML = `
        <div style="text-align: center; padding: 40px 10px; color: #6b7280;">
          <svg style="width: 50px; height: 50px; margin: 0 auto 12px; color: #cbd5e1;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z" />
          </svg>
          <p style="font-size: 15px; font-weight: 600; color: #374151;">Your cart is empty</p>
          <p style="font-size: 13px; margin-top: 4px;">Explore our popular products and start customizing!</p>
        </div>
      `;
      cartSubtotalEl.textContent = '₹0';
      return;
    }

    let subtotal = 0;
    cartItemsList.innerHTML = cart.map(item => {
      const itemTotal = item.price * item.quantity;
      subtotal += itemTotal;
      return `
        <div class="cart-item-card">
          <img src="${item.image}" alt="${escapeHtml(item.title)}" onerror="this.src='https://via.placeholder.com/80?text=SS+Print'">
          <div class="cart-item-info">
            <div class="cart-item-title">${escapeHtml(item.title)}</div>
            <div style="font-size: 12px; color: #64748b; margin-bottom: 4px;">Finish: ${escapeHtml(item.finish)}</div>
            <div class="cart-item-price">₹${itemTotal.toLocaleString('en-IN')}</div>
            <div class="cart-item-qty-row">
              <button class="qty-btn" onclick="updateCartQty(${item.id}, -1)">-</button>
              <span style="font-size: 13px; font-weight: 700; min-width: 18px; text-align: center;">${item.quantity}</span>
              <button class="qty-btn" onclick="updateCartQty(${item.id}, 1)">+</button>
            </div>
          </div>
        </div>
      `;
    }).join('');

    cartSubtotalEl.textContent = `₹${subtotal.toLocaleString('en-IN')}`;
  }

  // 5. Product Customizer Modal
  function initCustomizer() {
    const closeBtn = document.getElementById('closeCustomizerBtn');
    if (closeBtn) {
      closeBtn.addEventListener('click', () => {
        customizerModal.classList.remove('active');
      });
    }

    if (customizerModal) {
      customizerModal.addEventListener('click', (e) => {
        if (e.target === customizerModal) {
          customizerModal.classList.remove('active');
        }
      });
    }

    const form = document.getElementById('customizerForm');
    if (form) {
      form.addEventListener('submit', (e) => {
        e.preventDefault();
        if (!currentCustomizingProduct) return;

        const qty = parseInt(document.getElementById('customizerQty').value) || 100;
        const finish = document.querySelector('.pill-option-btn.selected')?.dataset.finish || 'Matte Finish';
        const customText = document.getElementById('customizerText').value;

        window.addToCart(
          `${currentCustomizingProduct.title} (${customText ? customText : 'Custom Design'})`,
          document.getElementById('customizerCalculatedPrice').textContent,
          currentCustomizingProduct.image,
          finish,
          1
        );

        customizerModal.classList.remove('active');
      });
    }
  }

  window.openProductCustomizer = function (title, badge, image) {
    currentCustomizingProduct = { title, badge, image };

    document.getElementById('customizerTitle').textContent = title;
    document.getElementById('customizerBadge').textContent = badge || 'Standard Quality';
    document.getElementById('customizerPreviewImg').src = image;

    // Recalculate price
    calculateCustomizerPrice();

    customizerModal.classList.add('active');
    searchResultsBox?.classList.remove('active');
  };

  window.openQuickView = function (title, price) {
    window.openProductCustomizer(
      title,
      price || 'BUY 100 @ ₹200',
      'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/New%20Vistaprint%20Core%20Website/NVHP%20Tiles/IN_NVHPTiles_VistingCards_01'
    );
  };

  window.selectFinishPill = function (btn, finish) {
    document.querySelectorAll('.pill-option-btn').forEach(b => b.classList.remove('selected'));
    btn.classList.add('selected');
    calculateCustomizerPrice();
  };

  window.calculateCustomizerPrice = function () {
    const qtySelect = document.getElementById('customizerQty');
    const priceEl = document.getElementById('customizerCalculatedPrice');
    if (!qtySelect || !priceEl) return;

    const qty = parseInt(qtySelect.value) || 100;
    const selectedFinish = document.querySelector('.pill-option-btn.selected')?.dataset.finish || 'Matte';

    let baseRate = 2.0; // 2 Rs per unit
    if (selectedFinish === 'Glossy') baseRate = 2.2;
    if (selectedFinish === 'Velvet Touch') baseRate = 3.5;
    if (selectedFinish === 'Raised Gold Foil') baseRate = 5.0;

    let total = Math.round(qty * baseRate);
    if (qty >= 500) total = Math.round(total * 0.85); // 15% discount for bulk
    priceEl.textContent = `₹${total.toLocaleString('en-IN')}`;
  };

  // 6. Favorites Wishlist
  function initFavButtons() {
    document.querySelectorAll('.favorite-btn').forEach(btn => {
      btn.addEventListener('click', (e) => {
        e.stopPropagation();
        const id = btn.dataset.prodId;
        if (favorites.has(id)) {
          favorites.delete(id);
          btn.classList.remove('active');
          showToast('Removed from Favorites');
        } else {
          favorites.add(id);
          btn.classList.add('active');
          showToast('Saved to Favorites!');
        }
        if (favCountEl) favCountEl.textContent = favorites.size;
      });
    });
  }

  // 7. Security Helper
  function escapeHtml(str) {
    if (!str) return '';
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

})();
