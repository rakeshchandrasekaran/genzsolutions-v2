#!/usr/bin/env python3
"""Generates the GenZ Solutions static site. Edit CONFIG below, then run: python3 build.py"""
import os, re, json, html

ROOT = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- CONFIG
CONFIG = {
    "company": "GenZ Solutions",
    "site": "https://genzsolutions.com",
    "use_custom_domain": False,  # True writes a CNAME file so GitHub Pages serves this repo at the "site" domain
    "sales": "sales@genzsolutions.com",
    "info": "info@genzsolutions.com",
    "phone_display": "+91 XXXXX XXXXX",        # shown on the site
    "phone_tel": "+910000000000",              # used in tel: links, digits only with +91
    "whatsapp": "910000000000",                # country code + number, no + or spaces
    "address": ["[Registered office address]", "[City, State PIN]", "India"],
    "city": "[City]",                          # court jurisdiction in Terms of Use
    "gstin": "[GSTIN]",
    "reg_no": "[CIN / LLPIN / Udyam No.]",
    "grievance_name": "[Grievance Officer name]",
    "grievance_title": "[Designation]",
    "hours": "Monday to Saturday, 9:30 to 18:30 IST",
    "years": "",          # e.g. "10" shows "10+ years experience"; leave empty to hide
    "certifications": [], # e.g. ["ISO 9001:2015"]; list only certifications you actually hold
    "profile_pdf": "assets/docs/genz-solutions-company-profile.pdf",  # download button shows only if this file exists
    "form_endpoint": "",  # leave empty: forms open the visitor's email app. Set to a form-service URL later.
    "updated": "29 December 2026",
    "year": "2026",
}
C = CONFIG
CO = C["company"]
WA_TEXT = "Hello GenZ Solutions, I have an enquiry about "

# ---------------------------------------------------------------- CONTENT
ICONS = {
 "electrical": '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8z"/>',
 "fire": '<path d="M12 2c1 4 5 6 5 11a5 5 0 0 1-10 0c0-3 2-4 2-7 2 1 3 3 3 5 1-2 1-5 0-9z"/>',
 "gas": '<path d="M3 15a9 9 0 0 1 18 0"/><path d="m12 15 4-5"/><circle cx="12" cy="15" r="1.6"/><path d="M6 19h12"/>',
 "paga": '<path d="M3 10v4h4l6 4V6l-6 4H3z"/><path d="M16 9a4 4 0 0 1 0 6"/><path d="M19 6a8 8 0 0 1 0 12"/>',
 "pabx": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 "plc": '<rect x="6" y="6" width="12" height="12" rx="1"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
 "hmi": '<rect x="3" y="4" width="18" height="12" rx="1"/><path d="M8 20h8M12 16v4"/><path d="M7 12l3-3 2 2 4-4"/>',
 "scada": '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 5-6"/><circle cx="19" cy="8" r="1.2"/>',
 "ship": '<path d="M3 17l2 4h14l2-4-9-3-9 3z"/><path d="M6 15V9h12v6"/><path d="M12 9V4M9 6h6"/>',
 "rig": '<path d="M5 21 9 3h6l4 18"/><path d="M7 13h10M8 8h8M3 21h18"/>',
 "anchor": '<circle cx="12" cy="5" r="2"/><path d="M12 7v14M5 12H3a9 9 0 0 0 18 0h-2M8 11h8"/>',
 "port": '<path d="M3 21h18M5 21V10l7-5 7 5v11"/><path d="M9 21v-6h6v6"/>',
 "power": '<path d="M12 2v10"/><path d="M5.6 6.6a8 8 0 1 0 12.8 0"/>',
 "factory": '<path d="M2 21V10l6 4V10l6 4V6l8 4v11H2z"/>',
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
 "pin": '<path d="M12 22s7-6.4 7-12a7 7 0 0 0-14 0c0 5.6 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "shield": '<path d="M12 2 4 5v6c0 5 3.4 9.4 8 11 4.6-1.6 8-6 8-11V5l-8-3z"/><path d="m9 12 2 2 4-4"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 "box": '<path d="M21 8 12 3 3 8v8l9 5 9-5V8z"/><path d="M3 8l9 5 9-5M12 13v8"/>',
 "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M12 18v-6M9 15l3 3 3-3"/>',
 "award": '<circle cx="12" cy="9" r="6"/><path d="M8.5 14 7 22l5-3 5 3-1.5-8"/>',
 "wrench": '<path d="M14.7 6.3a4 4 0 0 0 5 5L22 14l-8 8-2.3-2.3a4 4 0 0 0-5-5L4 12l8-8z"/>',
}
WA_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.7a10.7 10.7 0 0 1-5.5-1.5l-.4-.2-3.9 1 1-3.8-.3-.4A10.7 10.7 0 1 1 16 26.7zm5.9-8c-.3-.2-1.9-1-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.8 8.8 0 0 1-4.4-3.8c-.3-.6.3-.5 1-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.9 1 3.9.8a3.3 3.3 0 0 0 2.2-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.2-.3-.3-.7-.5z"/></svg>'

def icon(k, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[k]}</svg>'

CATS = [
 dict(key="electrical", name="Electrical Systems", short="Electrical",
  tag="Power distribution, protection and motor control for vessels, offshore units and plants.",
  intro=["Electrical systems are the backbone of every vessel and industrial site. A failed breaker, relay or generator controller can stop propulsion, cargo operations or an entire production line.",
         "We supply protection devices, motor control gear, generator controls and panel components, and help you find exact or compatible replacements for equipment that is no longer manufactured."],
  items=[("Circuit breakers & protection relays","ACB, MCCB, MCB; overcurrent, reverse-power, under-voltage and earth-fault relays"),
         ("Motor control & drives","VFDs, soft starters, DOL and star-delta starters, contactors and overload relays"),
         ("Generator controls","Governor controllers, AVRs, synchronising units and load-sharing modules"),
         ("Panel components","Meters, indicators, push buttons, selector switches, transducers and terminals"),
         ("Power supplies & UPS","DC power supplies, battery chargers and UPS units for control circuits"),
         ("Cables & accessories","Marine-grade cables, glands, lugs and installation accessories")],
  apps=["Main and emergency switchboards","Engine room motor control centres","Generator and power management","Shore power and distribution panels"], brands=None),
 dict(key="fire", name="Fire Detection & Alarm Systems", short="Fire Detection",
  tag="Detection and alarm equipment that gives crews and operators early, reliable warning.",
  intro=["Fire detection is a life-safety system and is closely inspected by flag states, class societies and insurers. Detectors, panels and alarm devices must work every time.",
         "We supply complete systems and individual spares, from addressable control panels to detectors, call points and sounders, for accommodation, machinery spaces and process areas."],
  items=[("Fire alarm control panels","Conventional and addressable panels, repeater panels, loop and interface cards"),
         ("Smoke & heat detectors","Optical, ionisation-replacement, multi-sensor and rate-of-rise heat detectors"),
         ("Flame detectors","UV, IR and UV/IR flame detectors for engine rooms and hazardous areas"),
         ("Manual call points","Indoor, weatherproof and explosion-proof call points"),
         ("Sounders, bells & beacons","Fire bells, electronic sounders, beacons and combined audio-visual alarms"),
         ("Bases, isolators & spares","Detector bases, loop isolators, batteries and replacement modules")],
  apps=["Accommodation and public spaces","Engine rooms and machinery spaces","Cargo and process areas","Onshore plants and warehouses"], brands=None),
 dict(key="gas", name="Gas Detection Systems", short="Gas Detection",
  tag="Fixed and portable gas detection to protect people in confined spaces and hazardous areas.",
  intro=["Toxic, flammable and oxygen-deficient atmospheres are a constant risk on tankers, offshore units and process plants. Reliable gas detection gives early warning before a situation becomes dangerous.",
         "We supply fixed detection systems, portable monitors and the calibration equipment needed to keep them accurate and compliant."],
  items=[("Fixed gas detectors","Catalytic, infrared and electrochemical sensors for toxic, flammable and O₂ monitoring"),
         ("Control panels","Single and multi-channel gas detection controllers with relay outputs"),
         ("Portable detectors","Single and multi-gas personal monitors for enclosed-space entry"),
         ("Wireless monitoring","Wireless detectors for remote, temporary and hard-to-wire locations"),
         ("Calibration equipment","Span gas cylinders, regulators, calibration kits and bump-test stations"),
         ("Sensors & spares","Replacement sensor cells, filters, batteries and accessories")],
  apps=["Tankers and gas carriers","Pump rooms and enclosed spaces","Offshore platforms and FPSOs","Refineries and chemical plants"], brands=None),
 dict(key="paga", name="PAGA Systems", short="PAGA",
  tag="Public Address and General Alarm systems for clear announcements and alarm tones across a site or vessel.",
  intro=["A PAGA system must be heard everywhere, from a quiet cabin to a noisy engine room, and must keep working in an emergency. That calls for redundant amplifiers, supervised loudspeaker lines and robust field devices.",
         "We supply and support PAGA equipment for new installations, expansions and spares, and integrate it with fire, gas and emergency shutdown systems."],
  items=[("Amplifiers & racks","Central amplifiers, redundant A/B configurations and line monitoring"),
         ("Access panels & microphones","Desk and wall access panels, paging microphones and call stations"),
         ("Loudspeakers","Ceiling, cabinet, horn and hazardous-area loudspeakers"),
         ("Alarm beacons","Rotating and flashing beacons for high-noise areas"),
         ("System interfaces","Links to fire, gas, ESD, telephone and radio systems"),
         ("Spares & upgrades","Amplifier modules, controller cards and capacity expansion")],
  apps=["Merchant vessels and passenger ships","Offshore platforms and rigs","Terminals and process plants","Mustering and evacuation alarms"], brands=None),
 dict(key="pabx", name="PABX & Telephone Systems", short="PABX",
  tag="Onboard and on-site telephone exchanges, handsets and voice communication.",
  intro=["Reliable internal telephony connects the bridge, engine control room, cabins and work areas. Many vessels and sites still run exchanges that are out of production and hard to support.",
         "We supply exchanges, line cards and handsets, and help you expand, repair or migrate older systems to current IP or hybrid platforms."],
  items=[("Telephone exchanges","IP, hybrid and legacy PABX systems"),
         ("Line & trunk cards","Analogue, digital and IP extension and trunk cards"),
         ("Industrial telephones","Weatherproof, hazardous-area and heavy-duty telephones"),
         ("Desk & wall handsets","Digital, IP and analogue handsets for offices and cabins"),
         ("Upgrades & migration","Capacity expansion and migration from discontinued exchanges"),
         ("Repairs & spares","Power modules, processor boards and configuration support")],
  apps=["Ship internal telephone networks","Offshore accommodation modules","Plant and terminal communication","Integration with PAGA and radio"], brands=["Mitel","Alcatel-Lucent","NEC"]),
 dict(key="plc", name="PLC — Programmable Logic Controllers", short="PLC",
  tag="Controllers, I/O and communication modules for process and machine automation.",
  intro=["PLCs control everything from ballast pumps and cargo systems to production machinery. When a module fails, you need the exact part, with the right firmware and series, quickly.",
         "We supply CPUs, I/O, communication and power modules across major platforms, including legacy and discontinued ranges, and support migration to current hardware."],
  items=[("CPUs & controllers","Compact and modular processor units, current and legacy series"),
         ("Digital & analogue I/O","Input and output modules, thermocouple, RTD and specialty I/O"),
         ("Communication modules","Ethernet, Profibus, Profinet, Modbus, DeviceNet and other fieldbus interfaces"),
         ("Power supplies & racks","Power modules, chassis, base plates and backplanes"),
         ("Remote I/O","Distributed I/O stations and adapters"),
         ("Migration support","Hardware replacement and program conversion from end-of-life platforms")],
  apps=["Ballast, bilge and cargo control","Engine and boiler automation","Process plant control","Machine and packaging lines"], brands=["Siemens","GE","Allen-Bradley"]),
 dict(key="hmi", name="HMI — Human Machine Interfaces", short="HMI",
  tag="Operator panels and touchscreens that put machines and processes at your fingertips.",
  intro=["The HMI is where operators see and control the process. A dark or unresponsive screen can halt operations even when the controller is healthy.",
         "We supply operator panels and touchscreens, find replacements for discontinued models, and help convert existing screen applications to new hardware."],
  items=[("Touch & keypad panels","Operator panels from compact 4\" units to large widescreen displays"),
         ("Panel PCs","Industrial PCs and monitors for control-room and field use"),
         ("Replacement & retrofit","Like-for-like replacement and cut-out compatible upgrades"),
         ("Application conversion","Screen conversion and configuration for new hardware"),
         ("Accessories","Communication cables, protective overlays and mounting kits"),
         ("Repairs & spares","Backlights, touch glass and power boards where available")],
  apps=["Engine room and machinery control","Cargo and ballast control panels","Process skids and packages","Factory machines and lines"], brands=["Pro-face","Siemens","Hakko"]),
 dict(key="scada", name="SCADA — Supervisory Control & Data Acquisition", short="SCADA",
  tag="Supervisory software and data acquisition for monitoring, alarming and control across a plant or fleet.",
  intro=["SCADA brings data from PLCs, drives and instruments into one place for monitoring, alarming, trending and reporting.",
         "We support supply and licensing, configuration, version upgrades and migration of SCADA systems, and integrate them with your control hardware."],
  items=[("SCADA platforms","Supply and licensing support for supervisory software"),
         ("Alarm & event management","Alarm handling, event logging and operator notification"),
         ("Historian & reporting","Trend, historian and production reporting"),
         ("Upgrades & migration","Version upgrades and migration from legacy platforms"),
         ("Integration","Drivers and connections to PLCs, HMIs, drives and third-party systems"),
         ("Hardware","SCADA servers, operator workstations and network equipment")],
  apps=["Integrated alarm and monitoring systems","Power management and distribution","Process and utility plants","Fleet and remote monitoring"], brands=["CIMPLICITY","Wonderware","WinCC"]),
]
for c in CATS:
    c["title"] = c["name"].split(" — ")[0]

INDUSTRIES = [("ship","Merchant shipping"),("rig","Offshore & oil and gas"),("anchor","Shipyards & ship repair"),("port","Ports & terminals"),("power","Power & utilities"),("factory","Process & manufacturing")]

# ---------------------------------------------------------------- LAYOUT
NAV = [("index.html","Home"),("products.html","Products"),("services.html","Services"),("about.html","About"),("contact.html","Contact")]

def wa_link(topic=""):
    from urllib.parse import quote
    return f"https://wa.me/{C['whatsapp']}?text={quote(WA_TEXT + (topic or 'your products') + '.')}"

def header(active, pre):
    items = []
    for h, t in NAV:
        cur = ' aria-current="page"' if h == active or (h == "products.html" and active.startswith("products/")) else ""
        if h == "products.html":
            sub = "".join(f'<li><a href="{pre}products/{c["key"]}.html">{icon(c["key"])}<span>{c["title"]}</span></a></li>' for c in CATS)
            items.append(f'<li class="has-sub"><a href="{pre}{h}"{cur}>{t}<svg class="caret" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></a><ul class="sub">{sub}</ul></li>')
        else:
            items.append(f'<li><a href="{pre}{h}"{cur}>{t}</a></li>')
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap topbar-inner">
  <span class="tb-tag">Marine &middot; Offshore &middot; Industrial Automation</span>
  <span class="tb-links">
    <a href="tel:{C['phone_tel']}">{icon('phone')}{C['phone_display']}</a>
    <a href="mailto:{C['sales']}">{icon('mail')}{C['sales']}</a>
    <a class="tb-wa" href="{wa_link()}" target="_blank" rel="noopener">{WA_SVG}WhatsApp</a>
  </span>
</div></div>
<header class="site-header">
  <div class="wrap nav-wrap">
    <a class="brand" href="{pre}index.html" aria-label="{CO} home"><img src="{pre}assets/img/logo.svg" alt="" width="44" height="44"><span class="brand-text"><b>GenZ</b> Solutions<small>Marine &amp; Industrial Automation</small></span></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav" aria-label="Open menu"><span></span><span></span><span></span></button>
    <nav id="nav" aria-label="Main"><ul class="menu">{"".join(items)}</ul><a class="btn btn-primary btn-sm" href="{pre}contact.html">Request a Quote</a></nav>
  </div>
</header>'''

def footer(pre):
    prods = "".join(f'<li><a href="{pre}products/{c["key"]}.html">{c["title"]}</a></li>' for c in CATS)
    return f'''<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="f-about">
      <a class="brand brand-light" href="{pre}index.html"><img src="{pre}assets/img/logo.svg" alt="" width="40" height="40"><span class="brand-text"><b>GenZ</b> Solutions<small>Marine &amp; Industrial Automation</small></span></a>
      <p>Supply, support and upgrades for electrical, fire &amp; gas, PAGA, PABX, PLC, HMI and SCADA systems for marine, offshore and industrial customers.</p>
      <a class="btn btn-primary btn-sm" href="{pre}contact.html">Request a Quote</a>
    </div>
    <div><h3>Products</h3><ul>{prods}</ul></div>
    <div><h3>Company</h3><ul>
      <li><a href="{pre}about.html">About us</a></li><li><a href="{pre}services.html">Services</a></li><li><a href="{pre}contact.html">Contact</a></li>
      <li><a href="{pre}privacy.html">Privacy Policy</a></li><li><a href="{pre}terms.html">Terms of Use</a></li><li><a href="{pre}disclaimer.html">Disclaimer &amp; Trademarks</a></li><li><a href="{pre}privacy.html#grievance">Grievance Officer</a></li>
    </ul></div>
    <div><h3>Contact</h3><ul class="f-contact">
      <li>{icon('mail')}<span>Sales<br><a href="mailto:{C['sales']}">{C['sales']}</a></span></li>
      <li>{icon('mail')}<span>General<br><a href="mailto:{C['info']}">{C['info']}</a></span></li>
      <li>{icon('phone')}<span><a href="tel:{C['phone_tel']}">{C['phone_display']}</a></span></li>
      <li>{icon('pin')}<span>{'<br>'.join(C['address'])}</span></li>
    </ul></div>
  </div>
  <div class="wrap footer-bottom">
    <p>&copy; {C['year']} {CO}. All rights reserved. Content protected under the Copyright Act, 1957. &middot; GSTIN: {C['gstin']} &middot; {C['reg_no']}</p>
    <p class="small">Product names and brands are trademarks of their respective owners, used for identification only. Their use does not imply endorsement, affiliation or authorised dealership. Photographs are illustrative. <a href="{pre}disclaimer.html#trademarks">Read more</a></p>
  </div>
</footer>
<a class="wa-float" href="{wa_link()}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{WA_SVG}</a>
<script src="{pre}assets/js/main.js" defer></script>'''

def page(fname, title, desc, body, active=None, og_img="assets/img/photos/hero.jpg", extra_head="", noindex=False):
    pre = "../" * fname.count("/")
    full = f"{title} | {CO}" if title != CO else f"{CO} | Marine & Industrial Automation, Electrical, Fire & Gas, PLC, HMI, SCADA"
    canon = C["site"] + "/" + ("" if fname == "index.html" else fname)
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    out = f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{robots}<title>{full}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:site_name" content="{CO}">
<meta property="og:title" content="{html.escape(full)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{C['site']}/{og_img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0a2540">
<link rel="icon" href="{pre}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{pre}assets/fonts/InterVariable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}assets/css/styles.css">
{extra_head}</head>
<body data-form-endpoint="{C['form_endpoint']}">
{header(active if active is not None else fname, pre)}
<main id="main">
{body}
</main>
{footer(pre)}
</body>
</html>
'''
    path = os.path.join(ROOT, fname)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(out)

def page_hero(kicker, h1, lead, img=None, crumbs=None, pre=""):
    style = f' style="background-image:url(\'{pre}assets/img/photos/{img}.jpg\')"' if img else ""
    bc = ""
    if crumbs:
        bc = '<nav class="crumbs" aria-label="Breadcrumb"><ol>' + "".join(f'<li><a href="{h}">{t}</a></li>' if h else f'<li aria-current="page">{t}</li>' for h, t in crumbs) + "</ol></nav>"
    return f'<section class="page-hero{" has-img" if img else ""}"{style}><div class="wrap">{bc}<p class="kicker">{kicker}</p><h1>{h1}</h1><p class="lead">{lead}</p></div></section>'

def cta(pre=""):
    return f'''<section class="cta" style="background-image:url('{pre}assets/img/photos/hero.jpg')"><div class="wrap cta-inner">
  <div><p class="kicker">Get a quotation</p><h2>Need a part or a complete system?</h2><p>Send the make, model or part number. We reply with availability, condition, lead time and price in writing.</p></div>
  <div class="cta-actions"><a class="btn btn-primary" href="{pre}contact.html">Request a Quote</a><a class="btn btn-light" href="{wa_link()}" target="_blank" rel="noopener">{WA_SVG}WhatsApp us</a></div>
</div></section>'''

def consent(pre):
    return f'<label class="check"><input type="checkbox" name="consent" required> <span>I agree that {CO} may use these details to respond to my enquiry, as described in the <a href="{pre}privacy.html">Privacy Policy</a>.</span></label>'

FALLBACK = f'''<div class="form-fallback" hidden>
  <p><b>Your email app should open with the message ready to send.</b> If nothing opened, send it another way:</p>
  <div class="fb-actions"><a class="btn btn-sm btn-outline js-gmail" target="_blank" rel="noopener">Open in Gmail</a><a class="btn btn-sm btn-outline js-outlook" target="_blank" rel="noopener">Open in Outlook.com</a><button type="button" class="btn btn-sm btn-outline js-copy">Copy details</button></div>
  <p class="small muted">Or email the copied details to <a class="js-to" href="#"></a>.</p>
</div>'''

# ---------------------------------------------------------------- PAGES
def build():
    years = C["years"].strip()
    profile_exists = os.path.exists(os.path.join(ROOT, C["profile_pdf"]))

    # Home
    cat_cards = "".join(f'''<a class="pcard" href="products/{c['key']}.html">
  <div class="pcard-img"><img src="assets/img/photos/{c['key']}.jpg" alt="" loading="lazy" width="700" height="394"><span class="pcard-ico">{icon(c['key'])}</span></div>
  <div class="pcard-body"><h3>{c['title']}</h3><p>{c['tag']}</p><span class="more">Explore {c['short']} &rarr;</span></div></a>''' for c in CATS)
    brand_rows = "".join(f'<div class="brand-col"><h3>{icon(c["key"])}{c["short"]}</h3><ul class="chips">{"".join(f"<li>{b}</li>" for b in c["brands"])}</ul></div>' for c in CATS if c["brands"])
    stats = []
    if years: stats.append((f"{years}+", "Years of experience"))
    stats += [("8", "System categories"), ("New &amp; legacy", "Current, surplus &amp; obsolete parts"), ("Worldwide", "Delivery to ports &amp; sites")]
    trust_stats = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in stats)
    commitments = [("shield","Condition stated clearly","Every quotation states whether an item is new, new surplus or refurbished."),
                   ("check","Inspected before dispatch","Parts are checked against your part number and visually inspected before shipping."),
                   ("clock","Fast written quotations","Clear prices, lead times and delivery terms, so you can decide quickly."),
                   ("globe","Port & site delivery","Export packing and delivery to ships, yards and sites in India and abroad.")]
    commit_html = "".join(f'<li>{icon(i)}<div><h3>{a}</h3><p>{b}</p></div></li>' for i, a, b in commitments)
    certs = "".join(f'<li>{icon("award")}{x}</li>' for x in C["certifications"])
    certs_html = f'<div class="certs"><h3>Certifications</h3><ul>{certs}</ul></div>' if certs else ""
    profile_html = f'<a class="profile-dl" href="{C["profile_pdf"]}" download>{icon("doc")}<span><b>Company profile</b><small>Download PDF</small></span></a>' if profile_exists else ""
    industries = "".join(f'<li>{icon(i)}<span>{t}</span></li>' for i, t in INDUSTRIES)
    steps = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in [("Send your requirement","Part number, nameplate photo or a system description by email, form or WhatsApp."),("We check &amp; quote","Availability, condition, lead time and price, in writing."),("Confirm your order","Purchase order with agreed payment and delivery terms."),("Delivery &amp; support","Dispatch with documents, plus technical support afterwards.")])
    jsonld = json.dumps({"@context":"https://schema.org","@type":"Organization","name":CO,"url":C["site"],"logo":C["site"]+"/assets/img/logo.svg","email":C["info"],
        "contactPoint":[{"@type":"ContactPoint","contactType":"sales","email":C["sales"],"telephone":C["phone_tel"],"areaServed":"Worldwide","availableLanguage":["en"]},
                        {"@type":"ContactPoint","contactType":"customer support","email":C["info"]}],
        "address":{"@type":"PostalAddress","addressCountry":"IN"}}, indent=1)
    home = f'''<section class="hero" style="background-image:url('assets/img/photos/hero.jpg')">
  <div class="wrap hero-inner">
    <div class="hero-copy">
      <p class="kicker">Marine &middot; Offshore &middot; Industrial</p>
      <h1>Automation, safety and communication systems for vessels and industry</h1>
      <p class="lead">{CO} supplies, supports and upgrades electrical, fire &amp; gas, PAGA, PABX, PLC, HMI and SCADA systems, from a single spare part to a complete retrofit.</p>
      <div class="hero-actions"><a class="btn btn-primary" href="products.html">Explore products</a><a class="btn btn-light-outline" href="contact.html">Talk to sales</a></div>
    </div>
    <form class="quick-rfq" action="contact.html" method="get" aria-label="Quick part enquiry">
      <h2>Quick part enquiry</h2>
      <p>Have a part number? Start your quote here.</p>
      <label>Make / brand<input name="make" placeholder="e.g. Siemens"></label>
      <label>Part number or model<input name="part" placeholder="e.g. 6ES7 315-2AH14-0AB0" required></label>
      <label>Quantity<input name="qty" type="number" min="1" value="1"></label>
      <button class="btn btn-primary btn-block" type="submit">Continue to enquiry &rarr;</button>
    </form>
  </div>
</section>
<section class="trustbar"><div class="wrap"><ul>{trust_stats}</ul></div></section>

<section class="section">
  <div class="wrap">
    <div class="section-head center"><p class="kicker">Products &amp; systems</p><h2>Everything your control and safety systems depend on</h2><p>Eight system families for marine, offshore and industrial operations, with new, surplus and legacy parts.</p></div>
    <div class="pgrid">{cat_cards}</div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap split">
    <div class="split-img"><img src="assets/img/photos/about.jpg" alt="Engineers inspecting an electrical panel in a ship's engine room" loading="lazy" width="1400" height="788"></div>
    <div>
      <p class="kicker">Why {CO}</p>
      <h2>One technical partner for supply, support and upgrades</h2>
      <p>Downtime is expensive, especially at sea. We combine sourcing reach with system knowledge, so we can find the exact part, suggest a compatible alternative, or plan an upgrade when equipment reaches end of life.</p>
      <ul class="ticks">
        <li>{icon('check')}Hard-to-find and discontinued components across major platforms</li>
        <li>{icon('check')}Engineers who understand systems, not just part numbers</li>
        <li>{icon('check')}Retrofit and migration planning for PLC, HMI, SCADA and PABX</li>
        <li>{icon('check')}Single point of contact for multi-brand requirements</li>
      </ul>
      <a class="btn btn-primary" href="about.html">About us</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head center"><p class="kicker">Brands &amp; platforms</p><h2>Platforms we supply and support</h2></div>
    <div class="brand-cols">{brand_rows}</div>
    <p class="fineprint center">Brand names are trademarks of their respective owners and are used only to identify compatible products. {CO} is an independent supplier and is not an authorised distributor of these manufacturers unless expressly stated. <a href="disclaimer.html#trademarks">Trademark notice</a>.</p>
  </div>
</section>

<section class="section section-navy">
  <div class="wrap">
    <div class="section-head center"><p class="kicker">Our commitment</p><h2>What you can expect from us</h2></div>
    <ul class="commit">{commit_html}</ul>
    <div class="trust-extra">{certs_html}{profile_html}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head center"><p class="kicker">Industries</p><h2>Who we work with</h2></div>
    <ul class="industries">{industries}</ul>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="section-head center"><p class="kicker">How it works</p><h2>From enquiry to delivery</h2></div>
    <ol class="steps">{steps}</ol>
  </div>
</section>
{cta()}'''
    page("index.html", CO, "GenZ Solutions supplies and supports marine, offshore and industrial electrical, fire & gas, PAGA, PABX, PLC, HMI and SCADA systems.", home,
         extra_head=f'<script type="application/ld+json">{jsonld}</script>\n')

    # Products overview
    rows = "".join(f'''<article class="prow">
  <a class="prow-img" href="products/{c['key']}.html"><img src="assets/img/photos/{c['key']}.jpg" alt="" loading="lazy" width="700" height="394"></a>
  <div class="prow-body"><div class="prow-title">{icon(c['key'])}<h2><a href="products/{c['key']}.html">{c['name']}</a></h2></div>
  <p>{c['tag']}</p>
  <ul class="mini">{"".join(f"<li>{a}</li>" for a,_ in c['items'][:4])}</ul>
  {('<ul class="chips">' + "".join(f"<li>{b}</li>" for b in c['brands']) + '</ul>') if c['brands'] else ''}
  <a class="btn btn-outline btn-sm" href="products/{c['key']}.html">View {c['short']} range &rarr;</a></div>
</article>''' for c in CATS)
    page("products.html", "Products", "Electrical, fire detection, gas detection, PAGA, PABX, PLC, HMI and SCADA systems and spares for marine, offshore and industrial use.",
         page_hero("Products", "Products &amp; Systems", "New supply, spares, replacements and upgrades across eight system families.", img="electrical", crumbs=[("index.html","Home"),(None,"Products")]) +
         f'<section class="section"><div class="wrap prows">{rows}</div></section>{cta()}')

    # Category pages
    for i, c in enumerate(CATS):
        pre = "../"
        items = "".join(f'<li>{icon("check")}<div><h3>{a}</h3><p>{b}</p></div></li>' for a, b in c["items"])
        apps = "".join(f"<li>{a}</li>" for a in c["apps"])
        brands = (f'<h2>Brands &amp; platforms</h2><ul class="chips chips-lg">{"".join(f"<li>{b}</li>" for b in c["brands"])}</ul>'
                  f'<p class="fineprint">Trademarks of their respective owners, used to identify compatible products only. See our <a href="{pre}disclaimer.html#trademarks">trademark notice</a>.</p>') if c["brands"] else ""
        others = "".join(f'<li><a href="{o["key"]}.html">{icon(o["key"])}<span>{o["title"]}</span></a></li>' for o in CATS if o is not c)
        body = page_hero("Products", c["name"], c["tag"], img=c["key"], pre=pre, crumbs=[(pre+"index.html","Home"),(pre+"products.html","Products"),(None,c["title"])]) + f'''
<section class="section"><div class="wrap cat-layout">
  <div class="cat-main">
    {''.join(f'<p class="{"lead-dark" if j==0 else ""}">{p}</p>' for j,p in enumerate(c['intro']))}
    <h2>What we supply</h2>
    <ul class="supply">{items}</ul>
    {brands}
    <h2>Typical applications</h2>
    <ul class="chips chips-lg plain">{apps}</ul>
    <h2>Our services for {c['short']}</h2>
    <ul class="ticks">
      <li>{icon('check')}Sourcing of current, surplus and discontinued parts</li>
      <li>{icon('check')}Compatibility checks and alternative suggestions</li>
      <li>{icon('check')}Troubleshooting, retrofit and commissioning support</li>
      <li>{icon('check')}Export packing and delivery to ports and sites</li>
    </ul>
  </div>
  <aside class="cat-side">
    <form class="card form js-enquiry" data-to="sales" data-subject="Quotation request - {c['title']}" novalidate>
      <h2>Quick RFQ: {c['short']}</h2>
      <input type="hidden" name="category" value="{c['title']}">
      <label>Make / brand<input name="make"></label>
      <label>Part number / model<input name="part" required></label>
      <label>Quantity<input name="qty" type="number" min="1" value="1"></label>
      <label>Your name<input name="name" required autocomplete="name"></label>
      <label>Email<input name="email" type="email" required autocomplete="email"></label>
      <label>Company / vessel<input name="company" autocomplete="organization"></label>
      <label>Notes<textarea name="message" rows="3" placeholder="Delivery port, urgency, condition required..."></textarea></label>
      {consent(pre)}
      <p class="form-error" role="alert" hidden></p>
      <button class="btn btn-primary btn-block" type="submit">Send RFQ</button>
      {FALLBACK}
    </form>
    <div class="card side-contact">
      <h3>Prefer to talk?</h3>
      <a href="tel:{C['phone_tel']}">{icon('phone')}{C['phone_display']}</a>
      <a href="mailto:{C['sales']}">{icon('mail')}{C['sales']}</a>
      <a class="wa" href="{wa_link(c['title'])}" target="_blank" rel="noopener">{WA_SVG}WhatsApp us</a>
    </div>
  </aside>
</div></section>
<section class="section section-alt"><div class="wrap"><h2 class="center">Other product categories</h2><ul class="other-cats">{others}</ul></div></section>
{cta(pre)}'''
        page(f"products/{c['key']}.html", c["title"], f"{c['title']} for marine, offshore and industrial use: {c['tag']}", body,
             og_img=f"assets/img/photos/{c['key']}.jpg")

    # Services
    SERV = [("box","Spares supply &amp; sourcing","New, new-surplus and refurbished spares for current and discontinued equipment, with the condition stated on every quotation."),
            ("wrench","Troubleshooting &amp; repair support","Remote and on-site fault-finding for control, alarm and communication systems."),
            ("plc","Retrofit &amp; upgrades","Replacement of obsolete PLC, HMI, SCADA and PABX systems, including program and screen migration."),
            ("check","Installation &amp; commissioning","Installation support, configuration, testing and handover with documentation."),
            ("globe","Procurement &amp; logistics","Consolidated purchasing from multiple manufacturers, export packing and delivery to ports, yards and sites."),
            ("doc","Technical consultation","Help choosing compatible alternatives, planning upgrades and reducing obsolescence risk.")]
    sv = "".join(f'<div class="card svc">{icon(i)}<h3>{a}</h3><p>{b}</p></div>' for i, a, b in SERV)
    page("services.html", "Services", "Spares sourcing, troubleshooting, retrofit, commissioning and procurement services for marine and industrial automation.",
         page_hero("Services", "How we help", "Beyond supplying parts, we help you keep systems working and plan for what comes next.", img="plc", crumbs=[("index.html","Home"),(None,"Services")]) +
         f'<section class="section"><div class="wrap"><div class="svc-grid">{sv}</div></div></section><section class="section section-alt"><div class="wrap"><div class="section-head center"><p class="kicker">Process</p><h2>From enquiry to delivery</h2></div><ol class="steps">{steps}</ol></div></section>{cta()}')

    # About
    page("about.html", "About Us", f"About {CO}, a supplier of marine, offshore and industrial automation and safety systems.",
         page_hero("About us", f"About {CO}", "An independent supplier of electrical, safety, communication and automation systems.", img="about", crumbs=[("index.html","Home"),(None,"About")]) +
         f'''<section class="section"><div class="wrap split">
 <div><p class="kicker">Who we are</p><h2>Built around the systems that keep operations safe</h2>
 <p>{CO} is an India-based company focused on electrical distribution, fire and gas detection, PAGA, PABX, and PLC, HMI and SCADA automation for vessels, offshore units and industrial plants.</p>
 <p>We work with ship owners and managers, shipyards, offshore operators, system integrators and plant maintenance teams. Our aim is simple: the right equipment, a clear quotation and dependable support.</p></div>
 <div class="split-img"><img src="assets/img/photos/scada.jpg" alt="Operator at a control room console" loading="lazy" width="1400" height="788"></div>
 </div></section>
 <section class="section section-navy"><div class="wrap"><ul class="commit three">
  <li>{icon('anchor')}<div><h3>Mission</h3><p>Reduce downtime for our customers by making critical spares and upgrades easy to get.</p></div></li>
  <li>{icon('shield')}<div><h3>Quality</h3><p>We state the condition of every item and inspect before dispatch.</p></div></li>
  <li>{icon('check')}<div><h3>Integrity</h3><p>Transparent pricing, honest lead times and compliance with trade and export laws.</p></div></li>
 </ul></div></section>
 <section class="section"><div class="wrap"><div class="section-head center"><p class="kicker">Industries</p><h2>Who we work with</h2></div><ul class="industries">{industries}</ul></div></section>{cta()}''')

    # Contact
    opts = "".join(f'<option>{c["title"]}</option>' for c in CATS)
    page("contact.html", "Contact Us", f"Contact {CO}. Sales: {C['sales']}. General enquiries: {C['info']}.",
         page_hero("Contact", "Talk to our team", "Part numbers, nameplate photos or a short system description help us reply faster.", img="pabx", crumbs=[("index.html","Home"),(None,"Contact")]) +
         f'''<section class="section"><div class="wrap contact-grid">
 <div class="contact-cards">
  <div class="card ccard">{icon('mail')}<div><h3>Sales &amp; quotations</h3><a href="mailto:{C['sales']}">{C['sales']}</a></div></div>
  <div class="card ccard">{icon('mail')}<div><h3>General enquiries</h3><a href="mailto:{C['info']}">{C['info']}</a></div></div>
  <div class="card ccard">{icon('phone')}<div><h3>Phone</h3><a href="tel:{C['phone_tel']}">{C['phone_display']}</a><p class="small muted">{C['hours']}</p></div></div>
  <a class="card ccard wa-card" href="{wa_link()}" target="_blank" rel="noopener">{WA_SVG}<div><h3>WhatsApp</h3><span>Chat with our sales team</span></div></a>
  <div class="card ccard">{icon('pin')}<div><h3>Office</h3><p>{'<br>'.join(C['address'])}</p></div></div>
 </div>
 <form class="card form js-enquiry" data-to="type" novalidate>
  <h2>Send an enquiry</h2>
  <p class="muted small">Your enquiry is sent by email to our team. Nothing is stored on this website.</p>
  <div class="row"><label>Name<input name="name" required autocomplete="name"></label><label>Company / vessel<input name="company" autocomplete="organization"></label></div>
  <div class="row"><label>Email<input type="email" name="email" required autocomplete="email"></label><label>Phone (optional)<input type="tel" name="phone" autocomplete="tel"></label></div>
  <div class="row"><label>Enquiry type<select name="type"><option value="sales">Sales / quotation</option><option value="info">General enquiry</option></select></label>
  <label>Product category<select name="category"><option value="">Select (optional)</option>{opts}<option>Other</option></select></label></div>
  <div class="row three"><label>Make / brand<input name="make"></label><label>Part number / model<input name="part"></label><label>Quantity<input name="qty" type="number" min="1"></label></div>
  <label>Message<textarea name="message" rows="5" required placeholder="Requirement details, delivery port or site, urgency..."></textarea></label>
  {consent("")}
  <p class="form-error" role="alert" hidden></p>
  <button class="btn btn-primary" type="submit">Send enquiry</button>
  {FALLBACK}
 </form>
 </div></section>''')

    build_legal()

    # 404
    page("404.html", "Page not found", "The page you are looking for does not exist.",
         '<section class="section notfound"><div class="wrap"><p class="kicker">404</p><h1>Page not found</h1><p class="lead">The page may have moved. Try our products or contact us.</p><p><a class="btn btn-primary" href="index.html">Back to home</a> <a class="btn btn-outline" href="products.html">View products</a></p></div></section>', active="", noindex=True)
    s = open(os.path.join(ROOT, "404.html")).read()
    s = re.sub(r'(href|src)="(?!https?:|mailto:|tel:|#|/)([^"]+)"', r'\1="/\2"', s)
    open(os.path.join(ROOT, "404.html"), "w").write(s)

    pages = ["", "products.html"] + [f"products/{c['key']}.html" for c in CATS] + ["services.html","about.html","contact.html","privacy.html","terms.html","disclaimer.html"]
    open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{C['site']}/{p}</loc></url>\n" for p in pages) + "</urlset>\n")
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {C['site']}/sitemap.xml\n")
    cname = os.path.join(ROOT, "CNAME")
    if C["use_custom_domain"]:
        open(cname, "w").write(C["site"].replace("https://", "") + "\n")
    elif os.path.exists(cname):
        os.remove(cname)
    open(os.path.join(ROOT, ".nojekyll"), "w").write("")

def legal(fname, title, desc, body):
    page(fname, title, desc, page_hero("Legal", title, f"Last updated: {C['updated']}", crumbs=[("index.html","Home"),(None,title)]) + f'<section class="section"><div class="wrap legal">{body}</div></section>', active="")

def build_legal():
    site_short = C["site"].replace("https://", "")
    addr = ", ".join(C["address"])
    legal("privacy.html", "Privacy Policy", f"How {CO} handles personal data under the Digital Personal Data Protection Act, 2023 and the Information Technology Act, 2000.", f'''
<p>This Privacy Policy explains how {CO} ("<b>we</b>", "<b>us</b>", "<b>our</b>") handles personal data when you visit <a href="{C['site']}">{site_short}</a> (the "<b>Website</b>") or contact us. We are the <b>Data Fiduciary</b> for the personal data described here. This policy follows the Digital Personal Data Protection Act, 2023 ("<b>DPDP Act</b>") and the rules made under it, the Information Technology Act, 2000, and the Information Technology (Reasonable Security Practices and Procedures and Sensitive Personal Data or Information) Rules, 2011, to the extent applicable.</p>

<h2>1. Summary</h2>
<ul>
<li>The Website is a static information site. It has <b>no user accounts, no payments, no analytics and no advertising trackers</b>, and it does not set cookies.</li>
<li>Fonts and images are served from our own website; no third-party content is loaded when you browse.</li>
<li>We only receive personal data you choose to send us by email, phone or WhatsApp.</li>
<li>We use it to reply to you and to do business with you. We do not sell it.</li>
</ul>

<h2>2. Personal data we collect</h2>
<ul>
<li><b>Enquiries:</b> the enquiry and RFQ forms prepare an email that is sent from your own email account. We receive your name, email address and whatever else you include, such as company or vessel name, phone number, part numbers and requirement details.</li>
<li><b>Phone and WhatsApp:</b> if you call or message us, we receive your phone number, name and the content of your messages. WhatsApp is operated by WhatsApp LLC (Meta), which processes messages under its own privacy policy.</li>
<li><b>Business records:</b> if you become a customer or supplier, we keep contact, billing, shipping and tax details (such as GSTIN) needed for quotations, invoices and deliveries.</li>
<li><b>Hosting logs:</b> the Website is hosted on GitHub Pages (GitHub, Inc.). GitHub may log visitors' IP addresses for security and service operation. We do not receive or use these logs. See the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener" target="_blank">GitHub General Privacy Statement</a>.</li>
</ul>
<p>We do not ask for sensitive personal data such as passwords, financial account details, health or biometric information. Please do not send it to us.</p>

<h2>3. Purposes and legal basis</h2>
<table><thead><tr><th>Purpose</th><th>Basis under the DPDP Act</th></tr></thead><tbody>
<tr><td>Responding to enquiries and preparing quotations</td><td>Your consent, and data you voluntarily provide for that purpose (Section 7(a))</td></tr>
<tr><td>Processing orders, invoicing, shipping and after-sales support</td><td>Your consent and the specified purpose for which you provided the data</td></tr>
<tr><td>Meeting tax, accounting, customs and other legal obligations</td><td>Compliance with law (Section 7)</td></tr>
<tr><td>Keeping our systems and the Website secure</td><td>Legitimate uses permitted by law</td></tr>
</tbody></table>
<p>We do not send marketing messages unless you ask for them, and you can opt out at any time.</p>

<h2>4. Sharing</h2>
<p>We share personal data only where needed: with service providers acting for us (such as our email provider, logistics and courier companies, banks and accountants), with manufacturers or suppliers when needed to fulfil your order, and with authorities when required by law. Our service providers must protect your data and use it only on our instructions.</p>

<h2>5. Transfers outside India</h2>
<p>Our hosting provider and some service providers (such as email and messaging services) may store or process data outside India. Such transfers follow the DPDP Act and any restrictions notified by the Government of India.</p>

<h2>6. Retention</h2>
<p>We keep enquiry emails and messages as long as needed to respond and follow up, generally no longer than 24 months after our last communication unless a business relationship follows. Transaction records are kept for the periods required by tax and company law (for example the Central Goods and Services Tax Act, 2017 and the Companies Act, 2013), then deleted or anonymised.</p>

<h2>7. Security</h2>
<p>We use reasonable security practices, including access controls and multi-factor authentication on our email accounts where available, and HTTPS on the Website. No method of transmission or storage is completely secure. If a personal data breach occurs, we will inform affected persons and the Data Protection Board of India as required by law.</p>

<h2>8. Your rights</h2>
<p>Under the DPDP Act you may:</p>
<ul>
<li>ask for a summary of the personal data we hold about you and how we process it;</li>
<li>ask us to correct, complete, update or erase your personal data;</li>
<li>withdraw consent at any time (this does not affect processing already done, and we may keep data where the law requires);</li>
<li>have your grievances addressed; and</li>
<li>nominate another person to exercise your rights in case of death or incapacity.</li>
</ul>
<p>Email <a href="mailto:{C['info']}">{C['info']}</a> with the subject "Data Request". We may ask you to verify your identity and will respond within the time required by law.</p>

<h2>9. Children</h2>
<p>The Website is meant for businesses and professionals. We do not knowingly collect personal data from anyone under 18. If you believe a child has sent us personal data, contact us and we will delete it.</p>

<h2>10. Cookies</h2>
<p>The Website does not use cookies, analytics, social media plugins, embedded maps or third-party fonts. If this changes, we will update this policy and, where required, ask for your consent first.</p>

<h2 id="grievance">11. Grievance Officer</h2>
<p>In accordance with the Information Technology Act, 2000, the rules made under it, and the DPDP Act, our Grievance Officer is:</p>
<address>
<b>Name:</b> {C['grievance_name']}<br>
<b>Designation:</b> {C['grievance_title']}<br>
<b>Email:</b> <a href="mailto:{C['info']}">{C['info']}</a><br>
<b>Address:</b> {CO}, {addr}
</address>
<p>We will acknowledge complaints within 24 hours and aim to resolve them within 15 days. If you are not satisfied with our response, you may approach the Data Protection Board of India.</p>

<h2>12. Changes</h2>
<p>We may update this policy from time to time. The date at the top shows when it was last changed.</p>
''')

    legal("terms.html", "Terms of Use", f"Terms governing the use of the {CO} website.", f'''
<p>These Terms of Use ("<b>Terms</b>") apply to your use of <a href="{C['site']}">{site_short}</a> (the "<b>Website</b>"), operated by {CO} ("<b>we</b>", "<b>us</b>"). By using the Website you agree to these Terms. If you do not agree, please do not use the Website. These Terms are an electronic record under the Information Technology Act, 2000 and do not require a signature.</p>

<h2>1. About the Website</h2>
<p>The Website gives general information about our products and services. It is not an online store, and no contract is formed through the Website.</p>

<h2>2. Quotations and orders</h2>
<p>Product listings, descriptions and brand references are an invitation to enquire, not an offer to sell. Prices, availability, condition (new, new surplus or refurbished), specifications, lead times, warranty and delivery terms are set only in our written quotation and order confirmation, governed by our terms of sale at that time.</p>

<h2>3. Intellectual property</h2>
<p>Unless stated otherwise, the text, layout, graphics, photographs, logo and design of the Website belong to {CO} and are protected under the Copyright Act, 1957 and other applicable laws. You may view and print pages for your own business use. You may not copy, republish, modify or commercially use any part of the Website without our written permission.</p>
<p>Third-party names and trademarks belong to their respective owners. See our <a href="disclaimer.html">Disclaimer &amp; Trademark Notice</a>.</p>

<h2>4. Acceptable use</h2>
<p>You agree not to use the Website for any unlawful purpose, attempt unauthorised access to the Website or its hosting, introduce malware, or scrape or copy content in bulk. Such acts may be offences under the Information Technology Act, 2000.</p>

<h2>5. Accuracy and no warranty</h2>
<p>We try to keep information accurate and current, but the Website is provided "as is" and "as available" without warranties of any kind, to the extent permitted by law. Technical information is general guidance only. Always confirm suitability, compatibility and safety for your application with a qualified engineer and the equipment manufacturer.</p>

<h2>6. Limitation of liability</h2>
<p>To the maximum extent permitted by law, {CO} is not liable for any indirect, incidental or consequential loss, or loss of profit, data or business, arising from use of or reliance on the Website. Nothing in these Terms limits liability that cannot be limited under Indian law.</p>

<h2>7. Third-party services and links</h2>
<p>The Website links to third-party services such as WhatsApp, Gmail and Outlook.com, and to other websites. We do not control them and are not responsible for their content or privacy practices.</p>

<h2>8. Export control and compliance</h2>
<p>Some products may be subject to export control, customs or sanctions laws of India and other countries, including India's SCOMET list. Customers must provide accurate end-use and destination information. We may refuse or cancel any order that would breach applicable law.</p>

<h2>9. Privacy</h2>
<p>Our <a href="privacy.html">Privacy Policy</a> explains how we handle personal data.</p>

<h2>10. Governing law and jurisdiction</h2>
<p>These Terms are governed by the laws of India. Subject to any applicable consumer protection law, the courts at {C['city']}, India have exclusive jurisdiction over any dispute arising from these Terms or the Website.</p>

<h2>11. Changes</h2>
<p>We may change these Terms at any time by posting the updated version on this page.</p>

<h2>12. Contact</h2>
<p>Questions about these Terms: <a href="mailto:{C['info']}">{C['info']}</a>. Grievances: see the <a href="privacy.html#grievance">Grievance Officer</a> details.</p>
''')

    legal("disclaimer.html", "Disclaimer & Trademark Notice", f"Trademark notice and legal disclaimer for {CO}.", f'''
<h2 id="trademarks">1. Trademark notice</h2>
<p>All product names, company names, logos and brands mentioned on this Website are trademarks or registered trademarks of their respective owners, including:</p>
<ul>
<li><b>Siemens</b>, <b>SIMATIC</b> and <b>WinCC</b>: Siemens AG.</li>
<li><b>GE</b>: General Electric Company. <b>CIMPLICITY</b>: its respective owner (GE Vernova or its affiliates).</li>
<li><b>Allen-Bradley</b>: Rockwell Automation, Inc.</li>
<li><b>Pro-face</b>: Schneider Electric Japan Holdings Ltd. or its affiliates.</li>
<li><b>Hakko</b> / <b>MONITOUCH</b>: Fuji Electric Co., Ltd. or its affiliates.</li>
<li><b>Wonderware</b>: AVEVA Group Limited or its affiliates.</li>
<li><b>Mitel</b>: Mitel Networks Corporation.</li>
<li><b>Alcatel-Lucent</b>: Nokia, used under licence by Alcatel-Lucent Enterprise.</li>
<li><b>NEC</b>: NEC Corporation.</li>
<li><b>WhatsApp</b>: WhatsApp LLC. <b>Gmail</b>: Google LLC. <b>Outlook</b>: Microsoft Corporation.</li>
</ul>
<p>These names are used only to describe the products and systems we can supply or support (nominative use). This does not mean that {CO} is affiliated with, sponsored or endorsed by, or an authorised distributor, dealer or service partner of any of these companies, unless we expressly state so in writing. We do not use manufacturers' logos on this Website.</p>

<h2>2. Photographs</h2>
<p>Photographs on this Website are illustrative. They do not show specific products we sell, and they do not depict any manufacturer's branded equipment.</p>

<h2>3. Products and warranty</h2>
<p>Unless a quotation states otherwise, products we supply may be new, new surplus or refurbished, and may be sourced from channels other than the manufacturer's authorised network. In such cases the manufacturer's warranty may not apply; the warranty that applies is the one stated in our quotation.</p>

<h2>4. Technical information</h2>
<p>Information on this Website is general and is not professional engineering advice. Electrical, fire, gas and alarm systems are safety-critical. Installation, modification and commissioning must be carried out by qualified personnel in line with manufacturer instructions, classification society rules, SOLAS and other applicable codes.</p>

<h2>5. Copyright</h2>
<p>&copy; {C['year']} {CO}. All rights reserved. The content of this Website is original work of {CO} and is protected under the Copyright Act, 1957. If you believe any material here infringes your rights, write to <a href="mailto:{C['info']}">{C['info']}</a> with details of the material and your claim, and we will review it promptly.</p>

<h2>6. External links</h2>
<p>Links to third-party websites and services are provided for convenience. We are not responsible for their content.</p>
''')

if __name__ == "__main__":
    build()
    print("Site built.")
