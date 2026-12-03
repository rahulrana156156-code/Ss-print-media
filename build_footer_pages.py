import os
from bs4 import BeautifulSoup

PHONE_DISPLAY = '+91 98734 83250'
PHONE_RAW = '+919873483250'
WA_URL = 'https://wa.me/919873483250'

with open('offers.html', 'r', encoding='utf-8') as f:
    BASE_HTML = f.read()

def render_info_page(filename, page_title, breadcrumb_label, badge, hero_title, hero_desc, body_html):
    soup = BeautifulSoup(BASE_HTML, 'html.parser')
    if soup.title:
        soup.title.string = f'{page_title} | SS Print Media'

    bc = soup.find(id='ovPLqIaFdS2Gpx')
    if bc:
        bc.clear()
        bc.append(BeautifulSoup(
            '<div class="swan swan-bounded-content swan-mt-4 swan-mb-2">'
            '<nav aria-label="breadcrumbs" class="swan-breadcrumbs">'
            '<ol class="swan-list swan-list-skin-minimal" style="display:flex;gap:8px;list-style:none;padding:0;margin:0;font-size:13px;">'
            '<li><a href="index.html" class="swan-link">Home</a></li>'
            '<li><span>/</span></li>'
            f'<li><strong>{breadcrumb_label}</strong></li>'
            '</ol></nav></div>',
            'html.parser'
        ))

    container = soup.find(id='jt15zUFImaYr1d')
    if container:
        container.clear()
        full_content = f'''
        <div class="swan swan-bounded-content swan-py-6" style="max-width:1180px;margin:0 auto 48px;">
          <div style="background:linear-gradient(135deg,#0f172a 0%,#7f1d1d 100%);color:#fff;border-radius:16px;padding:34px 38px;margin-bottom:28px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:20px;">
            <div style="max-width:720px;">
              <span style="display:inline-block;background:#fef08a;color:#111827;font-size:11.5px;font-weight:800;padding:4px 10px;border-radius:9999px;margin-bottom:10px;text-transform:uppercase;">{badge}</span>
              <h1 style="font-size:30px;font-weight:800;margin:0 0 10px 0;color:#fff;line-height:1.2;">{hero_title}</h1>
              <p style="font-size:15px;color:#e5e7eb;margin:0;line-height:1.55;">{hero_desc}</p>
            </div>
            <div style="display:flex;gap:10px;flex-wrap:wrap;">
              <a href="tel:{PHONE_RAW}" style="background:#fff;color:#b80c34;font-weight:800;padding:11px 18px;border-radius:9999px;text-decoration:none;font-size:13.5px;">Call {PHONE_DISPLAY}</a>
              <a href="{WA_URL}" target="_blank" rel="noopener noreferrer" style="background:#25D366;color:#fff;font-weight:800;padding:11px 18px;border-radius:9999px;text-decoration:none;font-size:13.5px;">WhatsApp Us</a>
            </div>
          </div>
          {body_html}
        </div>
        '''
        container.append(BeautifulSoup(full_content, 'html.parser'))

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(str(soup))
    print(f'Generated {filename}')

CARD_STYLE = 'background:#fff;border:1px solid #e5e7eb;border-radius:14px;padding:24px;box-shadow:0 2px 10px rgba(0,0,0,0.03);'
GRID2 = 'display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px;margin-bottom:24px;'
GRID3 = 'display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px;margin-bottom:24px;'

pages = [
    (
        'contact-us.html',
        'Contact Us',
        'Contact Us',
        'SS Print Media Support',
        'Contact SS Print Media',
        'Need help choosing paper stocks, finalizing print artwork, or requesting a bulk business quote? Reach our print specialists directly by phone or WhatsApp.',
        f'''
        <div style="{GRID3}">
          <div style="{CARD_STYLE}">
            <h2 style="font-size:18px;font-weight:700;margin:0 0 8px;">Phone Helpline</h2>
            <p style="color:#4b5563;font-size:14px;margin:0 0 12px;">Speak directly with an SS Print Media production specialist for custom quotes and order updates.</p>
            <a href="tel:{PHONE_RAW}" style="color:#b80c34;font-weight:800;font-size:16px;text-decoration:none;">{PHONE_DISPLAY}</a>
          </div>
          <div style="{CARD_STYLE}">
            <h2 style="font-size:18px;font-weight:700;margin:0 0 8px;">WhatsApp Order Desk</h2>
            <p style="color:#4b5563;font-size:14px;margin:0 0 12px;">Share your logo, PDF artwork, or quantity requirement instantly on WhatsApp for quick pricing.</p>
            <a href="{WA_URL}" target="_blank" rel="noopener noreferrer" style="color:#15803d;font-weight:800;font-size:15px;text-decoration:none;">Chat on WhatsApp &rarr;</a>
          </div>
          <div style="{CARD_STYLE}">
            <h2 style="font-size:18px;font-weight:700;margin:0 0 8px;">Support Hours</h2>
            <p style="color:#4b5563;font-size:14px;margin:0;"><strong>Monday &ndash; Saturday:</strong> 9:30 AM &ndash; 8:00 PM IST<br/><strong>Pan-India Dispatch:</strong> Express &amp; Standard Courier Support</p>
          </div>
        </div>
        <div style="{CARD_STYLE}">
          <h2 style="font-size:20px;font-weight:700;margin:0 0 12px;">Send a Quick Print Inquiry</h2>
          <p style="color:#4b5563;font-size:14px;margin:0 0 16px;">Fill out your print details below to launch a pre-formatted WhatsApp inquiry straight to our team.</p>
          <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-bottom:14px;">
            <input id="ss-inq-name" type="text" placeholder="Your Name / Company Name" style="padding:11px 14px;border:1px solid #d1d5db;border-radius:10px;font-size:14px;">
            <input id="ss-inq-prod" type="text" placeholder="Product (e.g. Visiting Cards, Hoodies, Flyers)" style="padding:11px 14px;border:1px solid #d1d5db;border-radius:10px;font-size:14px;">
            <input id="ss-inq-qty" type="text" placeholder="Estimated Quantity (e.g. 500 units)" style="padding:11px 14px;border:1px solid #d1d5db;border-radius:10px;font-size:14px;">
          </div>
          <textarea id="ss-inq-notes" rows="3" placeholder="Mention paper finish, size, or delivery city..." style="width:100%;padding:11px 14px;border:1px solid #d1d5db;border-radius:10px;font-size:14px;margin-bottom:14px;box-sizing:border-box;"></textarea>
          <button type="button" id="ss-contact-submit" style="background:#b80c34;color:#fff;border:none;padding:12px 24px;border-radius:10px;font-weight:700;font-size:14px;cursor:pointer;">Send Inquiry on WhatsApp</button>
          <script>
          (function(){{
            var btn = document.getElementById('ss-contact-submit');
            if(btn){{
              btn.addEventListener('click', function(){{
                var n = document.getElementById('ss-inq-name').value || 'Customer';
                var p = document.getElementById('ss-inq-prod').value || 'Custom Printing';
                var q = document.getElementById('ss-inq-qty').value || 'TBD';
                var m = document.getElementById('ss-inq-notes').value || '';
                window.open('{WA_URL}?text=' + encodeURIComponent('Hi SS Print Media, Inquiry from ' + n + '\\nProduct: ' + p + '\\nQty: ' + q + '\\nDetails: ' + m), '_blank');
              }});
            }}
          }})();
          </script>
        </div>
        '''
    ),
    (
        'bulk-orders.html',
        'Bulk Order Inquiry',
        'Bulk Order Inquiry',
        'Corporate & Volume Print',
        'Bulk & Corporate Printing Solutions',
        'Unlock wholesale rates, dedicated artwork verification, and priority production for company launches, events, conferences, and onboarding kits.',
        f'''
        <div style="{GRID2}">
          <div style="{CARD_STYLE}">
            <h2 style="font-size:19px;font-weight:700;margin:0 0 12px;">Volume Pricing Benefits</h2>
            <ul style="padding-left:18px;color:#374151;line-height:1.75;margin:0;">
              <li><strong>Tiered Savings:</strong> Save 15%&ndash;35% on orders above 500 visiting cards, 50+ polos/hoodies, or 100+ diaries &amp; calendars.</li>
              <li><strong>Dedicated Account Lead:</strong> Single point of contact via <strong>{PHONE_DISPLAY}</strong> for multi-SKU corporate kits.</li>
              <li><strong>Pre-Press Proofing:</strong> Free digital artwork proof check before mass printing begins.</li>
              <li><strong>Multi-Location Split Dispatch:</strong> Ship portions of your print run directly to branch offices across India.</li>
            </ul>
          </div>
          <div style="{CARD_STYLE}">
            <h2 style="font-size:19px;font-weight:700;margin:0 0 12px;">Popular Corporate Bulk Packages</h2>
            <ul style="padding-left:18px;color:#374151;line-height:1.75;margin:0;">
              <li><strong>Employee Welcome Kit:</strong> Custom Diary + Engraved Pen + Stainless Bottle + Polo T-Shirt.</li>
              <li><strong>Trade Show &amp; Event Bundle:</strong> Roll-Up Standees + 1000 Flyers + Branded Lanyards &amp; ID Cards.</li>
              <li><strong>Retail Packaging Pack:</strong> Corrugated Mailer Boxes + Die-Cut Logo Stickers + Printed Paper Bags.</li>
              <li><strong>Office Stationery Suite:</strong> Visiting Cards + Letterheads + Envelopes + Self-Inking Stamps.</li>
            </ul>
          </div>
        </div>
        '''
    ),
    (
        'shipping.html',
        'Shipping & Delivery',
        'Shipping',
        'Pan-India Logistics',
        'Shipping, Turnaround & Delivery',
        'Reliable, damage-free shipping across India with transparent production lead times and protective custom packaging.',
        f'''
        <div style="{CARD_STYLE};margin-bottom:20px;">
          <h2 style="font-size:19px;font-weight:700;margin:0 0 14px;">Estimated Production &amp; Dispatch Timelines</h2>
          <table style="width:100%;border-collapse:collapse;font-size:14px;">
            <thead>
              <tr style="background:#f8fafc;border-bottom:2px solid #e5e7eb;text-align:left;">
                <th style="padding:12px;">Product Category</th>
                <th style="padding:12px;">Standard Production</th>
                <th style="padding:12px;">Estimated Delivery</th>
              </tr>
            </thead>
            <tbody>
              <tr style="border-bottom:1px solid #e5e7eb;"><td style="padding:12px;">Visiting Cards &amp; Letterheads</td><td style="padding:12px;">24 &ndash; 48 Hours</td><td style="padding:12px;">2 &ndash; 4 Business Days</td></tr>
              <tr style="border-bottom:1px solid #e5e7eb;"><td style="padding:12px;">Self-Inking &amp; Rubber Stamps</td><td style="padding:12px;">Same / Next Business Day</td><td style="padding:12px;">1 &ndash; 3 Business Days</td></tr>
              <tr style="border-bottom:1px solid #e5e7eb;"><td style="padding:12px;">Custom Apparel, Polos &amp; Winterwear</td><td style="padding:12px;">3 &ndash; 5 Business Days</td><td style="padding:12px;">5 &ndash; 7 Business Days</td></tr>
              <tr style="border-bottom:1px solid #e5e7eb;"><td style="padding:12px;">Calendars, Diaries &amp; Corporate Kits</td><td style="padding:12px;">3 &ndash; 5 Business Days</td><td style="padding:12px;">4 &ndash; 7 Business Days</td></tr>
              <tr><td style="padding:12px;">Standees, Banners &amp; Packaging Boxes</td><td style="padding:12px;">2 &ndash; 4 Business Days</td><td style="padding:12px;">3 &ndash; 6 Business Days</td></tr>
            </tbody>
          </table>
        </div>
        <div style="{CARD_STYLE}">
          <h2 style="font-size:18px;font-weight:700;margin:0 0 8px;">Need Urgent / Same-Day Dispatch?</h2>
          <p style="margin:0;color:#4b5563;">Call or WhatsApp <strong>{PHONE_DISPLAY}</strong> before 1:00 PM IST for priority production availability on visiting cards, stamps, and banners.</p>
        </div>
        '''
    ),
    (
        'returns-guarantee.html',
        'Returns & Satisfaction Guarantee',
        'Returns & Guarantee',
        '100% Quality Assurance',
        'Easy Returns: Free Replacement or Full Resolution',
        'Every print order at SS Print Media passes a multi-point colour and finishing check. If something arrives damaged or misprinted, we make it right immediately.',
        f'''
        <div style="{GRID3}">
          <div style="{CARD_STYLE}">
            <h3 style="font-size:17px;font-weight:700;margin:0 0 8px;">1. Report Within 7 Days</h3>
            <p style="color:#4b5563;font-size:14px;margin:0;">Take a clear photo of the print defect or transit damage and message us on WhatsApp at <strong>{PHONE_DISPLAY}</strong>.</p>
          </div>
          <div style="{CARD_STYLE}">
            <h3 style="font-size:17px;font-weight:700;margin:0 0 8px;">2. Instant Quality Review</h3>
            <p style="color:#4b5563;font-size:14px;margin:0;">Our production lead verifies the issue against your approved digital proof within 4 business hours.</p>
          </div>
          <div style="{CARD_STYLE}">
            <h3 style="font-size:17px;font-weight:700;margin:0 0 8px;">3. Free Express Reprint</h3>
            <p style="color:#4b5563;font-size:14px;margin:0;">Approved claims receive a complimentary priority reprint or credit resolution at zero extra shipping cost.</p>
          </div>
        </div>
        <div style="{CARD_STYLE}">
          <h2 style="font-size:18px;font-weight:700;margin:0 0 8px;">What Is Covered</h2>
          <p style="color:#4b5563;margin:0;">Misalignment, smudged ink, wrong paper stock or finish, quantity shortage, and courier transit damage are 100% covered under the SS Print Media Guarantee.</p>
        </div>
        '''
    ),
    (
        'careers.html',
        'Careers at SS Print Media',
        'Careers',
        'Join Our Team',
        'Careers at SS Print Media',
        'Build your career with a fast-growing custom print and corporate merchandising team dedicated to craft, speed, and customer delight.',
        f'''
        <div style="{GRID2}">
          <div style="{CARD_STYLE}">
            <h2 style="font-size:18px;font-weight:700;margin:0 0 8px;">Senior Graphic &amp; Pre-Press Designer</h2>
            <p style="color:#4b5563;font-size:14px;margin:0 0 8px;"><strong>Experience:</strong> 2+ Years · CorelDRAW, Illustrator, CMYK Print Prep</p>
            <p style="color:#4b5563;font-size:14px;margin:0;">Create custom visiting card layouts, packaging dielines, and verify client print-ready files.</p>
          </div>
          <div style="{CARD_STYLE}">
            <h2 style="font-size:18px;font-weight:700;margin:0 0 8px;">Corporate Accounts &amp; B2B Sales Executive</h2>
            <p style="color:#4b5563;font-size:14px;margin:0 0 8px;"><strong>Experience:</strong> 1&ndash;4 Years · Corporate Gifting &amp; Print Sales</p>
            <p style="color:#4b5563;font-size:14px;margin:0;">Manage bulk orders, enterprise welcome kits, and recurring print accounts across India.</p>
          </div>
          <div style="{CARD_STYLE}">
            <h2 style="font-size:18px;font-weight:700;margin:0 0 8px;">Digital &amp; Offset Print Operator</h2>
            <p style="color:#4b5563;font-size:14px;margin:0 0 8px;"><strong>Experience:</strong> 2+ Years · Colour Calibration &amp; Finishing</p>
            <p style="color:#4b5563;font-size:14px;margin:0;">Operate high-speed digital presses, UV spot coating, lamination, and die-cutting lines.</p>
          </div>
          <div style="{CARD_STYLE}">
            <h2 style="font-size:18px;font-weight:700;margin:0 0 8px;">How to Apply</h2>
            <p style="color:#4b5563;font-size:14px;margin:0;">Send your CV or design portfolio directly to our hiring desk on WhatsApp at <strong>{PHONE_DISPLAY}</strong>.</p>
          </div>
        </div>
        '''
    ),
    (
        'investors.html',
        'Company Overview & Growth',
        'For Investors',
        'Company Growth',
        'SS Print Media — Business & Growth Overview',
        'Empowering small businesses, startups, and enterprises across India with on-demand custom printing and branded merchandise.',
        f'''
        <div style="{GRID3}">
          <div style="{CARD_STYLE}">
            <div style="font-size:28px;font-weight:800;color:#b80c34;">600+</div>
            <div style="font-weight:700;margin:4px 0;">Custom Print SKUs</div>
            <p style="font-size:13.5px;color:#4b5563;margin:0;">Spanning visiting cards, apparel, packaging boxes, stamps, signage, pens, and 2027 diaries.</p>
          </div>
          <div style="{CARD_STYLE}">
            <div style="font-size:28px;font-weight:800;color:#b80c34;">Pan-India</div>
            <div style="font-weight:700;margin:4px 0;">Fulfilment Network</div>
            <p style="font-size:13.5px;color:#4b5563;margin:0;">Fast dispatch workflows supporting both low-minimum small business runs and bulk enterprise orders.</p>
          </div>
          <div style="{CARD_STYLE}">
            <div style="font-size:28px;font-weight:800;color:#b80c34;">99.2%</div>
            <div style="font-weight:700;margin:4px 0;">Print Accuracy SLA</div>
            <p style="font-size:13.5px;color:#4b5563;margin:0;">Standardized CMYK proofing and quality control backed by our Free Replacement Guarantee.</p>
          </div>
        </div>
        <div style="{CARD_STYLE}">
          <h2 style="font-size:19px;font-weight:700;margin:0 0 8px;">Partner &amp; Enterprise Inquiries</h2>
          <p style="color:#4b5563;margin:0;">For strategic partnerships, institutional tie-ups, or vendor empanelment, connect with SS Print Media leadership at <strong>{PHONE_DISPLAY}</strong>.</p>
        </div>
        '''
    ),
    (
        'media-press.html',
        'Press & Media Kit',
        'For Media',
        'Press & Brand Assets',
        'SS Print Media — Press & Media Room',
        'Official company profile, brand guidelines, logo assets, and press contact information for journalists and partners.',
        f'''
        <div style="{GRID2}">
          <div style="{CARD_STYLE}">
            <h2 style="font-size:19px;font-weight:700;margin:0 0 10px;">About SS Print Media</h2>
            <p style="color:#4b5563;line-height:1.65;margin:0;">SS Print Media is a full-service custom printing and corporate branding company serving entrepreneurs, retail brands, and corporate teams across India. From precision visiting cards and rubber stamps to custom embroidered winterwear, packaging, and exhibition signage, we combine modern digital presses with hands-on design support.</p>
          </div>
          <div style="{CARD_STYLE}">
            <h2 style="font-size:19px;font-weight:700;margin:0 0 10px;">Official Brand Mark</h2>
            <img src="assets/images/ss-print-media-logo.png" alt="SS Print Media Logo" style="max-width:220px;height:auto;display:block;margin-bottom:12px;">
            <p style="color:#4b5563;font-size:13.5px;margin:0;">Media &amp; PR Desk: <strong>{PHONE_DISPLAY}</strong></p>
          </div>
        </div>
        '''
    ),
    (
        'sustainability.html',
        'Sustainability & Eco Printing',
        'Sustainability',
        'Green Print Commitment',
        'Sustainability & Responsible Printing',
        'SS Print Media is committed to reducing environmental impact through responsibly sourced paper stocks, low-VOC inks, and recyclable packaging.',
        f'''
        <div style="{GRID3}">
          <div style="{CARD_STYLE}">
            <h3 style="font-size:17px;font-weight:700;margin:0 0 8px;">Responsibly Sourced Paper</h3>
            <p style="color:#4b5563;font-size:14px;margin:0;">We prioritize recyclable kraft papers, cotton stocks, and FSC-certified boards for cards, boxes, and stationery.</p>
          </div>
          <div style="{CARD_STYLE}">
            <h3 style="font-size:17px;font-weight:700;margin:0 0 8px;">Cleaner Inks &amp; Finishes</h3>
            <p style="color:#4b5563;font-size:14px;margin:0;">Our presses utilize low-VOC toners and eco-solvent inks designed to minimize harmful emissions while keeping prints vibrant.</p>
          </div>
          <div style="{CARD_STYLE}">
            <h3 style="font-size:17px;font-weight:700;margin:0 0 8px;">Plastic-Light Packaging</h3>
            <p style="color:#4b5563;font-size:14px;margin:0;">Custom kraft paper bags, recyclable corrugated mailers, and minimal-waste gang-run layouts cut trim scrap by over 20%.</p>
          </div>
        </div>
        '''
    ),
    (
        'csr.html',
        'Corporate Social Responsibility',
        'Corporate Social Responsibility',
        'Community Impact',
        'Corporate Social Responsibility at SS Print Media',
        'Supporting local entrepreneurs, educational initiatives, and sustainable print practices across communities.',
        f'''
        <div style="{GRID2}">
          <div style="{CARD_STYLE}">
            <h2 style="font-size:18px;font-weight:700;margin:0 0 8px;">Small Business Launch Support</h2>
            <p style="color:#4b5563;margin:0;">We offer accessible low-minimum starter packs so independent artisans, clinics, and local shops can build a strong brand identity without high upfront costs.</p>
          </div>
          <div style="{CARD_STYLE}">
            <h2 style="font-size:18px;font-weight:700;margin:0 0 8px;">Education &amp; NGO Print Grants</h2>
            <p style="color:#4b5563;margin:0;">SS Print Media provides subsidized printing for community awareness drives, school notebooks, certificates, and non-profit events. Contact <strong>{PHONE_DISPLAY}</strong> for NGO inquiries.</p>
          </div>
        </div>
        '''
    ),
    (
        'terms-and-conditions.html',
        'Terms and Conditions',
        'Terms and Conditions',
        'Legal & Policies',
        'Terms and Conditions — SS Print Media',
        'Clear terms governing custom print orders, artwork approvals, pricing, turnaround schedules, and replacements.',
        f'''
        <div style="{CARD_STYLE}">
          <h2 style="font-size:18px;font-weight:700;margin:0 0 10px;">1. Custom Orders &amp; Artwork Approval</h2>
          <p style="color:#4b5563;">Customers are responsible for verifying spelling, phone numbers, layout alignment, and colour expectations on digital proofs prior to production approval. Once approved and sent to press, custom orders cannot be altered.</p>
          <h2 style="font-size:18px;font-weight:700;margin:18px 0 10px;">2. Pricing, Taxes &amp; Bulk Quotes</h2>
          <p style="color:#4b5563;">All displayed prices indicate starting base rates in INR (&#8377;) and exclude applicable GST, specialized finishes (Spot UV, Raised Foil, Embroidery), and express delivery charges unless explicitly mentioned.</p>
          <h2 style="font-size:18px;font-weight:700;margin:18px 0 10px;">3. Print Variations &amp; Guarantee</h2>
          <p style="color:#4b5563;">Minor RGB-to-CMYK colour variance (&plusmn;5%) and cutting tolerance (&plusmn;1 mm) are standard across commercial printing. Genuine production defects are eligible for a free reprint under our Returns Guarantee.</p>
        </div>
        '''
    ),
    (
        'privacy-policy.html',
        'Privacy and Cookie Policy',
        'Privacy Policy',
        'Privacy & Data Safety',
        'SS Print Media Privacy and Cookie Policy',
        'How SS Print Media safeguards your artwork files, contact information, and browser preferences.',
        f'''
        <div style="{CARD_STYLE}">
          <h2 style="font-size:18px;font-weight:700;margin:0 0 10px;">1. Information &amp; Artwork Confidentiality</h2>
          <p style="color:#4b5563;">Logos, visiting card details, ID card lists, and corporate design files shared with SS Print Media are treated as strictly confidential and used solely to produce and deliver your print orders.</p>
          <h2 style="font-size:18px;font-weight:700;margin:18px 0 10px;">2. Local Browser Storage</h2>
          <p style="color:#4b5563;">This website uses local browser storage (`localStorage`) only to remember products you bookmark in "My Favourites" for convenient quoting. No third-party ad trackers are active.</p>
          <h2 style="font-size:18px;font-weight:700;margin:18px 0 10px;">3. Privacy Contact</h2>
          <p style="color:#4b5563;margin:0;">For questions or data deletion requests, contact SS Print Media at <strong>{PHONE_DISPLAY}</strong>.</p>
        </div>
        '''
    ),
    (
        'intellectual-property.html',
        'Copyright, Patents & Trademarks',
        'Copyright & Trademarks',
        'Intellectual Property',
        'Copyright, Patents & Trademarks Policy',
        'Guidelines regarding customer artwork rights, brand marks, and licensed typography/design elements at SS Print Media.',
        f'''
        <div style="{CARD_STYLE}">
          <h2 style="font-size:18px;font-weight:700;margin:0 0 10px;">Customer Artwork Rights</h2>
          <p style="color:#4b5563;">By submitting logos, photographs, or artwork to SS Print Media for printing, you confirm that you own or hold valid rights/permission to reproduce those materials. SS Print Media retains no ownership claim over customer-supplied logos.</p>
          <h2 style="font-size:18px;font-weight:700;margin:18px 0 10px;">SS Print Media Brand Marks</h2>
          <p style="color:#4b5563;margin:0;">The SS Print Media emblem, name, product catalog presentation, and custom page layouts are proprietary to SS Print Media. For IP concerns, call <strong>{PHONE_DISPLAY}</strong>.</p>
        </div>
        '''
    ),
    (
        'social-connect.html',
        'Connect With SS Print Media',
        'Social & Community',
        'Stay Connected',
        'SS Print Media — Community & Social Channels',
        'Explore recent print showcases, corporate merchandise ideas, and connect directly with our design & order desk.',
        f'''
        <div style="{GRID2}">
          <div style="{CARD_STYLE}">
            <h2 style="font-size:18px;font-weight:700;margin:0 0 8px;">Direct WhatsApp Updates &amp; Catalog</h2>
            <p style="color:#4b5563;margin:0 0 14px;">Get live photos of recent visiting cards, packaging boxes, winter jackets, and corporate welcome kits straight on WhatsApp.</p>
            <a href="{WA_URL}" target="_blank" rel="noopener noreferrer" style="display:inline-block;background:#25D366;color:#fff;font-weight:700;padding:10px 18px;border-radius:10px;text-decoration:none;">Message on WhatsApp</a>
          </div>
          <div style="{CARD_STYLE}">
            <h2 style="font-size:18px;font-weight:700;margin:0 0 8px;">Phone Consultation</h2>
            <p style="color:#4b5563;margin:0 0 14px;">Speak with our print coordinators for paper samples, custom branding advice, and seasonal offers.</p>
            <a href="tel:{PHONE_RAW}" style="display:inline-block;background:#b80c34;color:#fff;font-weight:700;padding:10px 18px;border-radius:10px;text-decoration:none;">Call {PHONE_DISPLAY}</a>
          </div>
        </div>
        '''
    ),
    (
        'design-services.html',
        'Design Studio, Logo Help & Reorders',
        'Design & Reorder Studio',
        'Creative Print Desk',
        'Design Services, Logo Setup & Repeat Orders',
        'Don\'t have print-ready files yet? Our design specialists help turn rough sketches, logos, or old cards into sharp CMYK artwork ready for press.',
        f'''
        <div style="{GRID3}">
          <div style="{CARD_STYLE}">
            <h3 style="font-size:17px;font-weight:700;margin:0 0 8px;">Custom Card &amp; Brochure Layout</h3>
            <p style="color:#4b5563;font-size:14px;margin:0;">Share your text, QR code, and logo on WhatsApp; we send a clean print-ready proof before printing.</p>
          </div>
          <div style="{CARD_STYLE}">
            <h3 style="font-size:17px;font-weight:700;margin:0 0 8px;">Logo Vectorization &amp; Setup</h3>
            <p style="color:#4b5563;font-size:14px;margin:0;">Convert low-resolution images into crisp vector art suitable for spot UV cards, stamps, embroidery, and signage.</p>
          </div>
          <div style="{CARD_STYLE}">
            <h3 style="font-size:17px;font-weight:700;margin:0 0 8px;">Fast Repeat / Reorders</h3>
            <p style="color:#4b5563;font-size:14px;margin:0;">Ordered with us before? Call <strong>{PHONE_DISPLAY}</strong> with your previous company name to trigger an instant reprint.</p>
          </div>
        </div>
        '''
    ),
    (
        'favourites.html',
        'My Saved Favourites',
        'My Favourites',
        'Saved Print Items',
        'My Saved Favourites',
        'Review products you bookmarked across SS Print Media and request an instant bulk or single quote via Call or WhatsApp.',
        '''
        <div id="ss-favs-page-root" style="min-height:180px;"></div>
        <script>
        (function(){
          var root = document.getElementById('ss-favs-page-root');
          var favs = [];
          try { favs = JSON.parse(localStorage.getItem('ss_favourites') || '[]'); } catch(e){}
          if(!favs.length){
            root.innerHTML = '<div style="background:#fff;border:1px solid #e5e7eb;border-radius:14px;padding:32px;text-align:center;"><h2 style="margin:0 0 8px;">No Saved Favourites Yet</h2><p style="color:#4b5563;margin:0 0 18px;">Browse any category and click <strong>Save to Favourites</strong> on a product page to keep it handy here.</p><a href="offers.html" style="display:inline-block;background:#b80c34;color:#fff;font-weight:700;padding:11px 20px;border-radius:10px;text-decoration:none;">Explore Popular Offers</a></div>';
          } else {
            var h = '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:18px;">';
            favs.forEach(function(it){
              var target = it.slug ? ('products/' + it.slug + '.html') : 'offers.html';
              h += '<div style="background:#fff;border:1px solid #e5e7eb;border-radius:12px;padding:16px;display:flex;flex-direction:column;justify-content:space-between;">' +
                   '<div><img src="' + (it.img || 'assets/images/ss-print-media-logo.png') + '" style="width:100%;height:160px;object-fit:contain;background:#f8fafc;border-radius:8px;margin-bottom:10px;">' +
                   '<h3 style="font-size:15px;font-weight:700;margin:0 0 6px;">' + it.title + '</h3>' +
                   '<div style="color:#b80c34;font-weight:800;margin-bottom:12px;">' + (it.price || 'Contact for Price') + '</div></div>' +
                   '<div style="display:flex;gap:8px;"><a href="' + target + '" style="flex:1;text-align:center;background:#111827;color:#fff;padding:8px 10px;border-radius:8px;text-decoration:none;font-size:13px;font-weight:700;">View Product</a>' +
                   '<a href="https://wa.me/919873483250?text=' + encodeURIComponent('Hi SS Print Media, quote for: ' + it.title) + '" target="_blank" style="background:#25D366;color:#fff;padding:8px 12px;border-radius:8px;text-decoration:none;font-size:13px;font-weight:700;">WhatsApp</a></div></div>';
            });
            h += '</div>';
            root.innerHTML = h;
          }
        })();
        </script>
        '''
    )
]

for spec in pages:
    render_info_page(*spec)
