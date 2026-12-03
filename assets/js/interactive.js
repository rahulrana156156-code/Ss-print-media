// ==========================================================================
// SS PRINT MEDIA - COMPLETE INTERACTIVE SYSTEM
// (Carousels, Promobar, Search, Mobile Menu, Product Quick-View, Info Modals,
//  Favourites, and Bottom-Right Call/WhatsApp Popup)
// ==========================================================================

(function() {
    var PHONE_RAW = '+919873483250';
    var PHONE_DISPLAY = '+91 98734 83250';
    var WA_BASE = 'https://wa.me/919873483250';
    var PREFIX = window.location.pathname.indexOf('/products/') !== -1 ? '../' : '';

    function initInteractiveSite() {
        // 1. CAROUSEL NEXT, PREVIOUS & BULLET BUTTONS
        function initCarousels() {
            var carouselContainers = document.querySelectorAll('.swan-adaptive-carousel, .swan-carousel, [class*="carousel"]');
            carouselContainers.forEach(function(container) {
                if (container.dataset.ssCarouselBound === '1') return;
                container.dataset.ssCarouselBound = '1';

                var track = container.querySelector('.swan-adaptive-carousel-track, .swan-carousel-track, ul[class*="track"], [class*="track"]');
                var prevBtns = container.querySelectorAll('button[aria-label*="Previous"], button[aria-label*="previous slide"], button[aria-label*="Prev"]');
                var nextBtns = container.querySelectorAll('button[aria-label*="Next"], button[aria-label*="next slide"]');

                if (track) {
                    prevBtns.forEach(function(btn) {
                        btn.removeAttribute('disabled');
                        btn.classList.remove('swan-adaptive-carousel-slide-navigation-internal-disabled');
                        btn.style.cursor = 'pointer';
                        btn.addEventListener('click', function(e) {
                            e.preventDefault();
                            e.stopPropagation();
                            var scrollAmount = Math.max(280, track.clientWidth * 0.75);
                            track.scrollBy({ left: -scrollAmount, behavior: 'smooth' });
                        });
                    });

                    nextBtns.forEach(function(btn) {
                        btn.removeAttribute('disabled');
                        btn.classList.remove('swan-adaptive-carousel-slide-navigation-internal-disabled');
                        btn.style.cursor = 'pointer';
                        btn.addEventListener('click', function(e) {
                            e.preventDefault();
                            e.stopPropagation();
                            var scrollAmount = Math.max(280, track.clientWidth * 0.75);
                            track.scrollBy({ left: scrollAmount, behavior: 'smooth' });
                        });
                    });

                    var bulletBtns = container.querySelectorAll('.swan-adaptive-carousel-slide-picker-internal-button');
                    bulletBtns.forEach(function(bullet, idx) {
                        bullet.style.cursor = 'pointer';
                        bullet.addEventListener('click', function(e) {
                            e.preventDefault();
                            var scrollAmount = track.clientWidth * idx;
                            track.scrollTo({ left: scrollAmount, behavior: 'smooth' });
                            bulletBtns.forEach(function(b) { b.classList.remove('swan-adaptive-carousel-slide-picker-internal-active'); });
                            bullet.classList.add('swan-adaptive-carousel-slide-picker-internal-active');
                        });
                    });
                }
            });

            // Announcement promobar slider fallback (cycles text slides cleanly)
            var promoSlides = [
                'Early Bird Offer: Up to 25% off Custom Calendars, Diaries & Notebooks | ',
                'Corporate Bulk Printing: Custom Visiting Cards, T-Shirts & Welcome Kits | ',
                'Need Custom Printing Fast? Call or WhatsApp SS Print Media: ' + PHONE_DISPLAY + ' | '
            ];
            var promoIdx = 0;
            var promoBar = document.querySelector('[class*="sitewide-comms"], [id*="Rjo0Oy8"], [id*="oA26ubx"]');
            if (promoBar) {
                var pPrev = promoBar.querySelector('button[aria-label*="previous" i]');
                var pNext = promoBar.querySelector('button[aria-label*="next" i]');
                var pText = promoBar.querySelector('p, span');
                if (pPrev && pNext && pText) {
                    var updatePromo = function(dir) {
                        promoIdx = (promoIdx + dir + promoSlides.length) % promoSlides.length;
                        if (pText.childNodes.length && pText.childNodes[0].nodeType === 3) {
                            pText.childNodes[0].textContent = promoSlides[promoIdx];
                        }
                    };
                    pPrev.removeAttribute('disabled');
                    pNext.removeAttribute('disabled');
                    pPrev.addEventListener('click', function(e) { e.preventDefault(); updatePromo(-1); });
                    pNext.addEventListener('click', function(e) { e.preventDefault(); updatePromo(1); });
                }
            }
        }

        // 2. FOOTER & FAQ COLLAPSIBLES / ACCORDIONS & COUNTRY SELECTOR
        function initAccordions() {
            var summaryBtns = document.querySelectorAll('.swan-collapsible-summary-button, [class*="collapsible-summary"]');
            summaryBtns.forEach(function(btn) {
                btn.style.cursor = 'pointer';
                btn.addEventListener('click', function(e) {
                    e.preventDefault();
                    var parent = btn.closest('.swan-collapsible') || btn.parentElement;
                    var content = parent ? parent.querySelector('.swan-collapsible-content, .swan-collapsible-details, [class*="collapsible-details"], ul') : null;
                    if (content) {
                        var isOpen = content.classList.contains('swan-collapsible-content-open') || (getComputedStyle(content).display !== 'none' && content.style.display !== 'none');
                        if (isOpen) {
                            content.classList.remove('swan-collapsible-content-open');
                            content.style.display = 'none';
                            btn.setAttribute('aria-expanded', 'false');
                        } else {
                            content.classList.add('swan-collapsible-content-open');
                            content.style.display = 'block';
                            btn.setAttribute('aria-expanded', 'true');
                        }
                    }
                });
            });

            // Sticky Anchor Bar smooth scroll
            document.querySelectorAll('.swan-anchor-bar-list a[href^="#"]').forEach(function(link) {
                link.addEventListener('click', function(e) {
                    var tid = link.getAttribute('href').slice(1);
                    var target = document.getElementById(tid);
                    if (target) {
                        e.preventDefault();
                        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
                    }
                });
            });

            var countryBtns = document.querySelectorAll('button[aria-label*="Current country" i]');
            countryBtns.forEach(function(btn) {
                btn.style.cursor = 'pointer';
                btn.addEventListener('click', function(e) {
                    e.preventDefault();
                    openInfoModal('SS Print Media — India Service & Delivery',
                        '<p><strong>Region:</strong> India (Currency: INR &#8377;)</p>' +
                        '<p>SS Print Media delivers custom printed visiting cards, corporate apparel, stationery, banners, stamps, and gift kits across all major cities and pin codes in India.</p>' +
                        '<p><strong>Customer Support:</strong> ' + PHONE_DISPLAY + '</p>');
                });
            });
        }

        // 3. SEARCH INPUT, SUBMIT, CLEAR & MOBILE HEADER CONTROLS
        function initSearchAndMobile() {
            var searchInput = document.querySelector('input[type="search"], input[name="search"], .swan-search-input-field');
            var searchBtn = document.querySelector('.swan-search-input-submit, button[aria-label="Search"]');
            var clearBtn = document.querySelector('.swan-search-input-clear, button[aria-label="Clear search"]');
            var openSearchBtn = document.querySelector('button[aria-label="Open search"]');
            var closeSearchBtn = document.querySelector('button[aria-label="Close search"]');

            function executeSearch(query) {
                query = (query || '').toLowerCase().trim();
                if (!query) {
                    openInfoModal('Search SS Print Media', '<p>Type a product name such as <strong>Visiting Cards</strong>, <strong>Calendars</strong>, <strong>T-Shirts</strong>, <strong>Mugs</strong>, <strong>Pens</strong>, <strong>Stamps</strong>, or <strong>Packaging</strong> to browse directly.</p>');
                    return;
                }
                if (query.includes('offer') || query.includes('deal') || query.includes('discount')) {
                    window.location.href = PREFIX + 'offers.html';
                } else if (query.includes('card') || query.includes('visiting') || query.includes('business')) {
                    window.location.href = PREFIX + 'business-cards.html';
                } else if (query.includes('calendar') || query.includes('diary') || query.includes('notebook')) {
                    window.location.href = PREFIX + 'calendars-notebooks-and-diaries.html';
                } else if (query.includes('stamp') || query.includes('ink')) {
                    window.location.href = PREFIX + 'stamps.html';
                } else if (query.includes('shirt') || query.includes('hoodie') || query.includes('jacket') || query.includes('cloth') || query.includes('bag') || query.includes('cap') || query.includes('polo') || query.includes('winter')) {
                    window.location.href = PREFIX + 'clothing-bags.html';
                } else if (query.includes('mug') || query.includes('bottle') || query.includes('photo') || query.includes('gift') || query.includes('drinkware') || query.includes('album') || query.includes('coaster')) {
                    window.location.href = PREFIX + 'photo-gifts.html';
                } else if (query.includes('pen')) {
                    window.location.href = PREFIX + 'pens.html';
                } else if (query.includes('sign') || query.includes('poster') || query.includes('banner') || query.includes('standee') || query.includes('flyer') || query.includes('brochure')) {
                    window.location.href = PREFIX + 'signs-posters.html';
                } else if (query.includes('label') || query.includes('sticker') || query.includes('box') || query.includes('package') || query.includes('tape') || query.includes('tag')) {
                    window.location.href = PREFIX + 'packaging-materials.html';
                } else if (query.includes('stationery') || query.includes('letterhead') || query.includes('folder') || query.includes('bill') || query.includes('envelope') || query.includes('lanyard')) {
                    window.location.href = PREFIX + 'stationery.html';
                } else {
                    window.location.href = PREFIX + 'offers.html';
                }
            }

            if (searchBtn && searchInput) {
                searchBtn.style.cursor = 'pointer';
                searchBtn.addEventListener('click', function(e) {
                    e.preventDefault();
                    executeSearch(searchInput.value);
                });
            }
            if (searchInput) {
                searchInput.addEventListener('keydown', function(e) {
                    if (e.key === 'Enter') {
                        e.preventDefault();
                        executeSearch(searchInput.value);
                    }
                });
            }
            if (clearBtn && searchInput) {
                clearBtn.style.cursor = 'pointer';
                clearBtn.addEventListener('click', function(e) {
                    e.preventDefault();
                    searchInput.value = '';
                    searchInput.focus();
                });
            }
            if (openSearchBtn && searchInput) {
                openSearchBtn.addEventListener('click', function(e) {
                    e.preventDefault();
                    searchInput.scrollIntoView({ behavior: 'smooth', block: 'center' });
                    searchInput.focus();
                });
            }
            if (closeSearchBtn && searchInput) {
                closeSearchBtn.addEventListener('click', function(e) {
                    e.preventDefault();
                    searchInput.blur();
                });
            }

            // Ensure responsive + 3D cursor CSS is linked
            if (!document.getElementById('ss-responsive-css')) {
                var rlink = document.createElement('link');
                rlink.id = 'ss-responsive-css';
                rlink.rel = 'stylesheet';
                rlink.href = PREFIX + 'assets/css/ss-responsive.css?v=3';
                document.head.appendChild(rlink);
            }

            // Mobile Hamburger Slide-Out Drawer
            var openMenuBtn = document.querySelector('button[aria-label="Open menu"]');
            if (openMenuBtn) {
                openMenuBtn.style.cursor = 'pointer';
                openMenuBtn.addEventListener('click', function(e) {
                    e.preventDefault();
                    var backdrop = document.getElementById('ss-mobile-drawer-backdrop');
                    if (!backdrop) {
                        backdrop = document.createElement('div');
                        backdrop.id = 'ss-mobile-drawer-backdrop';
                        backdrop.innerHTML =
                            '<div id="ss-mobile-drawer" role="dialog" aria-label="Mobile Navigation Menu">' +
                            '  <div class="ss-drawer-head">' +
                            '    <img src="' + PREFIX + 'assets/images/ss-print-media-logo.png" alt="SS Print Media">' +
                            '    <button type="button" class="ss-drawer-close" aria-label="Close mobile menu">&times;</button>' +
                            '  </div>' +
                            '  <div class="ss-drawer-links">' +
                            '    <a href="' + PREFIX + 'index.html"><span>Home</span><span>&rsaquo;</span></a>' +
                            '    <a href="' + PREFIX + 'offers.html" style="color:#b80c34;"><span>Special Offers &amp; Combos</span><span>&rsaquo;</span></a>' +
                            '    <a href="' + PREFIX + 'calendars-notebooks-and-diaries.html"><span>Calendars, Notebooks &amp; Diaries</span><span>&rsaquo;</span></a>' +
                            '    <a href="' + PREFIX + 'business-cards.html"><span>Visiting Cards</span><span>&rsaquo;</span></a>' +
                            '    <a href="' + PREFIX + 'stationery.html"><span>Stationery, Letterheads &amp; Notebooks</span><span>&rsaquo;</span></a>' +
                            '    <a href="' + PREFIX + 'stamps.html"><span>Stamps and Ink</span><span>&rsaquo;</span></a>' +
                            '    <a href="' + PREFIX + 'signs-posters.html"><span>Signs, Posters &amp; Marketing</span><span>&rsaquo;</span></a>' +
                            '    <a href="' + PREFIX + 'packaging-materials.html"><span>Labels, Stickers &amp; Packaging</span><span>&rsaquo;</span></a>' +
                            '    <a href="' + PREFIX + 'clothing-bags.html"><span>Clothing, Caps &amp; Bags</span><span>&rsaquo;</span></a>' +
                            '    <a href="' + PREFIX + 'photo-gifts.html"><span>Mugs, Albums &amp; Gifts</span><span>&rsaquo;</span></a>' +
                            '    <a href="' + PREFIX + 'pens.html"><span>Pens</span><span>&rsaquo;</span></a>' +
                            '    <a href="' + PREFIX + 'design-services.html"><span>Design Studio &amp; Reorders</span><span>&rsaquo;</span></a>' +
                            '    <a href="' + PREFIX + 'favourites.html"><span>My Favourites</span><span>&rsaquo;</span></a>' +
                            '  </div>' +
                            '  <div class="ss-drawer-foot">' +
                            '    <a href="tel:' + PHONE_RAW + '" style="text-align:center;background:#b80c34;color:#fff;padding:10px;border-radius:10px;text-decoration:none;font-weight:700;font-size:13.5px;">Call ' + PHONE_DISPLAY + '</a>' +
                            '    <a href="' + WA_BASE + '" target="_blank" rel="noopener noreferrer" style="text-align:center;background:#25D366;color:#fff;padding:10px;border-radius:10px;text-decoration:none;font-weight:700;font-size:13.5px;">WhatsApp Us</a>' +
                            '  </div>' +
                            '</div>';
                        document.body.appendChild(backdrop);
                        backdrop.querySelector('.ss-drawer-close').addEventListener('click', function() {
                            backdrop.classList.remove('ss-open');
                        });
                        backdrop.addEventListener('click', function(ev) {
                            if (ev.target === backdrop) backdrop.classList.remove('ss-open');
                        });
                    }
                    backdrop.classList.add('ss-open');
                });
            }
        }

        // 4. SHARED MODALS (PRODUCT QUICK-VIEW & INFO/FAVOURITES MODALS)
        function ensureModalStyles() {
            if (document.getElementById('ss-modals-css')) return;
            var st = document.createElement('style');
            st.id = 'ss-modals-css';
            st.textContent =
                '.ss-modal-backdrop{position:fixed;inset:0;background:rgba(15,23,42,0.62);z-index:9999998;display:none;align-items:center;justify-content:center;padding:16px;backdrop-filter:blur(3px);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;}' +
                '.ss-modal-backdrop.ss-open{display:flex;}' +
                '.ss-modal-card{background:#fff;border-radius:16px;max-width:640px;width:100%;max-height:90vh;overflow-y:auto;box-shadow:0 24px 64px rgba(0,0,0,0.32);border:1px solid #e5e7eb;position:relative;color:#111827;}' +
                '.ss-modal-head{display:flex;align-items:center;justify-content:space-between;padding:16px 20px;border-bottom:1px solid #e5e7eb;background:#f8fafc;position:sticky;top:0;z-index:2;}' +
                '.ss-modal-head-brand{display:flex;align-items:center;gap:10px;font-weight:700;font-size:16px;color:#111827;}' +
                '.ss-modal-head-brand img{width:28px;height:28px;object-fit:contain;}' +
                '.ss-modal-x{background:#e5e7eb;border:none;width:32px;height:32px;border-radius:50%;font-size:20px;line-height:1;cursor:pointer;color:#111827;display:inline-flex;align-items:center;justify-content:center;}' +
                '.ss-modal-x:hover{background:#d1d5db;}' +
                '.ss-modal-body{padding:20px;line-height:1.55;font-size:14px;color:#374151;}' +
                '.ss-modal-body p{margin:0 0 10px 0;}' +
                '.ss-prod-grid{display:grid;grid-template-columns:220px 1fr;gap:20px;align-items:start;}' +
                '@media (max-width:600px){.ss-prod-grid{grid-template-columns:1fr;}}' +
                '.ss-prod-img{width:100%;height:200px;object-fit:contain;border-radius:12px;background:#f9fafb;border:1px solid #e5e7eb;padding:8px;}' +
                '.ss-prod-price{font-size:20px;font-weight:800;color:#b80c34;margin:6px 0 4px;}' +
                '.ss-prod-unit{font-size:12.5px;color:#6b7280;margin-bottom:12px;}' +
                '.ss-prod-specs{background:#f8fafc;border:1px solid #e2e8f0;border-radius:10px;padding:10px 12px;margin:10px 0 14px;font-size:12.5px;}' +
                '.ss-prod-specs li{margin:4px 0;}' +
                '.ss-qty-row{display:flex;align-items:center;gap:10px;margin:10px 0 16px;}' +
                '.ss-qty-select{padding:8px 12px;border:1px solid #d1d5db;border-radius:8px;font-size:13.5px;font-weight:600;background:#fff;}' +
                '.ss-btn-row{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px;}' +
                '.ss-btn-call{display:inline-flex;align-items:center;gap:8px;padding:11px 16px;border-radius:10px;background:#b80c34;color:#fff !important;font-weight:700;font-size:13.5px;text-decoration:none !important;border:none;cursor:pointer;}' +
                '.ss-btn-call:hover{background:#9a092b;}' +
                '.ss-btn-wa{display:inline-flex;align-items:center;gap:8px;padding:11px 16px;border-radius:10px;background:#25D366;color:#fff !important;font-weight:700;font-size:13.5px;text-decoration:none !important;border:none;cursor:pointer;}' +
                '.ss-btn-wa:hover{background:#1ebe5d;}' +
                '.ss-btn-sec{display:inline-flex;align-items:center;gap:6px;padding:10px 14px;border-radius:10px;background:#f3f4f6;color:#111827 !important;font-weight:600;font-size:13px;text-decoration:none !important;border:1px solid #d1d5db;cursor:pointer;}' +
                '.ss-btn-sec:hover{background:#e5e7eb;}' +
                '.ss-modal-cat-link{display:block;padding:10px 12px;border-radius:8px;background:#f8fafc;border:1px solid #e2e8f0;color:#111827 !important;text-decoration:none !important;font-weight:600;font-size:13px;}' +
                '.ss-modal-cat-link:hover{border-color:#b80c34;background:#fff1f2;}';
            document.head.appendChild(st);
        }

        function getFavourites() {
            try { return JSON.parse(localStorage.getItem('ss_favourites') || '[]'); } catch (e) { return []; }
        }
        function saveFavourites(list) {
            try { localStorage.setItem('ss_favourites', JSON.stringify(list)); } catch (e) {}
        }

        function openInfoModal(title, htmlBody) {
            ensureModalStyles();
            var backdrop = document.getElementById('ss-info-modal');
            if (!backdrop) {
                backdrop = document.createElement('div');
                backdrop.id = 'ss-info-modal';
                backdrop.className = 'ss-modal-backdrop';
                backdrop.innerHTML =
                    '<div class="ss-modal-card" role="dialog" aria-modal="true">' +
                    '  <div class="ss-modal-head">' +
                    '    <div class="ss-modal-head-brand"><img src="assets/images/ss-print-media-icon.png" alt="SS Print Media"><span id="ss-info-title"></span></div>' +
                    '    <button type="button" class="ss-modal-x" id="ss-info-close" aria-label="Close modal">&times;</button>' +
                    '  </div>' +
                    '  <div class="ss-modal-body" id="ss-info-body"></div>' +
                    '</div>';
                document.body.appendChild(backdrop);
                backdrop.querySelector('#ss-info-close').addEventListener('click', function() { backdrop.classList.remove('ss-open'); });
                backdrop.addEventListener('click', function(e) { if (e.target === backdrop) backdrop.classList.remove('ss-open'); });
            }
            backdrop.querySelector('#ss-info-title').textContent = title;
            backdrop.querySelector('#ss-info-body').innerHTML = htmlBody +
                '<div class="ss-btn-row" style="margin-top:16px;padding-top:14px;border-top:1px solid #e5e7eb;">' +
                '  <a href="tel:' + PHONE_RAW + '" class="ss-btn-call">Call ' + PHONE_DISPLAY + '</a>' +
                '  <a href="' + WA_BASE + '" target="_blank" rel="noopener noreferrer" class="ss-btn-wa">WhatsApp Us</a>' +
                '</div>';
            backdrop.classList.add('ss-open');
        }

        function openProductModal(data) {
            ensureModalStyles();
            var backdrop = document.getElementById('ss-product-modal');
            if (!backdrop) {
                backdrop = document.createElement('div');
                backdrop.id = 'ss-product-modal';
                backdrop.className = 'ss-modal-backdrop';
                backdrop.innerHTML =
                    '<div class="ss-modal-card" role="dialog" aria-modal="true">' +
                    '  <div class="ss-modal-head">' +
                    '    <div class="ss-modal-head-brand"><img src="assets/images/ss-print-media-icon.png" alt="SS Print Media"><span>SS Print Media &mdash; Product Details</span></div>' +
                    '    <button type="button" class="ss-modal-x" id="ss-prod-close" aria-label="Close product modal">&times;</button>' +
                    '  </div>' +
                    '  <div class="ss-modal-body" id="ss-prod-body"></div>' +
                    '</div>';
                document.body.appendChild(backdrop);
                backdrop.querySelector('#ss-prod-close').addEventListener('click', function() { backdrop.classList.remove('ss-open'); });
                backdrop.addEventListener('click', function(e) { if (e.target === backdrop) backdrop.classList.remove('ss-open'); });
            }

            var imgSrc = data.img || 'assets/images/ss-print-media-logo.png';
            var title = data.title || 'Custom Print Product';
            var priceText = data.price || 'From ₹250.00';
            var unitText = data.unit || 'Custom printing & bulk rates available';
            var waMsg = encodeURIComponent('Hi SS Print Media, I would like to order / get a quote for: ' + title + ' (' + priceText + ')');

            var favs = getFavourites();
            var isFav = favs.some(function(f) { return f.title === title; });

            var bodyHtml =
                '<div class="ss-prod-grid">' +
                '  <img src="' + imgSrc + '" alt="' + title.replace(/"/g, '') + '" class="ss-prod-img">' +
                '  <div>' +
                '    <h3 style="margin:0;font-size:19px;font-weight:800;color:#111827;">' + title + '</h3>' +
                '    <div class="ss-prod-price">' + priceText + '</div>' +
                '    <div class="ss-prod-unit">' + unitText + '</div>' +
                '    <ul class="ss-prod-specs" style="padding-left:18px;">' +
                '      <li>High-definition CMYK &amp; specialty print finish by SS Print Media</li>' +
                '      <li>Custom logo, artwork &amp; layout support included</li>' +
                '      <li>Bulk corporate pricing &amp; pan-India fast dispatch</li>' +
                '    </ul>' +
                '    <div class="ss-qty-row">' +
                '      <label for="ss-qty-select" style="font-weight:700;font-size:13px;">Quantity / Pack:</label>' +
                '      <select id="ss-qty-select" class="ss-qty-select">' +
                '        <option value="Standard Pack">Standard Starter Pack</option>' +
                '        <option value="100 Units">100 Units</option>' +
                '        <option value="250 Units">250 Units (Popular)</option>' +
                '        <option value="500 Units">500 Units (Best Value)</option>' +
                '        <option value="1000+ Bulk">1000+ Bulk Corporate Order</option>' +
                '      </select>' +
                '    </div>' +
                '    <div class="ss-btn-row">' +
                '      <a href="tel:' + PHONE_RAW + '" class="ss-btn-call">Call ' + PHONE_DISPLAY + '</a>' +
                '      <a id="ss-prod-wa-btn" href="' + WA_BASE + '?text=' + waMsg + '" target="_blank" rel="noopener noreferrer" class="ss-btn-wa">Order on WhatsApp</a>' +
                '      <button type="button" id="ss-prod-fav-btn" class="ss-btn-sec">' + (isFav ? '&#9829; Saved' : '&#9825; Save to Favourites') + '</button>' +
                (data.categoryHref ? '<a href="' + data.categoryHref + '" class="ss-btn-sec">Browse Category</a>' : '') +
                '    </div>' +
                '  </div>' +
                '</div>';

            backdrop.querySelector('#ss-prod-body').innerHTML = bodyHtml;

            var qtySel = backdrop.querySelector('#ss-qty-select');
            var waBtn = backdrop.querySelector('#ss-prod-wa-btn');
            qtySel.addEventListener('change', function() {
                var msg = encodeURIComponent('Hi SS Print Media, I want a quote for ' + title + ' (' + priceText + ') - Quantity: ' + qtySel.value);
                waBtn.href = WA_BASE + '?text=' + msg;
            });

            var favBtn = backdrop.querySelector('#ss-prod-fav-btn');
            favBtn.addEventListener('click', function() {
                var list = getFavourites();
                var idx = list.findIndex(function(f) { return f.title === title; });
                if (idx >= 0) {
                    list.splice(idx, 1);
                    favBtn.innerHTML = '&#9825; Save to Favourites';
                } else {
                    list.push({ title: title, price: priceText, img: imgSrc });
                    favBtn.innerHTML = '&#9829; Saved';
                }
                saveFavourites(list);
            });

            backdrop.classList.add('ss-open');
        }

        // 5. INFO MODAL DIRECTORY & GLOBAL CLICK HANDLER (ZERO DEAD CLICKS, ZERO EXTERNAL REDIRECTS)
        var infoPages = {
            'contact': {
                title: 'Contact SS Print Media',
                body: '<p><strong>Phone / Helpline:</strong> <a href="tel:' + PHONE_RAW + '" style="color:#b80c34;font-weight:700;">' + PHONE_DISPLAY + '</a></p>' +
                      '<p><strong>WhatsApp Desk:</strong> <a href="' + WA_BASE + '" target="_blank" rel="noopener noreferrer" style="color:#15803d;font-weight:700;">Chat on WhatsApp (' + PHONE_DISPLAY + ')</a></p>' +
                      '<p><strong>Hours:</strong> Monday &ndash; Saturday, 9:30 AM &ndash; 8:00 PM IST</p>' +
                      '<p>Reach out for visiting cards, banners, corporate gifts, winterwear, stationery, and rush printing orders.</p>'
            },
            'bulk': {
                title: 'Bulk Corporate Order Inquiry',
                body: '<p>Ordering custom prints for an event, office, or brand campaign? SS Print Media provides volume discounts and dedicated account support for bulk quantities.</p>' +
                      '<p><strong>Popular Bulk Packs:</strong> 1000+ Visiting Cards, Branded Polos &amp; Hoodies, Employee Welcome Kits, Diaries, Calendars, and Custom Packaging Boxes.</p>' +
                      '<p>Call or WhatsApp <strong>' + PHONE_DISPLAY + '</strong> with your quantity for an instant custom quote.</p>'
            },
            'returns': {
                title: 'SS Print Media Satisfaction & Replacement Guarantee',
                body: '<p>We stand behind every print we deliver. If there is any printing defect, colour mismatch, or transit damage on your order, SS Print Media offers a fast <strong>Free Replacement or Full Resolution</strong>.</p>' +
                      '<p>Simply share your order photo via WhatsApp at <strong>' + PHONE_DISPLAY + '</strong> within 7 days of delivery.</p>'
            },
            'shipping': {
                title: 'Pan-India Shipping & Delivery',
                body: '<p>SS Print Media ships across India with fast standard and express courier options.</p>' +
                      '<p>Most visiting cards, stamps, and stationery items dispatch within 24&ndash;48 hours of artwork approval.</p>'
            },
            'design': {
                title: 'SS Print Media Design & Logo Studio',
                body: '<p>Need help creating a brand logo or setting up print-ready artwork for cards, flyers, banners, or packaging? Our in-house designers prepare clean CMYK print proofs for you.</p>' +
                      '<p>Call or WhatsApp <strong>' + PHONE_DISPLAY + '</strong> to share your ideas or existing files.</p>'
            },
            'privacy': {
                title: 'SS Print Media Privacy & Cookie Policy',
                body: '<p>SS Print Media respects your privacy. Artwork files, logos, and contact details shared for print quotations or orders are used strictly for production and delivery communication and are never sold to third parties.</p>'
            },
            'terms': {
                title: 'Terms & Conditions — SS Print Media',
                body: '<p>All custom print orders begin production upon artwork confirmation. Displayed starting prices exclude applicable GST and express shipping charges unless stated otherwise.</p>'
            },
            'about': {
                title: 'About SS Print Media',
                body: '<p><strong>SS Print Media</strong> is your one-stop custom printing partner for Visiting Cards, Corporate Apparel, Calendars, Diaries, Packaging, Stamps, Signage, Pens, and Personalised Gifts.</p>' +
                      '<p>Connect directly with our team at <strong>' + PHONE_DISPLAY + '</strong> for personal or business orders.</p>'
            },
            'social': {
                title: 'Connect with SS Print Media',
                body: '<p>Follow and message <strong>SS Print Media</strong> for daily design inspiration, corporate print showcases, and seasonal offers.</p>' +
                      '<p>For fastest response on quotes and artwork proofs, message us directly on WhatsApp or call <strong>' + PHONE_DISPLAY + '</strong>.</p>'
            }
        };

        function handleFavouritesModal() {
            var favs = getFavourites();
            if (!favs.length) {
                openInfoModal('My Saved Favourites', '<p>You haven\'t saved any products yet.</p><p>Click any product card across the site and press <strong>Save to Favourites</strong> to bookmark items for quick reordering or quotes.</p>');
                return;
            }
            var html = '<div style="display:flex;flex-direction:column;gap:10px;">';
            favs.forEach(function(item) {
                html += '<div style="display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px;border:1px solid #e5e7eb;border-radius:10px;background:#f9fafb;">' +
                        '  <div style="display:flex;align-items:center;gap:10px;">' +
                        '    <img src="' + item.img + '" alt="" style="width:44px;height:44px;object-fit:contain;border-radius:6px;background:#fff;border:1px solid #e5e7eb;">' +
                        '    <div><div style="font-weight:700;color:#111827;">' + item.title + '</div><div style="font-size:12px;color:#b80c34;font-weight:700;">' + item.price + '</div></div>' +
                        '  </div>' +
                        '  <a href="' + WA_BASE + '?text=' + encodeURIComponent('Hi SS Print Media, quote for saved item: ' + item.title) + '" target="_blank" rel="noopener noreferrer" class="ss-btn-wa" style="padding:7px 12px;font-size:12px;">Enquire</a>' +
                        '</div>';
            });
            html += '</div>';
            openInfoModal('My Saved Favourites (' + favs.length + ')', html);
        }

        function initGlobalLinkHandler() {
            if (document.body.dataset.ssRouterBound === '1') return;
            document.body.dataset.ssRouterBound = '1';

            var routeMap = [
                { pattern: /\/offer\b|deals/i, target: 'offers.html' },
                { pattern: /business-cards/i, target: 'business-cards.html' },
                { pattern: /calendars-notebooks/i, target: 'calendars-notebooks-and-diaries.html' },
                { pattern: /stationery\/stamps|rubber-stamps|stamps/i, target: 'stamps.html' },
                { pattern: /stationery/i, target: 'stationery.html' },
                { pattern: /signs-posters|flyers|brochures|banners|standees/i, target: 'signs-posters.html' },
                { pattern: /packaging-materials|labels-stickers|paper-bags|hang-tags/i, target: 'packaging-materials.html' },
                { pattern: /clothing-bags|winterwear|t-shirts|polos|jackets|hoodies/i, target: 'clothing-bags.html' },
                { pattern: /photo-gifts|mugs|drinkware|coasters|calendars/i, target: 'photo-gifts.html' },
                { pattern: /pens/i, target: 'pens.html' }
            ];

            document.body.addEventListener('click', function(e) {
                var a = e.target.closest('a');
                if (!a) return;

                var href = a.getAttribute('href') || '';
                var modalType = a.getAttribute('data-ss-modal') || '';
                var textLower = (a.getAttribute('aria-label') || a.textContent || '').toLowerCase();

                // Always allow tel: and SS Print Media WhatsApp links
                if (href.startsWith('tel:') || href.indexOf('wa.me/919873483250') !== -1) {
                    return;
                }

                // Handle explicit local modals (footer, utility, social)
                if (modalType) {
                    e.preventDefault();
                    if (modalType === 'favourites') {
                        handleFavouritesModal();
                    } else if (infoPages[modalType]) {
                        openInfoModal(infoPages[modalType].title, infoPages[modalType].body);
                    }
                    return;
                }

                // Allow all valid local .html files directly (category, product, and footer pages)
                if (href && /^(?:\.\.\/|products\/)?[a-z0-9\-_]+\.html$/i.test(href)) {
                    return;
                }

                // Block ANY leftover external URLs (never redirect outside SS Print Media!)
                if (href.startsWith('http') || href.startsWith('//') || href.startsWith('/')) {
                    e.preventDefault();
                    for (var i = 0; i < routeMap.length; i++) {
                        if (routeMap[i].pattern.test(href)) {
                            window.location.href = PREFIX + routeMap[i].target;
                            return;
                        }
                    }
                    if (href === '/' || href.endsWith('vistaprint.in') || href.endsWith('vistaprint.in/')) {
                        window.location.href = PREFIX + 'index.html';
                    } else {
                        window.location.href = PREFIX + 'contact-us.html';
                    }
                    return;
                }

                // Handle javascript:void(0) or # anchors gracefully
                if (!href || href === '#' || href.startsWith('javascript:')) {
                    e.preventDefault();
                    if (textLower.includes('fav')) {
                        handleFavouritesModal();
                    } else if (textLower.includes('project') || textLower.includes('design') || textLower.includes('logo') || textLower.includes('reorder')) {
                        openInfoModal(infoPages.design.title, infoPages.design.body);
                    } else if (textLower.includes('bulk')) {
                        openInfoModal(infoPages.bulk.title, infoPages.bulk.body);
                    } else if (textLower.includes('contact')) {
                        openInfoModal(infoPages.contact.title, infoPages.contact.body);
                    } else if (textLower.includes('return') || textLower.includes('refund') || textLower.includes('replacement')) {
                        openInfoModal(infoPages.returns.title, infoPages.returns.body);
                    } else if (textLower.includes('ship')) {
                        openInfoModal(infoPages.shipping.title, infoPages.shipping.body);
                    } else if (textLower.includes('privacy') || textLower.includes('cookie')) {
                        openInfoModal(infoPages.privacy.title, infoPages.privacy.body);
                    } else if (textLower.includes('term')) {
                        openInfoModal(infoPages.terms.title, infoPages.terms.body);
                    } else if (textLower.includes('offer') || textLower.includes('shop now') || textLower.includes('new launch')) {
                        window.location.href = 'offers.html';
                    } else {
                        openInfoModal(infoPages.about.title, infoPages.about.body);
                    }
                }
            }, true);

            // Escape closes all modals
            document.addEventListener('keydown', function(e) {
                if (e.key === 'Escape') {
                    var m1 = document.getElementById('ss-info-modal');
                    var m2 = document.getElementById('ss-product-modal');
                    if (m1) m1.classList.remove('ss-open');
                    if (m2) m2.classList.remove('ss-open');
                }
            });
        }

        // 6. FLOATING BOTTOM-RIGHT CONTACT POPUP (CALL & WHATSAPP)
        function initContactPopup() {
            var widget = document.getElementById('ss-contact-widget');
            if (!widget) return;
            if (widget.dataset.ssBound === '1') return;
            widget.dataset.ssBound = '1';

            var fab = document.getElementById('ss-contact-fab');
            var popup = document.getElementById('ss-contact-popup');
            var closeBtn = document.getElementById('ss-contact-close');
            if (!fab || !popup || !closeBtn) return;

            function setOpen(open) {
                if (open) {
                    popup.classList.add('ss-open');
                    popup.setAttribute('aria-hidden', 'false');
                    fab.setAttribute('aria-expanded', 'true');
                } else {
                    popup.classList.remove('ss-open');
                    popup.setAttribute('aria-hidden', 'true');
                    fab.setAttribute('aria-expanded', 'false');
                }
            }

            fab.addEventListener('click', function(e) {
                e.preventDefault();
                e.stopPropagation();
                setOpen(!popup.classList.contains('ss-open'));
            });

            closeBtn.addEventListener('click', function(e) {
                e.preventDefault();
                e.stopPropagation();
                setOpen(false);
            });

            document.addEventListener('click', function(e) {
                if (!widget.contains(e.target) && popup.classList.contains('ss-open')) {
                    setOpen(false);
                }
            });

            document.addEventListener('keydown', function(e) {
                if (e.key === 'Escape' && popup.classList.contains('ss-open')) {
                    setOpen(false);
                }
            });
        }

        // 7. 3D GLASS BUBBLE + PRECISION DOT CURSOR FOLLOWER
        function init3DCursor() {
            if (window.matchMedia && window.matchMedia('(pointer: coarse)').matches) return;
            if (document.getElementById('ss-cursor-bubble')) return;

            var bubble = document.createElement('div');
            bubble.id = 'ss-cursor-bubble';
            bubble.setAttribute('aria-hidden', 'true');

            var dot = document.createElement('div');
            dot.id = 'ss-cursor-dot';
            dot.setAttribute('aria-hidden', 'true');

            document.body.appendChild(bubble);
            document.body.appendChild(dot);

            var mouseX = window.innerWidth / 2;
            var mouseY = window.innerHeight / 2;
            var bubbleX = mouseX;
            var bubbleY = mouseY;
            var visible = false;

            document.addEventListener('mousemove', function(e) {
                mouseX = e.clientX;
                mouseY = e.clientY;
                if (!visible) {
                    bubbleX = mouseX;
                    bubbleY = mouseY;
                    visible = true;
                    bubble.style.opacity = '1';
                    dot.style.opacity = '1';
                }
                dot.style.transform = 'translate3d(' + mouseX + 'px, ' + mouseY + 'px, 0)';

                var overInteractive = e.target && e.target.closest && e.target.closest('a, button, select, input, textarea, [role="button"], .swan-standard-tile');
                if (overInteractive) {
                    bubble.classList.add('ss-hover');
                } else {
                    bubble.classList.remove('ss-hover');
                }
            }, { passive: true });

            document.addEventListener('mousedown', function() {
                bubble.classList.add('ss-down');
            });
            document.addEventListener('mouseup', function() {
                bubble.classList.remove('ss-down');
            });
            document.addEventListener('mouseleave', function() {
                visible = false;
                bubble.style.opacity = '0';
                dot.style.opacity = '0';
            });
            document.addEventListener('touchstart', function() {
                visible = false;
                bubble.style.opacity = '0';
                dot.style.opacity = '0';
            }, { passive: true });

            function animateBubble() {
                var dx = mouseX - bubbleX;
                var dy = mouseY - bubbleY;
                bubbleX += dx * 0.16;
                bubbleY += dy * 0.16;

                // Subtle 3D tilt & directional stretch based on cursor velocity
                var rotY = Math.max(-22, Math.min(22, dx * 0.45));
                var rotX = Math.max(-22, Math.min(22, -dy * 0.45));
                var speed = Math.min(0.22, Math.hypot(dx, dy) * 0.0025);
                var sx = 1 + speed;
                var sy = 1 - speed * 0.45;

                bubble.style.transform =
                    'translate3d(' + bubbleX.toFixed(2) + 'px, ' + bubbleY.toFixed(2) + 'px, 0) ' +
                    'perspective(180px) rotateX(' + rotX.toFixed(1) + 'deg) rotateY(' + rotY.toFixed(1) + 'deg) ' +
                    'scale(' + sx.toFixed(3) + ', ' + sy.toFixed(3) + ')';

                requestAnimationFrame(animateBubble);
            }
            requestAnimationFrame(animateBubble);
        }

        initCarousels();
        initAccordions();
        initSearchAndMobile();
        initGlobalLinkHandler();
        initContactPopup();
        init3DCursor();
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initInteractiveSite);
    } else {
        initInteractiveSite();
    }
})();
