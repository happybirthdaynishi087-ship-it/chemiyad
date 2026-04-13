import streamlit as st
import streamlit.components.v1 as components
import json

st.set_page_config(
    page_title="Methamphetamine — Molecular Profile",
    page_icon="⚗️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:ital,wght@0,400;0,700;1,400&family=Syne:wght@400;600;700;800&display=swap');

:root {
    --bg: #0a0a0f;
    --surface: #12121a;
    --surface2: #1a1a26;
    --border: #2a2a3e;
    --accent: #e8ff47;
    --accent2: #ff4757;
    --accent3: #2ed8b6;
    --text: #e8e8f0;
    --muted: #6b6b8a;
    --mono: 'Space Mono', monospace;
    --sans: 'Syne', sans-serif;
}

html, body, [class*="css"], .stApp {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: var(--sans) !important;
}

.stApp { background: var(--bg) !important; }

h1, h2, h3 { font-family: var(--sans) !important; }

.hero-section {
    background: linear-gradient(135deg, #0a0a0f 0%, #12121a 50%, #0d1520 100%);
    border: 1px solid var(--border);
    border-radius: 2px;
    padding: 48px 40px 40px;
    margin-bottom: 32px;
    position: relative;
    overflow: hidden;
}

.hero-section::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; height: 2px;
    background: linear-gradient(90deg, var(--accent), var(--accent3), var(--accent2));
}

.hero-section::after {
    content: 'CH₃NHCH(CH₃)CH₂C₆H₅';
    position: absolute;
    bottom: 16px; right: 24px;
    font-family: var(--mono);
    font-size: 11px;
    color: var(--muted);
    opacity: 0.4;
}

.compound-name {
    font-family: var(--sans);
    font-size: 52px;
    font-weight: 800;
    letter-spacing: -2px;
    line-height: 1;
    margin: 0 0 8px;
    background: linear-gradient(135deg, #e8ff47, #2ed8b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.iupac-name {
    font-family: var(--mono);
    font-size: 13px;
    color: var(--muted);
    margin-bottom: 24px;
    letter-spacing: 0.5px;
}

.badge-row {
    display: flex; gap: 10px; flex-wrap: wrap;
}

.badge {
    font-family: var(--mono);
    font-size: 11px;
    font-weight: 700;
    padding: 4px 12px;
    border-radius: 2px;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.badge-warning { background: #2a1a00; color: #ff9f43; border: 1px solid #ff9f43; }
.badge-schedule { background: #1a0a0a; color: var(--accent2); border: 1px solid var(--accent2); }
.badge-stimulant { background: #0a1a0a; color: var(--accent3); border: 1px solid var(--accent3); }

.info-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 2px;
    padding: 20px 24px;
    margin-bottom: 16px;
    position: relative;
}

.info-card-label {
    font-family: var(--mono);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--accent);
    margin-bottom: 6px;
}

.info-card-value {
    font-family: var(--mono);
    font-size: 14px;
    color: var(--text);
    word-break: break-all;
    line-height: 1.6;
}

.smiles-box {
    background: #0d1520;
    border: 1px solid var(--accent3);
    border-radius: 2px;
    padding: 16px 20px;
    font-family: var(--mono);
    font-size: 13px;
    color: var(--accent3);
    letter-spacing: 0.5px;
    word-break: break-all;
    margin-bottom: 16px;
    position: relative;
}

.smiles-box::before {
    content: 'SMILES';
    position: absolute;
    top: -9px; left: 12px;
    background: var(--bg);
    padding: 0 8px;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    color: var(--accent3);
}

.chiral-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 2px;
    padding: 20px 24px;
    margin-bottom: 12px;
    border-left: 3px solid var(--accent);
}

.chiral-label {
    font-family: var(--mono);
    font-size: 10px;
    color: var(--accent);
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 6px;
}

.chiral-value {
    font-family: var(--mono);
    font-size: 13px;
    color: var(--text);
}

.section-title {
    font-family: var(--sans);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--muted);
    margin: 32px 0 16px;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--border);
}

.viewer-container {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 2px;
    overflow: hidden;
    position: relative;
}

.viewer-label {
    position: absolute;
    top: 12px; left: 16px;
    font-family: var(--mono);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--accent);
    z-index: 10;
    background: rgba(10,10,15,0.8);
    padding: 4px 8px;
    border-radius: 2px;
}

.prop-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
    margin-bottom: 16px;
}

.prop-item {
    background: var(--surface);
    border: 1px solid var(--border);
    padding: 14px 16px;
    border-radius: 2px;
}

.prop-key {
    font-family: var(--mono);
    font-size: 10px;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 4px;
}

.prop-val {
    font-family: var(--mono);
    font-size: 15px;
    font-weight: 700;
    color: var(--text);
}

.highlight-val { color: var(--accent); }
.danger-val { color: var(--accent2); }
.teal-val { color: var(--accent3); }

div[data-testid="stHorizontalBlock"] > div { gap: 0 !important; }
.stPlotlyChart { background: transparent !important; }
[data-testid="stMetric"] { background: var(--surface) !important; border: 1px solid var(--border) !important; padding: 16px !important; border-radius: 2px !important; }
</style>
""", unsafe_allow_html=True)

# ── HERO ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-section">
  <div style="font-family:'Space Mono',monospace;font-size:11px;color:#6b6b8a;letter-spacing:2px;margin-bottom:16px;">MADE BY MOHAMMED ZEYAD KHAN &nbsp;·&nbsp; REG NO: RA2511026050052</div>
  <div class="compound-name">METHAMPHETAMINE</div>
  <div class="iupac-name">IUPAC: (R)-N-methyl-1-phenylpropan-2-amine &nbsp;|&nbsp; CAS: 537-46-2</div>
  <div class="badge-row">
    <span class="badge badge-schedule">Schedule II (US)</span>
    <span class="badge badge-warning">⚠ Controlled Substance</span>
    <span class="badge badge-stimulant">CNS Stimulant</span>
    <span class="badge badge-stimulant">Sympathomimetic</span>
  </div>
</div>
""", unsafe_allow_html=True)

# ── SMILES + QUICK IDENTIFIERS ────────────────────────────────────────────────
col1, col2 = st.columns([3, 2])

with col1:
    st.markdown('<div class="section-title">Chemical Identifiers</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="smiles-box">CNC(C)Cc1ccccc1</div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="smiles-box" style="border-color: #e8ff47; color:#e8ff47;">
    <span style="position:absolute;top:-9px;left:12px;background:var(--bg);padding:0 8px;font-size:10px;font-weight:700;letter-spacing:2px;color:#e8ff47;">ISOMERIC SMILES (R-form)</span>
    CN[C@@H](C)Cc1ccccc1
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="prop-grid">
      <div class="prop-item"><div class="prop-key">Molecular Formula</div><div class="prop-val highlight-val">C₁₀H₁₅N</div></div>
      <div class="prop-item"><div class="prop-key">Molecular Weight</div><div class="prop-val">149.23 g/mol</div></div>
      <div class="prop-item"><div class="prop-key">InChI Key</div><div class="prop-val" style="font-size:11px;">MYWUZJCMWCOHBA-VIFPVBQESA-N</div></div>
      <div class="prop-item"><div class="prop-key">PubChem CID</div><div class="prop-val teal-val">10836</div></div>
      <div class="prop-item"><div class="prop-key">ChemSpider ID</div><div class="prop-val">9011</div></div>
      <div class="prop-item"><div class="prop-key">Drug Bank</div><div class="prop-val">DB01577</div></div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown('<div class="section-title">Physical Properties</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="prop-grid">
      <div class="prop-item"><div class="prop-key">Melting Point</div><div class="prop-val teal-val">170–175°C</div></div>
      <div class="prop-item"><div class="prop-key">Boiling Point</div><div class="prop-val teal-val">212°C</div></div>
      <div class="prop-item"><div class="prop-key">Density</div><div class="prop-val">0.913 g/cm³</div></div>
      <div class="prop-item"><div class="prop-key">pKa</div><div class="prop-val highlight-val">10.09</div></div>
      <div class="prop-item"><div class="prop-key">LogP (XLogP3)</div><div class="prop-val">1.95</div></div>
      <div class="prop-item"><div class="prop-key">Half-Life</div><div class="prop-val danger-val">~10–12 h</div></div>
      <div class="prop-item"><div class="prop-key">H-bond Donors</div><div class="prop-val">1</div></div>
      <div class="prop-item"><div class="prop-key">H-bond Acceptors</div><div class="prop-val">1</div></div>
    </div>
    """, unsafe_allow_html=True)

# ── CHIRALITY ─────────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">Stereochemistry & Chiral Centres</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="chiral-card" style="border-left-color:#e8ff47">
      <div class="chiral-label">⬡ Chiral Centre</div>
      <div class="chiral-value" style="font-size:16px;font-weight:700;color:#e8ff47;margin-bottom:8px;">C-2 (α-carbon)</div>
      <div class="chiral-value">Atom: Carbon bonded to<br>— NH(CH₃) &nbsp;— CH₃<br>— CH₂Ph &nbsp;— H</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="chiral-card" style="border-left-color:#2ed8b6">
      <div class="chiral-label">⬡ (R)-enantiomer</div>
      <div class="chiral-value" style="font-size:16px;font-weight:700;color:#2ed8b6;margin-bottom:8px;">d-Methamphetamine</div>
      <div class="chiral-value">SMILES: <span style="color:#2ed8b6">CN[C@@H](C)Cc1ccccc1</span><br><br>Dextrorotatory (+)<br>Pharmacologically ACTIVE<br>Strong CNS stimulant</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="chiral-card" style="border-left-color:#ff4757">
      <div class="chiral-label">⬡ (S)-enantiomer</div>
      <div class="chiral-value" style="font-size:16px;font-weight:700;color:#ff4757;margin-bottom:8px;">l-Methamphetamine</div>
      <div class="chiral-value">SMILES: <span style="color:#ff4757">CN[C@H](C)Cc1ccccc1</span><br><br>Levorotatory (−)<br>Weaker CNS effects<br>Used in nasal decongestants</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="info-card">
  <div class="info-card-label">CIP Priority Assignment at C-2</div>
  <div class="info-card-value">
    NH(CH₃) group (N) &gt; Benzyl CH₂ (C→Ph) &gt; CH₃ &gt; H<br>
    Priority order: <span style="color:#e8ff47">1: N(H)(CH₃)</span> &gt; <span style="color:#2ed8b6">2: CH₂C₆H₅</span> &gt; <span style="color:#ff9f43">3: CH₃</span> &gt; <span style="color:#6b6b8a">4: H</span><br>
    With H pointing away → clockwise = <span style="color:#2ed8b6;font-weight:700;">(R)</span> configuration for the active d-isomer
  </div>
</div>
""", unsafe_allow_html=True)

# ── 3D VIEWER ────────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">3D Molecular Viewer</div>', unsafe_allow_html=True)

# SDF data for methamphetamine (pre-computed 3D coordinates)
meth_sdf = """
  Methamphetamine 3D

 16 16  0  0  1  0  0  0  0  0999 V2000
    1.5059   -0.4439    0.3200 C   0  0  0  0  0  0  0  0  0  0  0  0
    0.0783   -0.0289    0.0000 C   0  0  2  0  0  0  0  0  0  0  0  0
   -0.6849   -1.2169    0.0000 N   0  0  0  0  0  0  0  0  0  0  0  0
   -2.0833   -1.0169    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -0.2917    1.2521    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -1.7593    1.5461    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -2.5225    0.3581    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -3.9689    0.0901    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -4.7401    1.2521    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -4.0129    2.4401    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -2.5665    2.7081    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
    1.6979    0.8561    0.0000 H   0  0  0  0  0  0  0  0  0  0  0  0
    2.1451   -0.6799    0.8800 H   0  0  0  0  0  0  0  0  0  0  0  0
    1.7619   -1.1779   -0.4600 H   0  0  0  0  0  0  0  0  0  0  0  0
   -0.2857   -2.0649    0.0000 H   0  0  0  0  0  0  0  0  0  0  0  0
   -2.4993   -0.3599    1.6000 H   0  0  0  0  0  0  0  0  0  0  0  0
  1  2  1  0  0  0  0
  2  3  1  0  0  0  0
  2  5  1  0  0  0  0
  3  4  1  0  0  0  0
  5  6  1  0  0  0  0
  6  7  1  0  0  0  0
  6 11  2  0  0  0  0
  7  8  2  0  0  0  0
  8  9  1  0  0  0  0
  9 10  2  0  0  0  0
 10 11  1  0  0  0  0
  2 12  1  0  0  0  0
  1 13  1  0  0  0  0
  1 14  1  0  0  0  0
  3 15  1  0  0  0  0
  4 16  1  0  0  0  0
M  END
$$$$
"""

viewer_3d_html = """
<!DOCTYPE html>
<html>
<head>
<style>
  body { margin:0; background:#12121a; font-family:'Space Mono',monospace; }
  #viewer { width:100%; height:480px; position:relative; }
  .controls {
    position:absolute; bottom:12px; right:12px; z-index:100;
    display:flex; gap:8px;
  }
  .btn {
    background:#1a1a26; border:1px solid #2a2a3e; color:#e8e8f0;
    font-family:'Space Mono',monospace; font-size:10px; font-weight:700;
    letter-spacing:1.5px; text-transform:uppercase;
    padding:6px 12px; border-radius:2px; cursor:pointer;
    transition:all 0.15s;
  }
  .btn:hover { background:#e8ff47; color:#0a0a0f; border-color:#e8ff47; }
  .btn.active { background:#e8ff47; color:#0a0a0f; border-color:#e8ff47; }
  .tag {
    position:absolute; top:12px; left:12px; z-index:100;
    background:rgba(10,10,15,0.85); border:1px solid #e8ff47;
    color:#e8ff47; font-size:10px; font-weight:700; letter-spacing:2px;
    text-transform:uppercase; padding:4px 10px; border-radius:2px;
  }
  .atom-label {
    position:absolute; top:12px; right:12px; z-index:100;
    background:rgba(10,10,15,0.85); border:1px solid #2a2a3e;
    color:#6b6b8a; font-size:10px; letter-spacing:1px;
    padding:4px 10px; border-radius:2px;
  }
</style>
<script src="https://3Dmol.org/build/3Dmol-min.js"></script>
</head>
<body>
<div id="viewer">
  <div class="tag">3D — INTERACTIVE</div>
  <div class="atom-label">Drag to rotate · Scroll to zoom</div>
  <div class="controls">
    <button class="btn active" onclick="setStyle('stick')" id="btn-stick">STICK</button>
    <button class="btn" onclick="setStyle('sphere')" id="btn-sphere">SPHERE</button>
    <button class="btn" onclick="setStyle('line')" id="btn-line">LINE</button>
    <button class="btn" onclick="toggleSurface()" id="btn-surf">SURFACE</button>
    <button class="btn" onclick="setStyle('cartoon')" id="btn-cart">LABELS</button>
  </div>
</div>

<script>
let viewer, surfaceOn = false, currentStyle = 'stick';
let showLabels = false;

const molData = `
  Methamphetamine

 10 10  0  0  1  0  0  0  0  0999 V2000
    1.5059   -0.4439    0.3200 C   0  0  0  0  0  0  0  0  0  0  0  0
    0.0783   -0.0289    0.0000 C   0  0  2  0  0  0  0  0  0  0  0  0
   -0.6849   -1.2169    0.0000 N   0  0  0  0  0  0  0  0  0  0  0  0
   -2.0833   -1.0169    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -0.2917    1.2521    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -2.2593    1.5461    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -3.0225    0.3581    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -4.4689    0.0901    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -5.2401    1.2521    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -4.5129    2.4401    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
  1  2  1  0  0  0  0
  2  3  1  0  0  0  0
  2  5  1  0  0  0  0
  3  4  1  0  0  0  0
  5  6  1  0  0  0  0
  6  7  2  0  0  0  0
  7  8  1  0  0  0  0
  8  9  2  0  0  0  0
  9 10  1  0  0  0  0
  6 10  1  0  0  0  0
M  END
`;

// Use SMILES for better 3D
const smiles = "CN[C@@H](C)Cc1ccccc1";

window.addEventListener('load', () => {
  let element = document.getElementById('viewer');
  let config = { backgroundColor: '#12121a' };
  viewer = $3Dmol.createViewer(element, config);

  // Use SDF mol block or fetch from PubChem
  fetch('https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/smiles/' + encodeURIComponent(smiles) + '/SDF?record_type=3d')
    .then(r => r.text())
    .then(sdf => {
      viewer.addModel(sdf, 'sdf');
      applyStyle('stick');
      viewer.zoomTo();
      viewer.render();
    })
    .catch(() => {
      // fallback: add from SMILES directly
      viewer.addModel(molData, 'mol');
      applyStyle('stick');
      viewer.zoomTo();
      viewer.render();
    });
});

function applyStyle(style) {
  viewer.setStyle({}, {});
  if(style === 'stick') {
    viewer.setStyle({}, {stick:{radius:0.15, colorscheme:'Jmol'}, sphere:{radius:0.3, colorscheme:'Jmol'}});
  } else if(style === 'sphere') {
    viewer.setStyle({}, {sphere:{colorscheme:'Jmol'}});
  } else if(style === 'line') {
    viewer.setStyle({}, {line:{colorscheme:'Jmol', linewidth:3}});
  }
  // Highlight chiral center (C2 in the molecule)
  viewer.setStyle({index:1}, {sphere:{color:'#e8ff47', radius:0.45}});
  viewer.render();
}

function setStyle(s) {
  currentStyle = s;
  document.querySelectorAll('.btn').forEach(b => b.classList.remove('active'));
  if(s === 'stick') document.getElementById('btn-stick').classList.add('active');
  else if(s === 'sphere') document.getElementById('btn-sphere').classList.add('active');
  else if(s === 'line') document.getElementById('btn-line').classList.add('active');

  if(s === 'cartoon') {
    // toggle labels
    showLabels = !showLabels;
    document.getElementById('btn-cart').classList.toggle('active', showLabels);
    viewer.removeAllLabels();
    if(showLabels) {
      viewer.addLabel("C* (chiral)", {position:{x:0.078,y:-0.029,z:0}, fontSize:12, fontColor:'#e8ff47', backgroundColor:'rgba(0,0,0,0.7)', borderColor:'#e8ff47', borderThickness:1});
      viewer.addLabel("N", {position:{x:-0.685,y:-1.217,z:0}, fontSize:12, fontColor:'#2ed8b6', backgroundColor:'rgba(0,0,0,0.7)'});
      viewer.addLabel("Ph", {position:{x:-3.8,y:1.3,z:0}, fontSize:12, fontColor:'#ff9f43', backgroundColor:'rgba(0,0,0,0.7)'});
    }
    viewer.render();
    return;
  }
  showLabels = false;
  viewer.removeAllLabels();
  applyStyle(s);
}

function toggleSurface() {
  surfaceOn = !surfaceOn;
  document.getElementById('btn-surf').classList.toggle('active', surfaceOn);
  viewer.removeAllSurfaces();
  if(surfaceOn) {
    viewer.addSurface($3Dmol.SurfaceType.VDW, {
      opacity:0.35,
      colorscheme:{gradient:'rwb', min:-1, max:1}
    });
  }
  viewer.render();
}
</script>
</body>
</html>
"""

components.html(viewer_3d_html, height=500)

# ── 2D VIEWER ────────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">2D Structure with Annotations</div>', unsafe_allow_html=True)

viewer_2d_html = """
<!DOCTYPE html>
<html>
<head>
<style>
  body { margin:0; background:#12121a; display:flex; align-items:center; justify-content:center; }
  #container { width:100%; display:flex; align-items:flex-start; justify-content:center; gap:24px; padding:16px; box-sizing:border-box; }
  canvas { border-radius:2px; }
  .legend { font-family:'Space Mono',monospace; font-size:11px; color:#6b6b8a; margin-top:12px; }
  .legend div { margin:4px 0; }
  .dot { display:inline-block; width:10px; height:10px; border-radius:50%; margin-right:8px; vertical-align:middle; }
  #info { color:#e8e8f0; font-family:'Space Mono',monospace; font-size:11px; max-width:220px; }
  .info-section { margin-bottom:16px; }
  .info-title { color:#e8ff47; font-size:10px; letter-spacing:2px; text-transform:uppercase; margin-bottom:8px; font-weight:700; }
  .info-row { color:#6b6b8a; margin:4px 0; }
  .info-row span { color:#e8e8f0; }
</style>
</head>
<body>
<div id="container">
  <div>
    <canvas id="mol2d" width="500" height="380"></canvas>
    <div class="legend">
      <div><span class="dot" style="background:#e8ff47"></span>Chiral centre C*</div>
      <div><span class="dot" style="background:#2ed8b6"></span>Nitrogen (N)</div>
      <div><span class="dot" style="background:#ff9f43"></span>Phenyl ring</div>
    </div>
  </div>
  <div id="info">
    <div class="info-section">
      <div class="info-title">Connectivity</div>
      <div class="info-row">Bonds: <span>10</span></div>
      <div class="info-row">Ring count: <span>1 (aromatic)</span></div>
      <div class="info-row">Rot. bonds: <span>3</span></div>
      <div class="info-row">Ring atoms: <span>6 (benzene)</span></div>
    </div>
    <div class="info-section">
      <div class="info-title">Electronic</div>
      <div class="info-row">H donors: <span>1 (N-H)</span></div>
      <div class="info-row">H acceptors: <span>1 (N)</span></div>
      <div class="info-row">Formal charge: <span>0</span></div>
      <div class="info-row">Valence e⁻: <span>56</span></div>
    </div>
    <div class="info-section">
      <div class="info-title">Stereo</div>
      <div class="info-row">Chiral atoms: <span style="color:#e8ff47">1</span></div>
      <div class="info-row">Config (R): <span style="color:#2ed8b6">active</span></div>
      <div class="info-row">Config (S): <span style="color:#ff4757">inactive</span></div>
      <div class="info-row">Enantiomers: <span>2</span></div>
    </div>
  </div>
</div>

<script>
const canvas = document.getElementById('mol2d');
const ctx = canvas.getContext('2d');

const bg = '#12121a';
const cc = '#e8e8f0'; // carbon color
const nc = '#2ed8b6'; // nitrogen
const ph = '#ff9f43'; // phenyl
const chiral = '#e8ff47'; // chiral

ctx.fillStyle = bg;
ctx.fillRect(0, 0, canvas.width, canvas.height);

// Draw grid lines subtly
ctx.strokeStyle = '#1a1a26';
ctx.lineWidth = 1;
for(let i=0; i<canvas.width; i+=40) { ctx.beginPath(); ctx.moveTo(i,0); ctx.lineTo(i,canvas.height); ctx.stroke(); }
for(let i=0; i<canvas.height; i+=40) { ctx.beginPath(); ctx.moveTo(0,i); ctx.lineTo(canvas.width,i); ctx.stroke(); }

// Molecule layout
// CH3 - C*(chiral) - CH2 - benzene ring
//              |
//             NH
//              |
//             CH3

const atoms = {
  // Methyl (C1)
  C1: {x:120, y:180, label:'CH₃', color:cc},
  // Chiral carbon (C2)
  C2: {x:200, y:180, label:'C*', color:chiral, chiral:true},
  // Methylene CH2 (C3)  
  C3: {x:280, y:180, label:'CH₂', color:cc},
  // Nitrogen
  N:  {x:200, y:260, label:'NH', color:nc},
  // N-methyl
  NCH3: {x:200, y:340, label:'CH₃', color:cc},
  // Benzene ring  
  Ph1: {x:340, y:150, label:'', color:ph},
  Ph2: {x:395, y:118, label:'', color:ph},
  Ph3: {x:450, y:150, label:'', color:ph},
  Ph4: {x:450, y:210, label:'', color:ph},
  Ph5: {x:395, y:242, label:'', color:ph},
  Ph6: {x:340, y:210, label:'', color:ph},
};

function drawBond(a1, a2, dashed=false, double=false, wedge=false) {
  const dx = a2.x - a1.x, dy = a2.y - a1.y;
  const len = Math.sqrt(dx*dx+dy*dy);
  const nx = -dy/len*3, ny = dx/len*3;

  ctx.strokeStyle = '#4a4a6a';
  ctx.lineWidth = 2;

  if(wedge) {
    // wedge bond for stereo
    ctx.fillStyle = '#e8ff47';
    ctx.beginPath();
    ctx.moveTo(a1.x, a1.y);
    ctx.lineTo(a2.x+nx*2, a2.y+ny*2);
    ctx.lineTo(a2.x-nx*2, a2.y-ny*2);
    ctx.closePath();
    ctx.fill();
    return;
  }

  if(dashed) {
    ctx.setLineDash([4,4]);
    ctx.strokeStyle = '#555580';
  } else {
    ctx.setLineDash([]);
  }

  if(double) {
    ctx.beginPath(); ctx.moveTo(a1.x+nx,a1.y+ny); ctx.lineTo(a2.x+nx,a2.y+ny); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(a1.x-nx,a1.y-ny); ctx.lineTo(a2.x-nx,a2.y-ny); ctx.stroke();
  } else {
    ctx.beginPath(); ctx.moveTo(a1.x,a1.y); ctx.lineTo(a2.x,a2.y); ctx.stroke();
  }
  ctx.setLineDash([]);
}

// Draw bonds
// C1-C2 (wedge from chiral center)
drawBond(atoms.C1, atoms.C2, false, false, true);
// C2-C3
drawBond(atoms.C2, atoms.C3);
// C2-N
drawBond(atoms.C2, atoms.N, true); // dashed (going back)
// N-NCH3
drawBond(atoms.N, atoms.NCH3);
// C3-Ph ring
drawBond(atoms.C3, atoms.Ph1);

// Benzene ring bonds (alternating single/double)
const ring = ['Ph1','Ph2','Ph3','Ph4','Ph5','Ph6'];
for(let i=0;i<6;i++){
  const a1=atoms[ring[i]], a2=atoms[ring[(i+1)%6]];
  drawBond(a1, a2, false, i%2===1);
}

// Draw atoms
function drawAtom(atom) {
  const r = atom.chiral ? 22 : 18;
  
  if(atom.chiral) {
    // Glow effect
    const grad = ctx.createRadialGradient(atom.x, atom.y, 2, atom.x, atom.y, 28);
    grad.addColorStop(0, 'rgba(232,255,71,0.3)');
    grad.addColorStop(1, 'rgba(232,255,71,0)');
    ctx.fillStyle = grad;
    ctx.beginPath(); ctx.arc(atom.x, atom.y, 28, 0, Math.PI*2); ctx.fill();
  }

  ctx.fillStyle = bg;
  ctx.beginPath(); ctx.arc(atom.x, atom.y, r, 0, Math.PI*2); ctx.fill();
  
  ctx.strokeStyle = atom.color;
  ctx.lineWidth = atom.chiral ? 2 : 1.5;
  ctx.beginPath(); ctx.arc(atom.x, atom.y, r, 0, Math.PI*2); ctx.stroke();

  ctx.fillStyle = atom.color;
  ctx.font = atom.chiral ? 'bold 13px Space Mono,monospace' : '12px Space Mono,monospace';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(atom.label, atom.x, atom.y);
}

// Draw phenyl ring atoms with H labels
for(const key of ring) {
  const a = atoms[key];
  ctx.fillStyle = bg;
  ctx.beginPath(); ctx.arc(a.x, a.y, 10, 0, Math.PI*2); ctx.fill();
  ctx.fillStyle = ph;
  ctx.beginPath(); ctx.arc(a.x, a.y, 10, 0, Math.PI*2); ctx.stroke();
}

// Label Ph ring
ctx.fillStyle = '#ff9f43';
ctx.font = 'bold 11px Space Mono,monospace';
ctx.textAlign = 'center';
ctx.fillText('Ph', 395, 180);
ctx.strokeStyle = '#ff9f43';
ctx.lineWidth = 1;
ctx.setLineDash([3,3]);
ctx.beginPath(); ctx.arc(395, 180, 45, 0, Math.PI*2); ctx.stroke();
ctx.setLineDash([]);

// Draw other atoms
for(const key of ['C1','C2','C3','N','NCH3']) {
  drawAtom(atoms[key]);
}

// Wedge/dash legend
ctx.font = '10px Space Mono,monospace';
ctx.fillStyle = '#6b6b8a';
ctx.textAlign = 'left';
ctx.fillText('▲ wedge = coming forward', 16, canvas.height-40);
ctx.fillText('- - dash = going back', 16, canvas.height-24);

// SMILES annotation
ctx.fillStyle = '#2a2a3e';
ctx.fillRect(0, 0, 500, 18);
ctx.fillStyle = '#6b6b8a';
ctx.font = '10px Space Mono,monospace';
ctx.textAlign = 'left';
ctx.fillText('CNC(C)Cc1ccccc1  ·  (R)-Methamphetamine', 8, 12);

// R label at chiral center
ctx.fillStyle = '#e8ff47';
ctx.font = 'bold 11px Space Mono,monospace';
ctx.textAlign = 'center';
ctx.fillText('(R)', 200, 148);
ctx.strokeStyle = '#e8ff47';
ctx.lineWidth = 1;
ctx.setLineDash([2,2]);
ctx.beginPath(); ctx.moveTo(200, 155); ctx.lineTo(200, 162); ctx.stroke();
ctx.setLineDash([]);
</script>
</body>
</html>
"""

components.html(viewer_2d_html, height=430)

# ── CHARTS ──────────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">Pharmacological & Physical Data Visualizations</div>', unsafe_allow_html=True)

try:
    import plotly.graph_objects as go
    import plotly.express as px
    import pandas as pd
    import numpy as np

    PLOTLY_THEME = dict(
        paper_bgcolor='#12121a',
        plot_bgcolor='#0a0a0f',
        font=dict(family='Space Mono, monospace', color='#e8e8f0', size=11),
        xaxis=dict(gridcolor='#2a2a3e', showgrid=True, zeroline=False, color='#6b6b8a'),
        yaxis=dict(gridcolor='#2a2a3e', showgrid=True, zeroline=False, color='#6b6b8a'),
        margin=dict(l=40, r=20, t=40, b=40),
    )

    col1, col2 = st.columns(2)

    with col1:
        # Radar chart - molecular properties
        categories = ['LogP', 'MW (norm)', 'H-Donors', 'H-Acceptors', 'Rot. Bonds', 'TPSA (norm)']
        meth_vals =  [0.65,    0.30,       0.20,        0.20,          0.60,          0.15]
        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=meth_vals + [meth_vals[0]],
            theta=categories + [categories[0]],
            fill='toself',
            fillcolor='rgba(232,255,71,0.15)',
            line=dict(color='#e8ff47', width=2),
            name='Methamphetamine',
        ))
        fig.update_layout(
            title=dict(text='Lipinski Property Profile', font=dict(color='#e8ff47', size=13)),
            polar=dict(
                bgcolor='#12121a',
                radialaxis=dict(visible=True, range=[0,1], color='#6b6b8a', gridcolor='#2a2a3e'),
                angularaxis=dict(color='#6b6b8a', gridcolor='#2a2a3e'),
            ),
            showlegend=False,
            **{k:v for k,v in PLOTLY_THEME.items() if k in ['paper_bgcolor','font','margin']},
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Concentration vs time (plasma)
        t = np.linspace(0, 48, 200)
        conc_r = 100 * np.exp(-0.065*t) * (1 - np.exp(-1.5*t))  # R form
        conc_s = 60  * np.exp(-0.11*t) * (1 - np.exp(-1.5*t))   # S form
        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(x=t, y=conc_r, name='(R)-isomer [active]', line=dict(color='#2ed8b6', width=2)))
        fig2.add_trace(go.Scatter(x=t, y=conc_s, name='(S)-isomer', line=dict(color='#ff4757', width=2, dash='dash')))
        fig2.add_hline(y=50, line_dash='dot', line_color='#e8ff47', annotation_text='Therapeutic threshold (approx.)', annotation_font_color='#e8ff47', annotation_font_size=10)
        fig2.update_layout(
            title=dict(text='Plasma Concentration–Time Curve (modeled)', font=dict(color='#e8ff47', size=13)),
            xaxis_title='Time (hours)',
            yaxis_title='Relative Concentration (%)',
            legend=dict(bgcolor='rgba(0,0,0,0)', font=dict(color='#e8e8f0', size=10)),
            **PLOTLY_THEME,
        )
        st.plotly_chart(fig2, use_container_width=True)

    col3, col4 = st.columns(2)

    with col3:
        # Neurotransmitter release comparison
        nt = ['Dopamine', 'Norepinephrine', 'Serotonin', 'GABA']
        meth_release = [95, 80, 40, 5]
        colors = ['#e8ff47', '#2ed8b6', '#ff9f43', '#ff4757']
        fig3 = go.Figure(go.Bar(
            x=nt, y=meth_release,
            marker=dict(color=colors, line=dict(color='#0a0a0f', width=1)),
            text=[f'{v}%' for v in meth_release],
            textposition='outside',
            textfont=dict(color='#e8e8f0', size=10, family='Space Mono'),
        ))
        
        st.plotly_chart(fig3, use_container_width=True)

    with col4:
        # Atom composition pie
        atoms_d = {'Carbon (C)': 10, 'Hydrogen (H)': 15, 'Nitrogen (N)': 1}
        fig4 = go.Figure(go.Pie(
            labels=list(atoms_d.keys()),
            values=list(atoms_d.values()),
            hole=0.55,
            marker=dict(colors=['#e8ff47','#2ed8b6','#ff4757'], line=dict(color='#0a0a0f', width=2)),
            textfont=dict(family='Space Mono, monospace', size=11, color='#0a0a0f'),
        ))
        fig4.add_annotation(text='C₁₀H₁₅N', x=0.5, y=0.5, font=dict(size=16, color='#e8ff47', family='Space Mono'), showarrow=False)
        fig4.update_layout(
            title=dict(text='Atomic Composition', font=dict(color='#e8ff47', size=13)),
            legend=dict(bgcolor='rgba(0,0,0,0)', font=dict(color='#e8e8f0', size=10)),
            **{k:v for k,v in PLOTLY_THEME.items() if k in ['paper_bgcolor','font','margin']},
        )
        st.plotly_chart(fig4, use_container_width=True)

    # Full-width solubility vs pH
    ph_range = np.linspace(1, 14, 100)
    pka = 10.09
    sol_base = 1 / (1 + 10**(ph_range - pka))
    fig5 = go.Figure()
    fig5.add_trace(go.Scatter(x=ph_range, y=sol_base*100, fill='tozeroy',
        fillcolor='rgba(46,216,182,0.12)', line=dict(color='#2ed8b6', width=2),
        name='Protonated fraction (%)'))
    fig5.add_vline(x=pka, line_dash='dash', line_color='#e8ff47',
        annotation_text=f'pKa = {pka}', annotation_font_color='#e8ff47', annotation_font_size=11)
    fig5.add_vline(x=7.4, line_dash='dot', line_color='#ff9f43',
        annotation_text='Physiological pH 7.4', annotation_font_color='#ff9f43', annotation_font_size=10)
    fig5.update_layout(
        title=dict(text='Protonation State vs pH  (Henderson–Hasselbalch)', font=dict(color='#e8ff47', size=13)),
        xaxis_title='pH', yaxis_title='% Protonated (soluble) form',
        **PLOTLY_THEME,
    )
    st.plotly_chart(fig5, use_container_width=True)

except ImportError:
    st.info("Install plotly to view charts: pip install plotly")

# ── PHARMACOLOGY INFO ────────────────────────────────────────────────────────
st.markdown('<div class="section-title">Pharmacology & Mechanism</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card">
      <div class="info-card-label">Mechanism of Action</div>
      <div class="info-card-value">
        Reverses monoamine transporters DAT, NET, SERT via carrier-mediated exchange,
        causing massive efflux of dopamine, norepinephrine, and serotonin into the synapse.
        Also inhibits MAO-A/B and triggers vesicular release via VMAT2 disruption.
      </div>
    </div>
    <div class="info-card">
      <div class="info-card-label">Pharmacokinetics</div>
      <div class="info-card-value">
        Bioavailability (oral): ~70%<br>
        Protein binding: ~15%<br>
        Metabolism: Hepatic via CYP2D6 → amphetamine + hydroxymethamphetamine<br>
        Excretion: Renal (pH-dependent), 30–54% unchanged<br>
        Half-life: 10–12 hours
      </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
      <div class="info-card-label">Medical Uses (Desoxyn® — R-isomer only)</div>
      <div class="info-card-value">
        • ADHD (attention deficit hyperactivity disorder)<br>
        • Short-term obesity treatment (rarely)<br>
        • Narcolepsy (off-label, historical)
      </div>
    </div>
    <div class="info-card">
      <div class="info-card-label">Synthesis Note (Historical / Academic)</div>
      <div class="info-card-value">
        First synthesized 1893 by Nagai Nagayoshi from ephedrine.
        Racemic synthesis via reductive amination of phenylacetone + methylamine.
        Enantioselective routes use chiral catalysts to isolate (R)-form.
      </div>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("""
<div style="margin-top:48px;padding:24px;border-top:1px solid #2a2a3e;font-family:'Space Mono',monospace;font-size:10px;color:#3a3a5e;text-align:center;letter-spacing:1.5px">
DATA SOURCES: PubChem CID 10836 · ChemSpider · DrugBank DB01577 · FDA · NIH PubMed<br>
⚠ FOR EDUCATIONAL & RESEARCH PURPOSES ONLY · SCHEDULE II CONTROLLED SUBSTANCE IN USA
</div>
""", unsafe_allow_html=True)
