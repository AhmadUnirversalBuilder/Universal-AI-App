import streamlit as st
import time, random, datetime
import pandas as pd
import numpy as np
import plotly.graph_objects as go

st.set_page_config(page_title="IRIS SUPREME", layout="wide",
                   initial_sidebar_state="expanded", page_icon="🔒")

# ═══════════════════════════════════════════════════════════════════════════════
# MASTER CSS
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@400;700;900&family=Inter:wght@300;400;600;800&display=swap');
*{box-sizing:border-box;}
html,body,[data-testid="stAppViewContainer"]{background:#000007!important;font-family:'Inter',sans-serif;}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#02020f 0%,#000510 100%)!important;border-right:1px solid #00FFCC22!important;}
[data-testid="stSidebar"] *{color:#fff;}
[data-testid="stMain"]{background:#000007;}

/* scrollbar */
::-webkit-scrollbar{width:4px;height:4px;}
::-webkit-scrollbar-track{background:#000;}
::-webkit-scrollbar-thumb{background:#00FFCC33;border-radius:4px;}

/* Buttons */
.stButton>button{width:100%;border-radius:6px;background:linear-gradient(135deg,#00FFCC,#007AFF 55%,#5B00FF);color:#000!important;font-weight:900;border:none;padding:.5rem 1rem;letter-spacing:.09em;font-size:.78rem;text-transform:uppercase;transition:all .2s;box-shadow:0 0 18px rgba(0,255,204,.12);}
.stButton>button:hover{transform:translateY(-1px);box-shadow:0 0 28px rgba(0,255,204,.3);color:#000!important;}

/* Inputs */
.stTextInput>div>div>input,.stTextArea textarea{background:#04040f!important;color:#00FFCC!important;border:1px solid #00FFCC18!important;border-radius:6px;font-family:'Share Tech Mono',monospace;font-size:.82rem;}
.stTextInput>div>div>input:focus,.stTextArea textarea:focus{border-color:#00FFCC66!important;box-shadow:0 0 14px #00FFCC11!important;}
.stTextArea textarea{min-height:320px!important;}

/* Metrics */
[data-testid="metric-container"]{background:linear-gradient(135deg,#02020e,#040415);border:1px solid #00FFCC1a;border-radius:10px;padding:.9rem;box-shadow:inset 0 1px 0 #00FFCC0d,0 4px 24px rgba(0,0,0,.7);transition:border-color .3s;}
[data-testid="metric-container"]:hover{border-color:#00FFCC44;}
[data-testid="metric-container"] label{color:#00FFCCaa!important;font-size:.66rem;letter-spacing:.2em;text-transform:uppercase;}
[data-testid="metric-container"] [data-testid="stMetricValue"]{color:#fff!important;font-size:1.55rem!important;font-weight:900;font-family:'Orbitron',monospace;}
[data-testid="metric-container"] [data-testid="stMetricDelta"]{color:#00FFCC!important;}

/* Tabs */
.stTabs [data-baseweb="tab-list"]{background:transparent;border-bottom:1px solid #00FFCC0d;gap:2px;}
.stTabs [data-baseweb="tab"]{background:transparent;color:#333;border-radius:6px 6px 0 0;font-weight:700;letter-spacing:.07em;font-size:.75rem;text-transform:uppercase;padding:.55rem 1rem;transition:color .2s;}
.stTabs [data-baseweb="tab"]:hover{color:#00FFCC66;}
.stTabs [aria-selected="true"]{background:linear-gradient(180deg,#00FFCC0a,transparent)!important;color:#00FFCC!important;border-bottom:2px solid #00FFCC!important;}

/* Misc */
.stCode,code{background:#030310!important;border:1px solid #00FFCC0d;border-radius:6px;color:#00FFCC!important;font-family:'Share Tech Mono',monospace;}
hr{border-color:#08081a;}
.stSpinner>div{border-top-color:#00FFCC!important;}
.stSelectbox>div>div{background:#04040f!important;color:#00FFCC!important;border:1px solid #00FFCC18!important;border-radius:6px;}
.stProgress>div>div>div{background:linear-gradient(90deg,#00FFCC,#007AFF,#5B00FF);}
p,li{color:#999;}h1,h2,h3{color:#fff;}
.element-container{animation:fadein .25s ease;}
@keyframes fadein{from{opacity:0;transform:translateY(3px);}to{opacity:1;transform:none;}}

/* Chips */
.chip-live{display:inline-flex;align-items:center;gap:5px;background:#FF4B6E15;border:1px solid #FF4B6E55;border-radius:20px;padding:2px 11px;font-size:.68rem;color:#FF4B6E;letter-spacing:.18em;font-weight:900;animation:livepulse 1.4s ease-in-out infinite;}
.chip-lock{display:inline-flex;align-items:center;gap:5px;background:#00FFCC0d;border:1px solid #00FFCC33;border-radius:20px;padding:2px 12px;font-size:.68rem;color:#00FFCC;letter-spacing:.18em;font-weight:700;}
@keyframes livepulse{0%,100%{opacity:1;box-shadow:0 0 0 0 rgba(255,75,110,0);}50%{opacity:.6;box-shadow:0 0 8px 2px rgba(255,75,110,.28);}}

/* Cards */
.glass{background:linear-gradient(135deg,rgba(0,255,204,.025),rgba(0,122,255,.015));border:1px solid rgba(0,255,204,.08);border-radius:12px;padding:1.1rem;margin-bottom:.7rem;box-shadow:inset 0 1px 0 rgba(0,255,204,.05),0 8px 32px rgba(0,0,0,.45);}
.glass-crit{background:rgba(255,75,110,.06);border:1px solid rgba(255,75,110,.32);border-radius:10px;padding:.8rem 1rem;margin-bottom:5px;animation:critglow 1.8s ease-in-out infinite;}
.glass-warn{background:rgba(255,184,0,.06);border:1px solid rgba(255,184,0,.28);border-radius:10px;padding:.8rem 1rem;margin-bottom:5px;}
@keyframes critglow{0%,100%{box-shadow:0 0 0 0 rgba(255,75,110,0);}50%{box-shadow:0 0 20px 2px rgba(255,75,110,.22);}}

/* Alert */
.alert-badge{display:inline-block;background:#FF4B6E;color:#000;font-weight:900;border-radius:50%;width:16px;height:16px;font-size:.6rem;text-align:center;line-height:16px;margin-left:4px;vertical-align:middle;animation:livepulse 1.4s infinite;}
.sb-crit{background:rgba(255,75,110,.09);border-left:3px solid #FF4B6E;border-radius:5px;padding:5px 8px;margin-bottom:4px;font-size:.72rem;}
.sb-warn{background:rgba(255,184,0,.07);border-left:3px solid #FFB800;border-radius:5px;padding:5px 8px;margin-bottom:4px;font-size:.72rem;}

/* Event log */
.ev-row{display:flex;gap:8px;padding:4px 0;border-bottom:1px solid #06060e;font-size:.75rem;}
.ev-time{color:#2a2a2a;min-width:65px;font-family:'Share Tech Mono',monospace;}
.ev-info{color:#00FFCC;min-width:48px;font-weight:800;}
.ev-warn{color:#FFB800;min-width:48px;font-weight:800;}
.ev-crit{color:#FF4B6E;min-width:48px;font-weight:800;}
.ev-msg{color:#555;}

/* Gauge */
.gbar-track{background:#0a0a1a;border-radius:4px;height:4px;margin-top:3px;}
.gbar-fill{height:4px;border-radius:4px;}

/* History badges */
.hb-crit{background:#FF4B6E22;color:#FF4B6E;border:1px solid #FF4B6E44;border-radius:4px;padding:1px 6px;font-size:.67rem;font-weight:800;}
.hb-warn{background:#FFB80022;color:#FFB800;border:1px solid #FFB80044;border-radius:4px;padding:1px 6px;font-size:.67rem;font-weight:800;}
.hb-ok{background:#00FFCC0d;color:#00FFCC88;border:1px solid #00FFCC22;border-radius:4px;padding:1px 6px;font-size:.67rem;}

/* Boot */
.boot-root{position:fixed;inset:0;z-index:9999;background:#000007;display:flex;flex-direction:column;align-items:center;justify-content:center;}
.boot-logo{font-family:'Orbitron',monospace;font-size:3.2rem;font-weight:900;letter-spacing:.25em;background:linear-gradient(90deg,#00FFCC,#007AFF,#5B00FF);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:.2rem;}
.boot-sub{font-size:.72rem;letter-spacing:.35em;color:#00FFCC33;font-family:'Share Tech Mono',monospace;margin-bottom:2rem;}
.boot-line{font-family:'Share Tech Mono',monospace;font-size:.78rem;letter-spacing:.04em;color:#00FFCC;margin-bottom:5px;width:500px;}
.boot-btrack{width:500px;height:2px;background:#080818;border-radius:2px;margin-top:1.2rem;}
.boot-bfill{height:2px;border-radius:2px;box-shadow:0 0 10px #00FFCC88;transition:width .25s ease;}

/* Ticker */
.ticker-item{display:inline-flex;gap:6px;align-items:baseline;padding:4px 14px;background:#03030f;border:1px solid #0a0a1e;border-radius:6px;margin-right:6px;}
.ticker-sym{color:#fff;font-weight:800;font-size:.78rem;font-family:'Share Tech Mono',monospace;}
.ticker-price{color:#aaa;font-size:.8rem;font-family:'Share Tech Mono',monospace;}
.ticker-up{color:#00FFCC;font-size:.7rem;font-weight:700;}
.ticker-dn{color:#FF4B6E;font-size:.7rem;font-weight:700;}

/* IDE */
.ide-file{padding:4px 8px;font-size:.74rem;font-family:'Share Tech Mono',monospace;color:#444;cursor:pointer;border-radius:4px;margin-bottom:2px;}
.ide-file:hover{background:#0a0a1a;color:#00FFCC;}
.ide-file-active{background:#00FFCC0d;color:#00FFCC;border-left:2px solid #00FFCC;}
.terminal-line{font-family:'Share Tech Mono',monospace;font-size:.75rem;line-height:1.6;}
.term-cmd{color:#00FFCC;}
.term-out{color:#555;}
.term-err{color:#FF4B6E;}
.term-ok {color:#00FFCC88;}

/* Node map marker pulse */
@keyframes nodepulse{0%{opacity:1;}50%{opacity:.3;}100%{opacity:1;}}
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# SESSION STATE
# ═══════════════════════════════════════════════════════════════════════════════
def _init():
    defs = dict(
        boot_done=False, tick=0, live_mode=False, refresh_interval=3,
        hts=[], hgpu=[], hcpu=[], hjobs=[], hlat=[], htp=[], hmem=[],
        event_log=[], alert_history=[], dismissed={},
        base_gpu=72.0, base_cpu=54.0, base_jobs=847,
        base_lat=12.0, base_tp=4.2, base_mem=68.0,
        # market
        mkt={
            "BTC":  65420.0, "ETH": 3210.0, "SOL": 178.0,
            "NVDA": 892.0,   "MSFT":412.0,  "GOOGL":175.0,
            "IRIS": 1.0,
        },
        mkt_hist={k:[] for k in ["BTC","ETH","SOL","NVDA","MSFT","GOOGL","IRIS"]},
        payouts=[],
        # IDE
        ide_file="main.iris",
        ide_code='// IRIS SUPREME — Neural App Blueprint\n\nimport iris.{NeuralCore, CloudGPU, GlobalMesh}\nimport iris.ui.{HolographicUI}\n\n@deploy(regions=["global"], gpus=8, tier="supreme")\nclass SupremeApp {\n\n    fn init() {\n        let brain = NeuralCore.load("iris-47b")\n        let mesh  = GlobalMesh.connect(nodes=14)\n        let ui    = HolographicUI.dark_theme()\n        brain.sync(mesh)\n        ui.render(brain.dashboard())\n    }\n\n    fn on_tick(dt: f64) {\n        NeuralCore.infer_batch(queue=GLOBAL_QUEUE)\n        GlobalMesh.sync_all()\n    }\n}',
        ide_output=[],
        card_swiped=False,
        card_error=False,
        game_engine_log=[],
        voice_cmd_history=[],
        voice_last_cmd="",
    )
    for k, v in defs.items():
        if k not in st.session_state:
            st.session_state[k] = v
_init()

MAX_H = 80
DISMISS_CD = 8

# ── Node geo data ──────────────────────────────────────────────────────────────
_NODES = [
    ("Node-01","US-East",   40.71, -74.01),
    ("Node-02","US-West",   37.77,-122.42),
    ("Node-03","EU-Central",50.11,   8.68),
    ("Node-04","EU-West",   48.85,   2.35),
    ("Node-05","APAC-SG",   1.35,  103.82),
    ("Node-06","APAC-JP",  35.69,  139.69),
    ("Node-07","SA-BR",   -23.55,  -46.63),
    ("Node-08","AU-SYD",  -33.87,  151.21),
    ("Node-09","ME-UAE",   25.20,   55.27),
    ("Node-10","AF-ZA",   -26.20,   28.04),
    ("Node-11","CA-TOR",   43.65,  -79.38),
    ("Node-12","IN-MUM",   19.08,   72.88),
    ("Node-13","UK-LDN",   51.51,   -0.13),
    ("Node-14","DE-BER",   52.52,   13.40),
]
_REGIONS = [n[1] for n in _NODES]

_EVT = [
    ("INFO","Node-{n:02d} [{r}] processed {j} inference jobs"),
    ("INFO","Auto-scaler allocated +{g} GPU slots on {r}"),
    ("INFO","Model checkpoint saved — epoch {e}, loss {l:.5f}"),
    ("WARN","Node-{n:02d} [{r}] latency spike: {lat}ms"),
    ("INFO","Gradient sync complete across {g} workers"),
    ("INFO","Revenue stream: +${rev:,} in last cycle"),
    ("WARN","Thermal throttle Node-{n:02d} — cooling engaged"),
    ("INFO","NVLink bandwidth stable at {bw} GB/s"),
    ("CRIT","Node-{n:02d} retrying connection — attempt {a}/3"),
    ("INFO","Inference cache hit rate: {hr:.1f}%"),
    ("WARN","Memory pressure Node-{n:02d}: {m:.1f}% VRAM"),
]

_ALERT_RULES = [
    ("GPU_CRIT", "base_gpu", 90.0,"CRIT","🔴","GPU Overload",           "%"),
    ("VRAM_CRIT","base_mem", 90.0,"CRIT","🔴","VRAM Critical",          "%"),
    ("CPU_WARN", "base_cpu", 88.0,"WARN","🟡","CPU High",               "%"),
    ("LAT_WARN", "base_lat", 35.0,"WARN","🟡","Elevated Latency",       "ms"),
]

_MKT_SYMBOLS = list(st.session_state.mkt.keys())

# ═══════════════════════════════════════════════════════════════════════════════
# HELPERS
# ═══════════════════════════════════════════════════════════════════════════════
def _drift(v, lo, hi, step): return float(np.clip(v+random.uniform(-step,step),lo,hi))

def _gen_evt():
    lvl,msg = random.choice(_EVT)
    s=st.session_state
    return {"level":lvl,"ts":datetime.datetime.now().strftime("%H:%M:%S"),
            "msg":msg.format(n=random.randint(1,14),r=random.choice(_REGIONS),
                j=random.randint(200,900),g=random.randint(2,8),
                e=s.tick+250,l=random.uniform(.001,.003),lat=random.randint(80,250),
                rev=random.randint(500,4000),bw=random.randint(880,920),
                a=random.randint(1,3),hr=random.uniform(85,99),m=random.uniform(88,97))}

def _update_alert_history():
    s=st.session_state; now=datetime.datetime.now().strftime("%H:%M:%S")
    for key,attr,thresh,level,icon,label,unit in _ALERT_RULES:
        val=getattr(s,attr,0); triggered=val>thresh
        last=next((e for e in reversed(s.alert_history) if e["key"]==key),None)
        if triggered:
            if last is None or last["resolved"]:
                s.alert_history.append({"id":len(s.alert_history)+1,"key":key,"level":level,"icon":icon,
                    "label":label,"unit":unit,"thresh":thresh,"peak":val,"ts_start":now,
                    "ts_end":None,"duration_ticks":1,"resolved":False,"ack":False})
            else: last["peak"]=max(last["peak"],val); last["duration_ticks"]+=1
        else:
            if last and not last["resolved"]: last["resolved"]=True; last["ts_end"]=now
    s.alert_history=s.alert_history[-200:]

def _tick_mkt():
    s=st.session_state
    vols={"BTC":800,"ETH":60,"SOL":4,"NVDA":12,"MSFT":5,"GOOGL":3,"IRIS":0.04}
    for sym in _MKT_SYMBOLS:
        s.mkt[sym]=round(max(0.01,s.mkt[sym]+random.uniform(-vols[sym],vols[sym])),2)
        s.mkt_hist[sym].append(s.mkt[sym])
        if len(s.mkt_hist[sym])>MAX_H: s.mkt_hist[sym]=s.mkt_hist[sym][-MAX_H:]
    # random payout event
    if random.random()<0.25:
        s.payouts.append({"id":len(s.payouts)+1,
            "ts":datetime.datetime.now().strftime("%H:%M:%S"),
            "dest":"wallet_"+hex(random.randint(0x10000,0xFFFFF))[2:].upper(),
            "amount":round(random.uniform(120,9800),2),
            "currency":random.choice(["USDT","BTC","ETH","IRIS"]),
            "status":"✅ Confirmed","block":random.randint(18000000,21000000)})
    s.payouts=s.payouts[-100:]

def _tick():
    s=st.session_state; now=datetime.datetime.now().strftime("%H:%M:%S")
    s.base_gpu=_drift(s.base_gpu,40,99,3); s.base_cpu=_drift(s.base_cpu,30,95,2.5)
    s.base_jobs=int(_drift(s.base_jobs,600,1200,40)); s.base_lat=round(_drift(s.base_lat,6,45,1.5),1)
    s.base_tp=round(_drift(s.base_tp,1.5,8.0,.3),1); s.base_mem=_drift(s.base_mem,50,98,2)
    for h,v in [("hts",now),("hgpu",round(s.base_gpu,1)),("hcpu",round(s.base_cpu,1)),
                ("hjobs",s.base_jobs),("hlat",s.base_lat),("htp",s.base_tp),("hmem",round(s.base_mem,1))]:
        s[h].append(v)
        if len(s[h])>MAX_H: s[h]=s[h][-MAX_H:]
    for _ in range(random.randint(1,3)): s.event_log.append(_gen_evt())
    s.event_log=s.event_log[-120:]
    _update_alert_history(); _tick_mkt(); s.tick+=1

def _compute_alerts():
    s=st.session_state; now=datetime.datetime.now().strftime("%H:%M:%S"); out=[]
    for key,attr,thresh,level,icon,label,unit in _ALERT_RULES:
        val=getattr(s,attr,0)
        if val>thresh and s.tick-s.dismissed.get(key,-999)>=DISMISS_CD:
            out.append({"key":key,"level":level,"icon":icon,"label":label,"val":val,"thresh":thresh,"unit":unit,"ts":now})
    return out

def _dismiss(k): st.session_state.dismissed[k]=st.session_state.tick
def _dismiss_all():
    for k,*_ in _ALERT_RULES: st.session_state.dismissed[k]=st.session_state.tick

def _rgb(h): h=h.lstrip("#"); return ",".join(str(int(h[i:i+2],16)) for i in (0,2,4))

def _chart(xs,ys,color,title,ylabel,height=200,fill=True,hline=None):
    fig=go.Figure()
    fig.add_trace(go.Scatter(x=xs,y=ys,fill="tozeroy" if fill else None,
        fillcolor=f"rgba({_rgb(color)},.06)" if fill else None,
        line=dict(color=color,width=1.8),mode="lines"))
    if hline: fig.add_hline(y=hline,line_dash="dot",line_color="#FF4B6E",opacity=.45,
        annotation_text=f"{hline}⚠",annotation_font_color="#FF4B6E",annotation_font_size=8)
    fig.update_layout(title=dict(text=title,font=dict(size=10,color="#444")),
        paper_bgcolor="#000007",plot_bgcolor="#000007",font=dict(color="#444",size=9),
        xaxis=dict(gridcolor="#07071a",zeroline=False,showticklabels=False),
        yaxis=dict(gridcolor="#07071a",zeroline=False,title=ylabel),
        margin=dict(l=36,r=6,t=26,b=6),height=height,showlegend=False)
    return fig

def _spark(ys, color, height=60):
    fig=go.Figure()
    fig.add_trace(go.Scatter(y=ys,fill="tozeroy",fillcolor=f"rgba({_rgb(color)},.07)",
        line=dict(color=color,width=1.5),mode="lines"))
    fig.update_layout(paper_bgcolor="#000007",plot_bgcolor="#000007",
        xaxis=dict(visible=False),yaxis=dict(visible=False),
        margin=dict(l=0,r=0,t=0,b=0),height=height,showlegend=False)
    return fig


# ═══════════════════════════════════════════════════════════════════════════════
# BOOT SEQUENCE
# ═══════════════════════════════════════════════════════════════════════════════
if not st.session_state.boot_done:
    slot=st.empty()
    steps=[
        (.30,  8,"[ SYS  ]  Initializing IRIS SUPREME Neural Architecture..."),
        (.28, 18,"[ AUTH ]  Cloud Identity Layer authenticated ✓"),
        (.32, 30,"[ LOAD ]  Loading 47B Parameter Weights (fp16)..."),
        (.26, 43,"[ MESH ]  Connecting 14-Node Global Satellite Mesh..."),
        (.28, 55,"[ GPU  ]  Activating 8 × H100 SXM5 — 640 GB HBM3..."),
        (.25, 67,"[ NET  ]  NVLink 900 GB/s established ✓"),
        (.28, 78,"[ MKT  ]  Syncing live market feeds & payout rails..."),
        (.26, 88,"[ SEC  ]  AES-512 Neural Pathway Encryption engaged..."),
        (.35,100,"[ LOCK ]  🔒  SHAHENSHAH PROTOCOL EXECUTED — IRIS SUPREME ONLINE"),
    ]
    for delay,pct,msg in steps:
        c="#FF4B6E" if pct==100 else "#00FFCC"
        slot.markdown(f"""<div class="boot-root">
            <div style="font-size:.62rem;letter-spacing:.55em;color:#00FFCC22;font-family:'Share Tech Mono',monospace;margin-bottom:.8rem;">◈ SHAHENSHAH PROTOCOL ◈</div>
            <div class="boot-logo">IRIS SUPREME</div>
            <div class="boot-sub">NEURAL CLOUD COMMAND CENTER &nbsp;·&nbsp; V 4.0</div>
            <div class="boot-line" style="color:{c};">{msg}</div>
            <div class="boot-btrack"><div class="boot-bfill" style="width:{pct}%;background:linear-gradient(90deg,{c},#007AFF);"></div></div>
            <div style="font-family:'Share Tech Mono',monospace;font-size:.62rem;color:{c}44;margin-top:.9rem;letter-spacing:.25em;">
                {'🔒 SYSTEM LOCKED — IRIS GLOBAL © 2026' if pct==100 else f'LOADING {pct}% · STAND BY'}
            </div></div>""",unsafe_allow_html=True)
        time.sleep(delay)
    time.sleep(.4); slot.empty(); st.session_state.boot_done=True


# ═══════════════════════════════════════════════════════════════════════════════
# FATHER'S ACCESS PORTAL — CYBER-CARD SWIPE AUTHENTICATION
# ═══════════════════════════════════════════════════════════════════════════════
_MASTER_CODES = {"SHAHENSHAH", "IRIS-SUPREME", "FATHER", "SHAHENSHAHPROTOCOL", "IRISMASTER"}

if not st.session_state.card_swiped:
    st.markdown("""
    <style>
    [data-testid="stSidebar"]{display:none!important;}
    [data-testid="stSidebarNav"]{display:none!important;}
    header[data-testid="stHeader"]{display:none!important;}
    .block-container{padding:0!important;max-width:100%!important;}
    </style>
    """, unsafe_allow_html=True)

    _ce = st.session_state.card_error
    st.markdown(f"""
    <div style="min-height:100vh;display:flex;flex-direction:column;align-items:center;
                justify-content:center;background:#000007;padding:2rem;">

      <div style="font-size:.6rem;letter-spacing:.55em;color:#00FFCC18;font-family:'Share Tech Mono',monospace;
                  margin-bottom:1.2rem;text-align:center;">
        ◈ &nbsp; IRIS GLOBAL SECURITY PERIMETER &nbsp; ◈
      </div>

      <div style="font-family:'Orbitron',monospace;font-size:2.6rem;font-weight:900;letter-spacing:.2em;
                  background:linear-gradient(90deg,#00FFCC,#007AFF,#5B00FF);
                  -webkit-background-clip:text;-webkit-text-fill-color:transparent;
                  text-align:center;margin-bottom:.3rem;">
        IRIS SUPREME
      </div>
      <div style="font-size:.72rem;letter-spacing:.35em;color:#00FFCC22;font-family:'Share Tech Mono',monospace;
                  margin-bottom:2.5rem;text-align:center;">
        FATHER'S ACCESS PORTAL &nbsp;·&nbsp; HARD LOCK ENGAGED
      </div>

      <div style="background:linear-gradient(135deg,#02020e,#05051a);
                  border:1px solid {'#FF4B6E66' if _ce else '#00FFCC22'};
                  border-radius:16px;padding:2.5rem 3rem;max-width:480px;width:100%;
                  box-shadow:0 0 60px {'rgba(255,75,110,.12)' if _ce else 'rgba(0,255,204,.06)'},inset 0 1px 0 #00FFCC0a;">

        <div style="text-align:center;margin-bottom:1.8rem;">
          <div style="font-size:2.5rem;margin-bottom:.6rem;">
            {'🔓' if _ce else '💳'}
          </div>
          <div style="font-family:'Orbitron',monospace;font-size:.85rem;font-weight:900;
                      letter-spacing:.25em;color:{'#FF4B6E' if _ce else '#00FFCC'};">
            {'ACCESS DENIED' if _ce else 'SWIPE MASTER CARD'}
          </div>
          <div style="font-size:.7rem;color:#222;margin-top:.5rem;font-family:'Share Tech Mono',monospace;">
            {'Invalid code — Try again' if _ce else 'Insert your Cyber-Card and enter the Master Access Code'}
          </div>
        </div>

        <div style="background:#010108;border:1px solid #00FFCC11;border-radius:10px;padding:1.2rem;
                    margin-bottom:1.5rem;">
          <div style="display:flex;gap:6px;margin-bottom:.8rem;">
            <div style="width:38px;height:28px;background:linear-gradient(135deg,#FFB800,#FF8800);
                        border-radius:5px;opacity:.9;"></div>
            <div style="flex:1;display:flex;flex-direction:column;justify-content:center;">
              <div style="font-family:'Share Tech Mono',monospace;font-size:.65rem;color:#444;">IRIS NEURAL CORP</div>
              <div style="font-family:'Share Tech Mono',monospace;font-size:.55rem;color:#1a1a1a;">MASTER TIER · UNLIMITED</div>
            </div>
            <div style="font-family:'Share Tech Mono',monospace;font-size:.62rem;color:#00FFCC33;">🔒 LOCKED</div>
          </div>
          <div style="font-family:'Share Tech Mono',monospace;font-size:.75rem;color:#333;letter-spacing:.2em;">
            ████ ████ ████ 2024
          </div>
        </div>

      </div>
    </div>
    """, unsafe_allow_html=True)

    _col_l, _col_c, _col_r = st.columns([2, 3, 2])
    with _col_c:
        _code_input = st.text_input(
            "Master Access Code",
            placeholder="Enter Shahenshah Protocol key...",
            type="password",
            key="card_code_input",
            label_visibility="collapsed"
        )
        st.markdown('<div style="font-size:.65rem;color:#1a1a1a;text-align:center;font-family:Share Tech Mono,monospace;margin-bottom:.5rem;">Hint: The name of the Protocol</div>', unsafe_allow_html=True)
        if st.button("💳  SWIPE CARD — AUTHENTICATE", key="swipe_btn"):
            if _code_input.strip().upper().replace(" ","").replace("-","") in {c.replace("-","") for c in _MASTER_CODES}:
                st.session_state.card_swiped = True
                st.session_state.card_error = False
                st.rerun()
            else:
                st.session_state.card_error = True
                st.rerun()

    st.stop()


# ═══════════════════════════════════════════════════════════════════════════════
# TICK
# ═══════════════════════════════════════════════════════════════════════════════
if st.session_state.tick==0 or st.session_state.live_mode: _tick()
s=st.session_state


# ═══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ═══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown(f"""<div style="text-align:center;padding:.7rem 0 .5rem;">
        <div style="font-size:1.9rem;margin-bottom:3px;">🔒</div>
        <div style="font-family:'Orbitron',monospace;font-size:.95rem;font-weight:900;letter-spacing:.22em;
                    background:linear-gradient(90deg,#00FFCC,#007AFF,#5B00FF);
                    -webkit-background-clip:text;-webkit-text-fill-color:transparent;">IRIS SUPREME</div>
        <div style="font-size:.55rem;letter-spacing:.3em;color:#222;margin-top:2px;font-family:'Share Tech Mono',monospace;">SHAHENSHAH PROTOCOL · V4.0</div>
        <div style="margin-top:.8rem;background:linear-gradient(135deg,rgba(0,255,204,.04),rgba(91,0,255,.03));
                    border:1px solid #00FFCC18;border-radius:8px;padding:.55rem .7rem;">
            <div style="font-size:.58rem;letter-spacing:.22em;color:#00FFCC44;font-family:'Share Tech Mono',monospace;">IDENTITY VERIFIED</div>
            <div style="font-size:.78rem;font-weight:800;color:#fff;margin-top:3px;letter-spacing:.05em;">
                Welcome, <span style="background:linear-gradient(90deg,#00FFCC,#007AFF);-webkit-background-clip:text;-webkit-text-fill-color:transparent;">System Master</span>
            </div>
            <div style="font-size:.6rem;color:#222;font-family:'Share Tech Mono',monospace;margin-top:2px;">ACCESS LEVEL: SUPREME · UNRESTRICTED</div>
        </div>
    </div>""",unsafe_allow_html=True)
    st.divider()

    st.markdown('<span style="font-size:.66rem;letter-spacing:.18em;color:#444;">⚡ LIVE CONTROL</span>',unsafe_allow_html=True)
    live_on=st.toggle("Auto-Refresh",value=s.live_mode,key="ltog")
    st.session_state.live_mode=live_on
    if live_on:
        iv=st.slider("Interval (s)",1,10,s.refresh_interval,key="iv")
        st.session_state.refresh_interval=iv
        st.markdown(f'<div class="chip-live">● LIVE · {iv}s</div>',unsafe_allow_html=True)
    else:
        if st.button("⟳ Manual Refresh",key="mref"): _tick(); st.rerun()
    st.divider()

    _sb_al=_compute_alerts()
    _bdg=f'<span class="alert-badge">{len(_sb_al)}</span>' if _sb_al else ""
    st.markdown(f'<span style="font-size:.66rem;letter-spacing:.18em;color:#444;">🚨 ALERTS</span>{_bdg}',unsafe_allow_html=True)
    if not _sb_al:
        st.markdown('<p style="color:#1a1a1a;font-size:.7rem;margin:3px 0 0;">All systems nominal</p>',unsafe_allow_html=True)
    else:
        for _a in _sb_al:
            _cls="sb-crit" if _a["level"]=="CRIT" else "sb-warn"
            _tc="#FF4B6E" if _a["level"]=="CRIT" else "#FFB800"
            st.markdown(f'<div class="{_cls}"><span style="color:{_tc};font-weight:800;">{_a["icon"]} {_a["label"]}</span><br>'
                        f'<span style="color:#555;">{_a["val"]:.1f}{_a["unit"]} › {_a["thresh"]}{_a["unit"]}</span>'
                        f'<span style="color:#222;float:right;font-size:.65rem;">{_a["ts"]}</span></div>',unsafe_allow_html=True)
        if st.button("✕ Clear All",key="clr"): _dismiss_all(); st.rerun()
    st.divider()

    st.markdown('<span style="font-size:.66rem;letter-spacing:.18em;color:#444;">⚙️ CONFIG</span>',unsafe_allow_html=True)
    gpu_scale=st.slider("GPU Nodes",1,16,8)
    st.divider()

    # Sidebar IRIS ticker
    st.markdown('<span style="font-size:.66rem;letter-spacing:.18em;color:#444;">💰 IRIS TOKEN</span>',unsafe_allow_html=True)
    iris_price=s.mkt["IRIS"]
    iris_hist=s.mkt_hist["IRIS"]
    if len(iris_hist)>1:
        delta_pct=(iris_hist[-1]-iris_hist[0])/iris_hist[0]*100 if iris_hist[0]!=0 else 0
        dc="#00FFCC" if delta_pct>=0 else "#FF4B6E"
        st.markdown(f'<div style="text-align:center;padding:.4rem 0;"><div style="font-family:Orbitron,monospace;font-size:1.3rem;font-weight:900;color:#00FFCC;">${iris_price:.4f}</div>'
                    f'<div style="font-size:.7rem;color:{dc};">{delta_pct:+.2f}%</div></div>',unsafe_allow_html=True)

    st.divider()
    _tc2="#00FFCC" if live_on else "#222"
    st.markdown(f'<div style="font-size:.58rem;color:#1a1a1a;letter-spacing:.1em;text-align:center;font-family:Share Tech Mono,monospace;">IRIS GLOBAL © 2026 · NEURAL CLOUD<br><span style="color:{_tc2};">TICK {s.tick:,} · {len(s.alert_history)} EVENTS</span></div>',unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# HEADER
# ═══════════════════════════════════════════════════════════════════════════════
_live_chip='<span class="chip-live">● LIVE</span>' if s.live_mode else '<span class="chip-lock">🔒 LOCKED</span>'
_nal=len(_compute_alerts())
_ac=f'<span style="color:#FF4B6E;font-size:.68rem;font-weight:900;letter-spacing:.12em;">🚨 {_nal} ALERT{"S" if _nal!=1 else ""}</span>' if _nal else ""
st.markdown(f"""<div style="padding:1rem 0 .3rem;">
    <div style="font-size:.6rem;letter-spacing:.45em;color:#00FFCC33;font-family:'Share Tech Mono',monospace;margin-bottom:2px;">◈ SHAHENSHAH PROTOCOL ENGAGED ◈</div>
    <div style="font-family:'Orbitron',monospace;font-size:2.2rem;font-weight:900;letter-spacing:.1em;margin:0;line-height:1.1;
                background:linear-gradient(90deg,#fff 0%,#00FFCC 35%,#007AFF 65%,#5B00FF 100%);
                -webkit-background-clip:text;-webkit-text-fill-color:transparent;">IRIS SUPREME</div>
    <div style="margin-top:5px;display:flex;align-items:center;gap:9px;flex-wrap:wrap;">
        {_live_chip}
        <span style="color:#0a0a1a;">|</span>
        <span style="color:#2a2a2a;font-size:.68rem;font-family:'Share Tech Mono',monospace;">{s.hts[-1] if s.hts else "—"}</span>
        {'<span style="color:#111;">|</span>'+_ac if _ac else ""}
    </div>
</div>""",unsafe_allow_html=True)

# Top metrics strip
gpu_now=s.base_gpu; cpu_now=s.base_cpu; lat_now=s.base_lat
tp_now=s.base_tp;   jobs_now=s.base_jobs; mem_now=s.base_mem
gp=s.hgpu[-2] if len(s.hgpu)>1 else gpu_now; cp=s.hcpu[-2] if len(s.hcpu)>1 else cpu_now
lp=s.hlat[-2] if len(s.hlat)>1 else lat_now;  tp_p=s.htp[-2] if len(s.htp)>1 else tp_now
jp=s.hjobs[-2] if len(s.hjobs)>1 else jobs_now; mp=s.hmem[-2] if len(s.hmem)>1 else mem_now

m1,m2,m3,m4,m5,m6=st.columns(6)
with m1: st.metric("GPU Util",  f"{gpu_now:.1f}%",f"{gpu_now-gp:+.1f}%")
with m2: st.metric("CPU Util",  f"{cpu_now:.1f}%",f"{cpu_now-cp:+.1f}%")
with m3: st.metric("Latency",   f"{lat_now}ms",   f"{lat_now-lp:+.1f}ms")
with m4: st.metric("Bandwidth", f"{tp_now} TB/s", f"{tp_now-tp_p:+.1f}")
with m5: st.metric("Jobs",      f"{jobs_now:,}",  f"{jobs_now-jp:+,}")
with m6: st.metric("VRAM",      f"{mem_now:.1f}%",f"{mem_now-mp:+.1f}%")
st.divider()


# ── Alert banners ──────────────────────────────────────────────────────────────
_anow=_compute_alerts()
if _anow:
    _nc=sum(1 for a in _anow if a["level"]=="CRIT"); _hc="#FF4B6E" if _nc else "#FFB800"
    _ah,_ad=st.columns([7,1])
    with _ah: st.markdown(f'<p style="color:{_hc};font-size:.73rem;font-weight:900;letter-spacing:.14em;margin:0 0 4px;">{"🚨" if _nc else "⚠️"} &nbsp;{len(_anow)} ACTIVE ALERT{"S" if len(_anow)>1 else ""} — IMMEDIATE ATTENTION REQUIRED</p>',unsafe_allow_html=True)
    with _ad:
        if st.button("✕ All",key="da"): _dismiss_all(); st.rerun()
    for _i,_al in enumerate(_anow):
        _bc="glass-crit" if _al["level"]=="CRIT" else "glass-warn"
        _tc="#FF4B6E" if _al["level"]=="CRIT" else "#FFB800"
        _ac2,_ax=st.columns([12,1])
        with _ac2:
            st.markdown(f'<div class="{_bc}" style="display:flex;align-items:center;gap:10px;">'
                        f'<span style="font-size:1rem;">{_al["icon"]}</span>'
                        f'<div style="flex:1;"><div style="color:{_tc};font-weight:900;font-size:.77rem;letter-spacing:.1em;">{_al["level"]} · {_al["label"].upper()}</div>'
                        f'<div style="color:#444;font-size:.7rem;margin-top:1px;">Value <strong style="color:{_tc};">{_al["val"]:.1f}{_al["unit"]}</strong> exceeds threshold <strong style="color:#666;">{_al["thresh"]}{_al["unit"]}</strong></div></div>'
                        f'<span style="color:#1a1a1a;font-size:.65rem;font-family:Share Tech Mono,monospace;">{_al["ts"]}</span></div>',unsafe_allow_html=True)
        with _ax:
            if st.button("✕",key=f"d{_al['key']}{_i}"): _dismiss(_al["key"]); st.rerun()
    st.divider()


# ═══════════════════════════════════════════════════════════════════════════════
# TABS
# ═══════════════════════════════════════════════════════════════════════════════
t_cmd,t_vid,t_img,t_map,t_rev,t_dev,t_mkt,t_nn,t_hist,t_voice=st.tabs([
    "⚡ Command","🎥 Video","🖼️ Image","🌍 Nodes","📊 Revenue","💻 Dev Hub","💰 Markets","🌐 Neural","🗂️ Alerts","🎤 Voice"
])


# ══════════════════════════════════════════════════════════════════════════════
# ⚡ COMMAND CENTER
# ══════════════════════════════════════════════════════════════════════════════
with t_cmd:
    st.markdown("### Real-Time System Monitor")
    xs=s.hts
    r1,r2,r3=st.columns(3)
    with r1: st.plotly_chart(_chart(xs,s.hgpu,"#00FFCC","GPU Util (%)","%" ,hline=90),width='stretch',key="cg")
    with r2: st.plotly_chart(_chart(xs,s.hcpu,"#007AFF","CPU Util (%)","%" ,hline=88),width='stretch',key="cc")
    with r3: st.plotly_chart(_chart(xs,s.hmem,"#B46FFF","VRAM Pressure (%)","%" ,hline=90),width='stretch',key="cm")
    r4,r5=st.columns(2)
    with r4: st.plotly_chart(_chart(xs,s.hlat,"#FFB800","Latency (ms)","ms",height=170,hline=35),width='stretch',key="cl")
    with r5:
        fj=go.Figure(); fj.add_trace(go.Bar(x=xs[-30:],y=s.hjobs[-30:],
            marker=dict(color=s.hjobs[-30:],colorscale=[[0,"#1a0040"],[.5,"#007AFF"],[1,"#00FFCC"]],showscale=False)))
        fj.update_layout(title=dict(text="Inference Jobs",font=dict(size=10,color="#444")),
            paper_bgcolor="#000007",plot_bgcolor="#000007",font=dict(color="#444",size=9),
            xaxis=dict(gridcolor="#07071a",zeroline=False,showticklabels=False),
            yaxis=dict(gridcolor="#07071a",zeroline=False),
            margin=dict(l=36,r=6,t=26,b=6),height=170,showlegend=False)
        st.plotly_chart(fj,width='stretch',key="cj")
    st.divider()
    gc,ec=st.columns([1,2])
    with gc:
        st.markdown('<span style="font-size:.66rem;letter-spacing:.18em;color:#444;">SYSTEM HEALTH</span>',unsafe_allow_html=True)
        for lbl,val,col in [("GPU",gpu_now,"#00FFCC"),("CPU",cpu_now,"#007AFF"),("VRAM",mem_now,"#B46FFF"),("BW%",tp_now/8*100,"#FFB800")]:
            pct=min(float(val),100); ac="color:#FF4B6E;" if pct>88 else ""
            st.markdown(f'<div style="margin-bottom:10px;"><div style="display:flex;justify-content:space-between;font-size:.72rem;"><span style="color:#333;">{lbl}</span><span style="{ac}font-weight:800;">{pct:.1f}%</span></div>'
                        f'<div class="gbar-track"><div class="gbar-fill" style="width:{pct:.1f}%;background:{col};box-shadow:0 0 6px {col}55;"></div></div></div>',unsafe_allow_html=True)
        st.plotly_chart(_chart(xs,s.htp,"#00FFCC","BW TB/s","TB/s",height=120,fill=False),width='stretch',key="ct")
    with ec:
        st.markdown('<span style="font-size:.66rem;letter-spacing:.18em;color:#444;">LIVE EVENT FEED</span>',unsafe_allow_html=True)
        tcls={"INFO":"ev-info","WARN":"ev-warn","CRIT":"ev-crit"}
        rows="".join(f'<div class="ev-row"><span class="ev-time">{e["ts"]}</span><span class="{tcls.get(e["level"],"ev-info")}">{e["level"]}</span><span class="ev-msg">{e["msg"]}</span></div>' for e in reversed(s.event_log[-35:]))
        st.markdown(f'<div style="max-height:410px;overflow-y:auto;padding:.5rem;background:#02020c;border:1px solid #07071a;border-radius:10px;">{rows}</div>',unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# 🎥 VIDEO ENGINE
# ══════════════════════════════════════════════════════════════════════════════
with t_vid:
    st.markdown("### AI Video Generation Engine")
    vf,vo=st.columns([2,1])
    with vf:
        vp=st.text_input("Video DNA Sequence:",placeholder="e.g. Cinematic megacity flyover, golden hour, 8K volumetric fog")
        vc1,vc2,vc3=st.columns(3)
        with vc1: vs=st.selectbox("Style",["Cinematic","Anime","Photorealistic","Abstract","Holographic","Retro Sci-Fi"])
        with vc2: vf2=st.selectbox("FPS",["24 FPS","60 FPS","120 FPS","240 FPS"])
        with vc3: vres=st.selectbox("Resolution",["4K","8K","16K (Experimental)"])
        dur=st.slider("Duration (s)",5,120,15)
    with vo:
        st.markdown(f"""<div class="glass">
            <div style="font-size:.6rem;color:#333;letter-spacing:.2em;margin-bottom:9px;">RENDER SPEC</div>
            <div style="font-size:.73rem;color:#444;margin-bottom:5px;">Resolution <span style="color:#00FFCC;float:right;font-weight:700;">{vres}</span></div>
            <div style="font-size:.73rem;color:#444;margin-bottom:5px;">Codec <span style="color:#007AFF;float:right;font-weight:700;">H.265 HEVC</span></div>
            <div style="font-size:.73rem;color:#444;margin-bottom:5px;">GPU Nodes <span style="color:#fff;float:right;">{gpu_scale} × A100</span></div>
            <div style="font-size:.73rem;color:#444;margin-bottom:5px;">FPS <span style="color:#fff;float:right;">{vf2}</span></div>
            <div style="font-size:.73rem;color:#444;">Duration <span style="color:#fff;float:right;">{dur}s</span></div>
        </div>""",unsafe_allow_html=True)
    if st.button("⚡ EXECUTE VIDEO RENDERING",key="vgo"):
        if not vp.strip(): st.warning("Enter a DNA sequence.")
        else:
            pb=st.progress(0); tx=st.empty()
            for pct,msg in [(8,"🔗 GPU cluster handshake..."),(20,"🧬 Encoding DNA sequence..."),(36,"🎨 Generating keyframes..."),(55,"🎬 Ray-tracing at "+vres+"..."),(72,"🎞️ Motion blur & depth-of-field..."),(87,"✨ Cinematic colour grading..."),(95,"📦 Packaging output..."),(100,"✅ Render complete — streaming")]:
                pb.progress(pct); tx.markdown(f'<span style="color:#00FFCC;font-size:.8rem;font-family:Share Tech Mono,monospace;">{msg}</span>',unsafe_allow_html=True); time.sleep(.4)
            st.video("https://www.w3schools.com/html/mov_bbb.mp4")
            vx1,vx2,vx3,vx4=st.columns(4)
            with vx1: st.metric("Render Time","8.4s")
            with vx2: st.metric("GPU TFLOPS","312")
            with vx3: st.metric("Output","1.2 GB")
            with vx4: st.metric("Style",vs[:8])


# ══════════════════════════════════════════════════════════════════════════════
# 🖼️ IMAGE MANIFESTATION
# ══════════════════════════════════════════════════════════════════════════════
with t_img:
    st.markdown("### Neural Image Manifestation Engine")
    if1,if2=st.columns([2,1])
    with if1:
        ip=st.text_input("Describe Reality:",placeholder="e.g. Cyberpunk IRIS command room, neon haze, ultra-detailed 8K")
        ia,ib=st.columns(2); ic,id_=st.columns(2)
        with ia: im=st.selectbox("Model",["IRIS Diffusion v4","Quantum GAN","Neural Painter XL","HyperReal v3"])
        with ib: ir=st.selectbox("Ratio",["1:1","16:9","9:16","4:3","21:9"])
        with ic: ist=st.slider("Steps",20,150,50)
        with id_: icfg=st.slider("CFG",1.0,20.0,7.5)
    with if2:
        st.markdown("""<div class="glass">
            <div style="font-size:.6rem;color:#333;letter-spacing:.2em;margin-bottom:9px;">LATENT SPACE STATUS</div>
            <div style="font-size:1.4rem;font-weight:900;color:#00FFCC;font-family:Orbitron,monospace;">READY</div>
            <div style="font-size:.72rem;color:#333;margin-top:7px;">Sampler <span style="color:#444;float:right;">DDIM</span></div>
            <div style="font-size:.72rem;color:#333;margin-top:3px;">Precision <span style="color:#444;float:right;">fp16</span></div>
            <div style="font-size:.72rem;color:#333;margin-top:3px;">VAE <span style="color:#444;float:right;">IRIS-XL</span></div>
            <div style="font-size:.72rem;color:#333;margin-top:3px;">Seed <span style="color:#444;float:right;">AUTO</span></div>
        </div>""",unsafe_allow_html=True)
    if st.button("🌌 MANIFEST VISUALS",key="igo"):
        if not ip.strip(): st.warning("Describe reality first.")
        else:
            with st.spinner("Sampling from latent space..."):
                pg=st.progress(0)
                for i in range(0,101,3): pg.progress(i); time.sleep(.025)
            st.image("https://img.freepik.com/free-photo/view-futuristic-city-with-ai-technology_23-2150912165.jpg",
                     caption=f"IRIS Manifested · {im} · {ist} steps · CFG {icfg}",width='stretch')
            ix1,ix2,ix3,ix4=st.columns(4)
            with ix1: st.metric("Inference","1.34s")
            with ix2: st.metric("VRAM","18.2 GB")
            with ix3: st.metric("Quality","94.7%")
            with ix4: st.metric("CLIP","31.4")


# ══════════════════════════════════════════════════════════════════════════════
# 🌍 WORLD NODE MAP
# ══════════════════════════════════════════════════════════════════════════════
with t_map:
    st.markdown("### Global Satellite Node Network — Live")
    st.markdown('<p style="color:#333;font-size:.78rem;margin-top:-8px;">14 active nodes across 6 continents — real-time load, latency, and alert status</p>',unsafe_allow_html=True)

    # Generate per-node live data
    node_loads   = [random.randint(45,99)  for _ in _NODES]
    node_lats    = [random.randint(6,48)   for _ in _NODES]
    node_jobs    = [random.randint(80,620) for _ in _NODES]
    node_statuses= ["🟢 Online"]*12 + ["🟡 Scaling","🟢 Online"]
    node_alerts  = [l>90 for l in node_loads]

    node_colors  = ["#FF4B6E" if al else ("#FFB800" if s=="🟡 Scaling" else "#00FFCC")
                    for al,s in zip(node_alerts,node_statuses)]
    node_sizes   = [14+l//8 for l in node_loads]
    hover_texts  = [f"<b>{nm}</b> [{reg}]<br>Load: {ld}%<br>Latency: {lt}ms<br>Jobs/s: {jb}<br>Status: {st_}"
                    for (nm,reg,_,__),ld,lt,jb,st_ in zip(_NODES,node_loads,node_lats,node_jobs,node_statuses)]

    lats=[n[2] for n in _NODES]; lons=[n[3] for n in _NODES]
    names=[f"{n[0]}" for n in _NODES]

    fig_map=go.Figure()
    # Connection lines (simplified mesh — draw lines between each node and center)
    for i,(la,lo) in enumerate(zip(lats,lons)):
        fig_map.add_trace(go.Scattergeo(
            lat=[la,0],lon=[lo,0],mode="lines",
            line=dict(width=.4,color="#00FFCC"),opacity=.12,showlegend=False,
            hoverinfo="skip"
        ))
    # Alert pulse rings
    for i,(la,lo,al) in enumerate(zip(lats,lons,node_alerts)):
        if al:
            fig_map.add_trace(go.Scattergeo(
                lat=[la],lon=[lo],mode="markers",
                marker=dict(size=node_sizes[i]*2.2,color="#FF4B6E",opacity=.15,symbol="circle"),
                showlegend=False,hoverinfo="skip"
            ))
    # Main nodes
    fig_map.add_trace(go.Scattergeo(
        lat=lats,lon=lons,mode="markers+text",
        text=names,textposition="top center",textfont=dict(size=8,color="rgba(0,255,204,0.4)",family="Share Tech Mono"),
        marker=dict(size=node_sizes,color=node_colors,opacity=.95,
                    line=dict(width=1,color="#000")),
        hovertext=hover_texts,hoverinfo="text",showlegend=False
    ))
    fig_map.update_geos(
        showland=True,landcolor="#04040f",showocean=True,oceancolor="#02020c",
        showlakes=False,showrivers=False,
        showcountries=True,countrycolor="#0a0a1a",countrywidth=.5,
        showcoastlines=True,coastlinecolor="#0d0d22",coastlinewidth=.5,
        showframe=False,bgcolor="#000007",
        projection_type="natural earth",
    )
    fig_map.update_layout(paper_bgcolor="#000007",geo_bgcolor="#000007",
        margin=dict(l=0,r=0,t=0,b=0),height=440,
        font=dict(color="#444"),showlegend=False)
    st.plotly_chart(fig_map,width='stretch',key="wmap")

    st.divider()
    # Node table
    mc1,mc2,mc3=st.columns(3)
    with mc1:
        n_online=sum(1 for s_ in node_statuses if "Online" in s_)
        st.metric("Online Nodes",f"{n_online}/14")
    with mc2:
        st.metric("Avg Load",f"{sum(node_loads)/len(node_loads):.1f}%")
    with mc3:
        st.metric("Alert Nodes",sum(node_alerts),delta=None)

    nd={
        "Node":   [n[0] for n in _NODES],
        "Region": [n[1] for n in _NODES],
        "Status": node_statuses,
        "Load %": node_loads,
        "Lat ms": node_lats,
        "Jobs/s": node_jobs,
        "Alert":  ["🔴 YES" if a else "✅ NO" for a in node_alerts],
    }
    st.dataframe(pd.DataFrame(nd),width='stretch',hide_index=True)

    st.divider()
    st.markdown("#### Global Revenue Heatmap — Real-Time Inbound Traffic")
    st.markdown('<p style="color:#333;font-size:.76rem;margin-top:-8px;">Live revenue intensity by country — deeper cyan = higher inbound value</p>',unsafe_allow_html=True)

    _hmap_countries = [
        "USA","GBR","DEU","FRA","SGP","JPN","BRA","AUS","ARE","ZAF","CAN","IND","CHN","RUS",
        "KOR","NLD","SWE","CHE","MEX","ARG","IDN","SAU","TUR","POL","ESP","ITA","NOR","NZL",
    ]
    _hmap_rev = [
        random.uniform(350,500), random.uniform(280,420), random.uniform(200,340),
        random.uniform(180,300), random.uniform(220,380), random.uniform(250,400),
        random.uniform(90,160),  random.uniform(140,220), random.uniform(160,280),
        random.uniform(50,100),  random.uniform(170,260), random.uniform(130,230),
        random.uniform(200,320), random.uniform(80,150),  random.uniform(160,260),
        random.uniform(120,200), random.uniform(100,180), random.uniform(140,240),
        random.uniform(60,120),  random.uniform(40,90),   random.uniform(70,130),
        random.uniform(90,170),  random.uniform(70,130),  random.uniform(80,140),
        random.uniform(100,170), random.uniform(110,180), random.uniform(90,160),
        random.uniform(80,140),
    ]
    fig_heat = go.Figure(go.Choropleth(
        locations=_hmap_countries,
        z=_hmap_rev,
        locationmode="ISO-3",
        colorscale=[
            [0.0, "#000007"],
            [0.15,"#001a1a"],
            [0.35,"#003322"],
            [0.55,"#005544"],
            [0.75,"#007AFF"],
            [0.9, "#00CCAA"],
            [1.0, "#00FFCC"],
        ],
        showscale=True,
        colorbar=dict(
            title=dict(text="Rev $K/hr", font=dict(color="#444", size=9)),
            tickfont=dict(color="#444", size=8),
            bgcolor="#000007", bordercolor="#07071a", borderwidth=1,
            thickness=10, len=0.6,
        ),
        marker=dict(line=dict(color="#07071a", width=0.4)),
        hovertemplate="<b>%{location}</b><br>Revenue: $%{z:.0f}K/hr<extra></extra>",
    ))
    fig_heat.update_geos(
        showland=True, landcolor="#04040f",
        showocean=True, oceancolor="#02020c",
        showcountries=True, countrycolor="#0a0a1a", countrywidth=0.3,
        showcoastlines=False, showframe=False,
        bgcolor="#000007", projection_type="natural earth",
    )
    fig_heat.update_layout(
        paper_bgcolor="#000007", geo_bgcolor="#000007",
        margin=dict(l=0,r=0,t=0,b=0), height=360,
        font=dict(color="#444"),
    )
    st.plotly_chart(fig_heat, width='stretch', key="rev_heat")


# ══════════════════════════════════════════════════════════════════════════════
# 📊 REVENUE INTELLIGENCE
# ══════════════════════════════════════════════════════════════════════════════
with t_rev:
    st.markdown("### Enterprise Revenue Intelligence")
    months=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    rev=[10,30,45,60,90,150,200,240,310,380,420,500]
    costs=[8,20,28,35,50,80,105,120,145,170,185,210]
    profit=[r-c for r,c in zip(rev,costs)]
    nodes_=[2,4,4,5,7,10,12,13,14,16,16,16]
    rc1,rc2=st.columns(2)
    with rc1:
        fr=go.Figure()
        fr.add_trace(go.Scatter(x=months,y=rev,fill="tozeroy",fillcolor="rgba(0,255,204,.07)",line=dict(color="#00FFCC",width=2.2),name="Revenue"))
        fr.add_trace(go.Scatter(x=months,y=costs,fill="tozeroy",fillcolor="rgba(0,122,255,.05)",line=dict(color="#007AFF",width=1.8,dash="dot"),name="Cost"))
        fr.add_trace(go.Scatter(x=months,y=profit,line=dict(color="#5B00FF",width=1.5,dash="dash"),name="Profit"))
        fr.update_layout(title="Revenue · Cost · Profit ($K)",paper_bgcolor="#000007",plot_bgcolor="#000007",
            font=dict(color="#444"),legend=dict(bgcolor="#030310",bordercolor="#0a0a1a"),
            xaxis=dict(gridcolor="#07071a",zeroline=False),yaxis=dict(gridcolor="#07071a",zeroline=False),
            margin=dict(l=20,r=20,t=38,b=18),height=280)
        st.plotly_chart(fr,width='stretch')
    with rc2:
        fn=go.Figure()
        fn.add_trace(go.Bar(x=months,y=nodes_,marker=dict(color=nodes_,colorscale=[[0,"#0d001a"],[.5,"#007AFF"],[1,"#00FFCC"]],showscale=False)))
        fn.update_layout(title="Active Global Nodes",paper_bgcolor="#000007",plot_bgcolor="#000007",
            font=dict(color="#444"),xaxis=dict(gridcolor="#07071a",zeroline=False),
            yaxis=dict(gridcolor="#07071a",zeroline=False),margin=dict(l=20,r=20,t=38,b=18),height=280)
        st.plotly_chart(fn,width='stretch')
    st.divider()
    rs1,rs2,rs3,rs4,rs5,rs6=st.columns(6)
    with rs1: st.metric("Total Rev","$2.435M","+42%")
    with rs2: st.metric("Net Profit","$1.18M","+38%")
    with rs3: st.metric("ARR","$29.2M","+61%")
    with rs4: st.metric("Margin","48.5%","+3.2%")
    with rs5: st.metric("Txns","1.24M","+18%")
    with rs6: st.metric("CLTV","$4,820","+12%")
    st.divider()
    nd2={"Node":[n[0] for n in _NODES],"Region":[n[1] for n in _NODES],
         "Status":node_statuses,
         "Load %":node_loads,"Lat ms":node_lats,"Jobs/s":node_jobs,
         "Rev/hr($K)":[round(random.uniform(8,45),1) for _ in _NODES]}
    st.dataframe(pd.DataFrame(nd2),width='stretch',hide_index=True)


# ══════════════════════════════════════════════════════════════════════════════
# 💻 IRIS DEVELOPER HUB
# ══════════════════════════════════════════════════════════════════════════════
with t_dev:
    st.markdown("### IRIS Developer Hub — Build, Code & Deploy")
    st.markdown('<p style="color:#333;font-size:.78rem;margin-top:-8px;">Integrated IDE · Neural Compiler · One-Click Global Deployment</p>',unsafe_allow_html=True)

    _FILES = {
        "main.iris":      st.session_state.ide_code,
        "neural.config":  '{\n  "model": "iris-47b",\n  "precision": "fp16",\n  "gpus": 8,\n  "mesh": "global-14",\n  "max_batch": 2048\n}',
        "deploy.toml":    '[deploy]\nregions = ["global"]\ntier = "supreme"\nauto_scale = true\nmin_nodes = 4\nmax_nodes = 32',
        "README.md":      "# IRIS SUPREME App\n\nBuilt on IRIS Neural Cloud.\nDeploy globally with one command.",
        "assets/logo.svg":"<svg><!-- IRIS Logo --></svg>",
    }
    _LANG_MAP = {
        "main.iris":"python","neural.config":"json",
        "deploy.toml":"toml","README.md":"markdown","assets/logo.svg":"html"
    }

    dev_l, dev_c, dev_r = st.columns([1, 3, 1.5])

    with dev_l:
        st.markdown('<span style="font-size:.64rem;letter-spacing:.18em;color:#333;">FILE EXPLORER</span>',unsafe_allow_html=True)
        st.markdown('<div style="font-size:.7rem;color:#1a1a1a;font-family:Share Tech Mono,monospace;margin-bottom:6px;">📁 iris-supreme-app/</div>',unsafe_allow_html=True)
        for fname in _FILES:
            is_active = st.session_state.ide_file == fname
            icon = "📄" if "." in fname else "📁"
            cls = "ide-file ide-file-active" if is_active else "ide-file"
            if st.button(f"  {icon} {fname}",key=f"file_{fname}"):
                st.session_state.ide_file = fname; st.rerun()
        st.divider()
        st.markdown('<span style="font-size:.64rem;letter-spacing:.18em;color:#333;">EXTENSIONS</span>',unsafe_allow_html=True)
        for ext in ["🧠 Neural Debugger","⚡ GPU Profiler","🌐 Mesh Inspector","🔒 Sec Scanner"]:
            st.markdown(f'<div style="font-size:.7rem;color:#222;padding:3px 4px;font-family:Share Tech Mono,monospace;">{ext}</div>',unsafe_allow_html=True)

    with dev_c:
        cur_file = st.session_state.ide_file
        cur_lang = _LANG_MAP.get(cur_file,"python")
        cur_code = _FILES.get(cur_file,"")
        st.markdown(f'<div style="font-size:.65rem;color:#444;font-family:Share Tech Mono,monospace;margin-bottom:4px;padding:4px 8px;background:#02020c;border-radius:4px 4px 0 0;border:1px solid #07071a;">📄 {cur_file} &nbsp;·&nbsp; <span style="color:#00FFCC88;">{cur_lang.upper()}</span></div>',unsafe_allow_html=True)
        edited = st.text_area("##", value=cur_code, key=f"editor_{cur_file}", label_visibility="collapsed", height=340)
        _FILES[cur_file] = edited

        bc1,bc2,bc3,bc4=st.columns(4)
        with bc1:
            if st.button("▶ RUN",key="run_code"):
                st.session_state.ide_output=[
                    ("cmd",f"$ iris run {cur_file}"),
                    ("out","→ Compiling with IRIS Neural Compiler v4.0..."),
                    ("out","→ Optimizing IR for H100 SXM5 tensor cores..."),
                    ("out",f"→ Loaded model iris-47b (47.1B params, fp16)"),
                    ("out","→ Connecting to Global Mesh (14 nodes)..."),
                    ("ok", "✓ Build successful in 1.24s"),
                    ("ok", "✓ App running at iris://supreme-app.iris.global/"),
                ]
        with bc2:
            if st.button("🔨 BUILD",key="build_code"):
                st.session_state.ide_output=[
                    ("cmd","$ iris build --target=production"),
                    ("out","→ Running static analysis..."),
                    ("out","→ Type-checking neural graph..."),
                    ("out","→ Bundling assets (14.2 MB)..."),
                    ("ok", "✓ Production build ready in 2.87s"),
                    ("ok", "✓ Output: ./dist/iris-supreme-app.bin"),
                ]
        with bc3:
            if st.button("🚀 DEPLOY",key="deploy_code"):
                pb2=st.progress(0)
                for p,m in [(15,"Authenticating..."),(35,"Pushing to 14 nodes..."),(60,"Health checks..."),(85,"Warming CDN..."),(100,"Live!")]:
                    pb2.progress(p); time.sleep(.3)
                st.session_state.ide_output=[
                    ("cmd","$ iris deploy --tier=supreme --regions=global"),
                    ("ok","✓ Deployed to Node-01 [US-East]"),
                    ("ok","✓ Deployed to Node-03 [EU-Central]"),
                    ("ok","✓ Deployed to Node-05 [APAC-SG]"),
                    ("ok","✓ All 14 nodes live"),
                    ("ok","✓ 🔒 URL: https://supreme-app.iris.global"),
                ]
        with bc4:
            if st.button("🛑 STOP",key="stop_code"):
                st.session_state.ide_output=[("err","✗ Process terminated by user")]

    with dev_r:
        st.markdown('<span style="font-size:.64rem;letter-spacing:.18em;color:#333;">TERMINAL</span>',unsafe_allow_html=True)
        out_html="".join(
            f'<div class="terminal-line term-{cls}">{msg}</div>'
            for cls,msg in (st.session_state.ide_output or [("out","Ready. Press ▶ RUN to execute.")])
        )
        st.markdown(f'<div style="background:#01010a;border:1px solid #07071a;border-radius:8px;padding:.7rem;max-height:280px;overflow-y:auto;">{out_html}</div>',unsafe_allow_html=True)
        st.divider()
        st.markdown('<span style="font-size:.64rem;letter-spacing:.18em;color:#333;">DEPLOYMENT STATS</span>',unsafe_allow_html=True)
        st.markdown(f"""<div class="glass">
            <div style="font-size:.7rem;color:#333;margin-bottom:4px;">Build Time <span style="color:#00FFCC;float:right;">1.24s</span></div>
            <div style="font-size:.7rem;color:#333;margin-bottom:4px;">Bundle Size <span style="color:#007AFF;float:right;">14.2 MB</span></div>
            <div style="font-size:.7rem;color:#333;margin-bottom:4px;">Nodes <span style="color:#fff;float:right;">14 / 14</span></div>
            <div style="font-size:.7rem;color:#333;margin-bottom:4px;">Uptime <span style="color:#00FFCC;float:right;">99.97%</span></div>
            <div style="font-size:.7rem;color:#333;">Status <span style="color:#00FFCC;float:right;font-weight:800;">LIVE 🔒</span></div>
        </div>""",unsafe_allow_html=True)

    # ── GAME ENGINE ────────────────────────────────────────────────────────────
    st.divider()
    st.markdown("#### IRIS Game Engine — AAA Studio")
    st.markdown('<p style="color:#333;font-size:.76rem;margin-top:-8px;">Build, compile and deploy AAA games and large-scale simulations directly from this hub</p>',unsafe_allow_html=True)

    ge1, ge2, ge3 = st.columns([1.5, 2, 1.5])
    with ge1:
        st.markdown("""<div class="glass">
        <div style="font-size:.62rem;color:#00FFCC77;letter-spacing:.2em;margin-bottom:10px;">GAME TEMPLATES</div>""", unsafe_allow_html=True)
        _templates = [
            ("🌌","Neural Universe Sim",    "SciFi / Open World"),
            ("⚔️","IRIS Combat Engine",     "AAA FPS / Tactical"),
            ("🏙️","Megacity Builder Pro",   "Strategy / City Sim"),
            ("🤖","AI Battle Arena",        "MOBA / Real-Time"),
            ("🚀","Zero-Gravity Racer",     "Racing / Physics"),
            ("🧬","BioSim: Evolution",      "Simulation / Neural"),
        ]
        for icon,name,genre in _templates:
            st.markdown(f'<div style="display:flex;align-items:center;gap:8px;padding:5px 4px;border-bottom:1px solid #07071a;">'
                        f'<span style="font-size:.9rem;">{icon}</span>'
                        f'<div><div style="font-size:.72rem;color:#555;font-weight:700;">{name}</div>'
                        f'<div style="font-size:.62rem;color:#222;">{genre}</div></div></div>',unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with ge2:
        _game_sel = st.selectbox("Select Game Project", [t[1] for t in _templates], label_visibility="collapsed", key="ge_sel")
        _game_qual = st.selectbox("Render Quality", ["Ultra (8K RT)","High (4K)","Balanced (1080p)","Performance"], label_visibility="collapsed", key="ge_qual")
        _ge_cols = st.columns(3)
        with _ge_cols[0]:
            if st.button("🎮 COMPILE", key="ge_compile"):
                st.session_state.game_engine_log = [
                    ("cmd", f"$ iris-engine compile \"{_game_sel}\" --quality={_game_qual.split()[0]}"),
                    ("out", "→ Parsing scene graph (2,847 nodes)..."),
                    ("out", "→ Compiling HLSL shaders (1,204 passes)..."),
                    ("out", "→ Baking global illumination (Ray Tracing)..."),
                    ("out", "→ Optimizing physics BLAS/TLAS structures..."),
                    ("out", "→ Compressing assets: textures, meshes, audio..."),
                    ("ok",  "✓ Compiled in 14.2s — 0 errors, 2 warnings"),
                    ("ok",  f"✓ Build: ./dist/{_game_sel.replace(' ','_')}.iris-game"),
                ]
        with _ge_cols[1]:
            if st.button("▶ PREVIEW", key="ge_preview"):
                st.session_state.game_engine_log = [
                    ("cmd", f"$ iris-engine preview \"{_game_sel}\" --live"),
                    ("out", "→ Launching Neural Renderer v4.0..."),
                    ("out", "→ GPU: 8 × H100 — 80 GB VRAM each"),
                    ("out", "→ RT Cores: 4th gen, 328 RT-TFLOPS"),
                    ("out", "→ Target: 120 FPS @ 8K, Ray Traced GI"),
                    ("ok",  "✓ Preview running at iris://game-preview.iris.global"),
                ]
        with _ge_cols[2]:
            if st.button("🌐 SHIP", key="ge_ship"):
                pb3=st.progress(0)
                for p,m in [(20,"Packaging..."),(50,"Signing..."),(80,"Pushing to CDN..."),(100,"Live!")]:
                    pb3.progress(p); time.sleep(.28)
                st.session_state.game_engine_log = [
                    ("cmd", f"$ iris-engine ship \"{_game_sel}\" --platform=all"),
                    ("ok",  "✓ Published to IRIS Game Store"),
                    ("ok",  "✓ Published to Steam (via bridge)"),
                    ("ok",  "✓ Published to Console Cloud (Xbox/PS)"),
                    ("ok",  f"✓ Live URL: https://play.iris.global/{_game_sel.replace(' ','-').lower()}"),
                ]

        ge_log = st.session_state.game_engine_log or [("out","Select a project and press COMPILE to begin")]
        ge_html="".join(f'<div class="terminal-line term-{c}">{m}</div>' for c,m in ge_log)
        st.markdown(f'<div style="background:#01010a;border:1px solid #07071a;border-radius:8px;padding:.7rem;min-height:130px;margin-top:.5rem;">{ge_html}</div>',unsafe_allow_html=True)

    with ge3:
        st.markdown(f"""<div class="glass">
        <div style="font-size:.62rem;color:#00FFCC77;letter-spacing:.2em;margin-bottom:10px;">ENGINE SPECS</div>
        <div style="font-size:.7rem;color:#333;margin-bottom:5px;">Renderer <span style="color:#00FFCC;float:right;font-weight:700;">Neural RT v4</span></div>
        <div style="font-size:.7rem;color:#333;margin-bottom:5px;">Shaders <span style="color:#007AFF;float:right;">HLSL + IRIS-SL</span></div>
        <div style="font-size:.7rem;color:#333;margin-bottom:5px;">Physics <span style="color:#fff;float:right;">IRIS PhysX 5</span></div>
        <div style="font-size:.7rem;color:#333;margin-bottom:5px;">Audio <span style="color:#fff;float:right;">Spatial 3D AI</span></div>
        <div style="font-size:.7rem;color:#333;margin-bottom:5px;">AI NPCs <span style="color:#00FFCC;float:right;font-weight:700;">LLM-Powered</span></div>
        <div style="font-size:.7rem;color:#333;margin-bottom:5px;">Max Polys <span style="color:#fff;float:right;">28B / frame</span></div>
        <div style="font-size:.7rem;color:#333;margin-bottom:10px;">Target FPS <span style="color:#00FFCC;float:right;font-weight:700;">120 @ 8K</span></div>
        <div style="font-size:.62rem;color:#00FFCC44;letter-spacing:.15em;margin-bottom:6px;">ACTIVE PROJECTS</div>
        <div style="font-size:.7rem;color:#333;">Projects <span style="color:#fff;float:right;">6</span></div>
        <div style="font-size:.7rem;color:#333;margin-top:3px;">Total Assets <span style="color:#fff;float:right;">847 GB</span></div>
        <div style="font-size:.7rem;color:#333;margin-top:3px;">Collaborators <span style="color:#00FFCC;float:right;font-weight:700;">14</span></div>
        </div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# 💰 MARKET INTELLIGENCE & PAYOUTS
# ══════════════════════════════════════════════════════════════════════════════
with t_mkt:
    st.markdown("### Global Market Intelligence & Payout System")
    # Ticker strip
    ticker_html=""
    for sym in _MKT_SYMBOLS:
        hist=s.mkt_hist[sym]; price=s.mkt[sym]
        if len(hist)>1:
            chg=price-hist[0]; pct=chg/hist[0]*100 if hist[0]!=0 else 0
            arrow="▲" if chg>=0 else "▼"; cls="ticker-up" if chg>=0 else "ticker-dn"
            ticker_html+=f'<span class="ticker-item"><span class="ticker-sym">{sym}</span><span class="ticker-price">${price:,.2f}</span><span class="{cls}">{arrow} {pct:+.2f}%</span></span>'
    st.markdown(f'<div style="overflow-x:auto;white-space:nowrap;padding:.5rem 0;">{ticker_html}</div>',unsafe_allow_html=True)
    st.divider()

    # Price charts
    mc_row=st.columns(len(_MKT_SYMBOLS))
    for i,(sym,col_) in enumerate(zip(_MKT_SYMBOLS,mc_row)):
        with col_:
            hist=s.mkt_hist[sym]; price=s.mkt[sym]
            if len(hist)>1:
                chg=hist[-1]-hist[0]; pct=chg/hist[0]*100 if hist[0]!=0 else 0
                color="#00FFCC" if chg>=0 else "#FF4B6E"
                st.plotly_chart(_spark(hist,color),width='stretch',key=f"sp_{sym}")
                st.markdown(f'<div style="text-align:center;margin-top:-12px;"><div style="font-size:.75rem;font-weight:800;font-family:Share Tech Mono,monospace;color:#fff;">{sym}</div><div style="font-size:.7rem;color:#aaa;">${price:,.2f}</div><div style="font-size:.65rem;color:{color};">{pct:+.2f}%</div></div>',unsafe_allow_html=True)

    st.divider()
    pa,pb_=st.columns(2)

    with pa:
        st.markdown("**Portfolio Overview**")
        holdings={"BTC":0.42,"ETH":8.5,"SOL":320,"NVDA":45,"MSFT":120,"GOOGL":80,"IRIS":50000}
        rows_=[]
        for sym,qty in holdings.items():
            price=s.mkt[sym]; val=price*qty
            hist=s.mkt_hist[sym]
            chg=(hist[-1]-hist[0])/hist[0]*100 if len(hist)>1 and hist[0]!=0 else 0
            rows_.append({"Asset":sym,"Qty":qty,"Price":f"${price:,.2f}","Value":f"${val:,.2f}","Change":f"{chg:+.2f}%"})
        df_p=pd.DataFrame(rows_)
        st.dataframe(df_p,width='stretch',hide_index=True)
        total_val=sum(s.mkt[sym]*qty for sym,qty in holdings.items())
        st.metric("Portfolio Value",f"${total_val:,.2f}")

    with pb_:
        st.markdown("**Active Payout Ledger**")
        if not s.payouts:
            st.markdown('<p style="color:#222;font-size:.75rem;">No payouts processed yet. Enable Auto-Refresh to simulate live activity.</p>',unsafe_allow_html=True)
        else:
            pout_rows=[{"#":p["id"],"Time":p["ts"],"Destination":p["dest"][:14]+"...",
                        "Amount":f"{p['amount']:,.2f}","Currency":p["currency"],
                        "Status":p["status"],"Block":p["block"]} for p in reversed(s.payouts[-20:])]
            st.dataframe(pd.DataFrame(pout_rows),width='stretch',hide_index=True)
            total_paid=sum(p["amount"] for p in s.payouts)
            st.metric("Total Disbursed",f"${total_paid:,.2f}",delta=f"+{s.payouts[-1]['amount']:,.2f}" if s.payouts else None)


# ══════════════════════════════════════════════════════════════════════════════
# 🌐 NEURAL NETWORK
# ══════════════════════════════════════════════════════════════════════════════
with t_nn:
    st.markdown("### Neural Network Monitor")
    nn1,nn2,nn3=st.columns(3)
    ep_now=s.tick+247; ln=max(.00080,.00142-s.tick*.000005+random.uniform(-.00004,.00004))
    an=min(99.5,98.73+s.tick*.002+random.uniform(-.04,.04))
    with nn1:
        st.markdown("""<div class="glass"><div style="font-size:.6rem;color:#00FFCC77;letter-spacing:.2em;margin-bottom:9px;">TOPOLOGY</div>
            <div style="font-size:.76rem;color:#333;line-height:1.95;">
            Input &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;→ <span style='color:#00FFCC;font-weight:700;'>4,096</span><br>
            Hidden 1 → <span style='color:#007AFF;font-weight:700;'>16,384</span><br>
            Hidden 2 → <span style='color:#007AFF;font-weight:700;'>16,384</span><br>
            Hidden 3 → <span style='color:#5B00FF;font-weight:700;'>8,192</span><br>
            Output &nbsp;&nbsp;→ <span style='color:#00FFCC;font-weight:700;'>2,048</span>
            </div></div>""",unsafe_allow_html=True)
    with nn2:
        st.markdown(f"""<div class="glass"><div style="font-size:.6rem;color:#00FFCC77;letter-spacing:.2em;margin-bottom:9px;">TRAINING</div>
            <div style="font-size:.76rem;color:#333;line-height:1.95;">
            Epoch &nbsp;<span style='color:#fff;float:right;font-family:Orbitron,monospace;font-size:.8rem;'>{ep_now}/1000</span><br>
            Loss &nbsp;<span style='color:#fff;float:right;font-family:Share Tech Mono,monospace;'>{ln:.5f}</span><br>
            Acc &nbsp;<span style='color:#00FFCC;float:right;font-weight:700;'>{an:.2f}%</span><br>
            Val &nbsp;<span style='color:#00FFCC;float:right;font-weight:700;'>{an-.82:.2f}%</span>
            </div></div>""",unsafe_allow_html=True)
    with nn3:
        st.markdown("""<div class="glass"><div style="font-size:.6rem;color:#00FFCC77;letter-spacing:.2em;margin-bottom:9px;">HARDWARE</div>
            <div style="font-size:.76rem;color:#333;line-height:1.95;">
            GPUs &nbsp;<span style='color:#fff;float:right;'>8 × H100 SXM5</span><br>
            VRAM &nbsp;<span style='color:#fff;float:right;'>640 GB HBM3</span><br>
            NVLink <span style='color:#00FFCC;float:right;font-weight:700;'>900 GB/s</span><br>
            PCIe &nbsp;<span style='color:#007AFF;float:right;'>Gen5 × 64</span>
            </div></div>""",unsafe_allow_html=True)
    ep_=[*range(1,ep_now+1)]; lv_=[1.8*np.exp(-.015*e)+random.uniform(0,.007) for e in ep_]
    av_=[99.5*(1-np.exp(-.022*e))+random.uniform(0,.12) for e in ep_]
    nl1,nl2=st.columns(2)
    with nl1:
        fl=go.Figure(); fl.add_trace(go.Scatter(x=ep_,y=lv_,line=dict(color="#FF4B6E",width=1.8),name="Loss"))
        fl.update_layout(title="Training Loss",paper_bgcolor="#000007",plot_bgcolor="#000007",
            font=dict(color="#444"),xaxis=dict(gridcolor="#07071a",title="Epoch"),
            yaxis=dict(gridcolor="#07071a",title="Loss"),margin=dict(l=20,r=20,t=35,b=18),height=260)
        st.plotly_chart(fl,width='stretch')
    with nl2:
        fa=go.Figure(); fa.add_trace(go.Scatter(x=ep_,y=av_,fill="tozeroy",fillcolor="rgba(0,255,204,.05)",line=dict(color="#00FFCC",width=1.8),name="Acc"))
        fa.update_layout(title="Accuracy (%)",paper_bgcolor="#000007",plot_bgcolor="#000007",
            font=dict(color="#444"),xaxis=dict(gridcolor="#07071a",title="Epoch"),
            yaxis=dict(gridcolor="#07071a",title="%"),margin=dict(l=20,r=20,t=35,b=18),height=260)
        st.plotly_chart(fa,width='stretch')


# ══════════════════════════════════════════════════════════════════════════════
# 🗂️ ALERTS HISTORY
# ══════════════════════════════════════════════════════════════════════════════
with t_hist:
    st.markdown("### Alerts History & Audit Trail")
    total=len(s.alert_history); nc=sum(1 for a in s.alert_history if a["level"]=="CRIT")
    nw=sum(1 for a in s.alert_history if a["level"]=="WARN")
    no=sum(1 for a in s.alert_history if not a["resolved"])
    na=sum(1 for a in s.alert_history if a["ack"])
    ha1,ha2,ha3,ha4,ha5=st.columns(5)
    with ha1: st.metric("Total",total)
    with ha2: st.metric("CRIT",nc)
    with ha3: st.metric("WARN",nw)
    with ha4: st.metric("Active",no)
    with ha5: st.metric("ACK'd",na)
    st.divider()
    hf1,hf2,hf3=st.columns([1,1,2])
    with hf1: fl_=st.selectbox("Level",["All","CRIT","WARN"],key="hfl")
    with hf2: fs_=st.selectbox("Status",["All","Active","Resolved"],key="hfs")
    with hf3:
        if st.button("✓ Acknowledge All Active",key="aaa"):
            for a in s.alert_history:
                if not a["resolved"]: a["ack"]=True
            st.rerun()
    hist_=list(reversed(s.alert_history))
    if fl_!="All": hist_=[a for a in hist_ if a["level"]==fl_]
    if fs_=="Active": hist_=[a for a in hist_ if not a["resolved"]]
    if fs_=="Resolved": hist_=[a for a in hist_ if a["resolved"]]
    if not hist_:
        st.markdown('<div class="glass" style="text-align:center;padding:2rem;"><div style="font-size:1.3rem;margin-bottom:6px;">✅</div><div style="color:#00FFCC66;font-size:.82rem;letter-spacing:.1em;">NO ALERT EVENTS RECORDED</div><div style="color:#222;font-size:.72rem;margin-top:3px;">All systems nominal</div></div>',unsafe_allow_html=True)
    else:
        st.markdown("""<div style="display:grid;grid-template-columns:36px 72px 100px 1fr 75px 72px 72px 62px 65px;gap:5px;padding:5px 8px;font-size:.62rem;letter-spacing:.14em;color:#222;border-bottom:1px solid #07071a;font-family:'Share Tech Mono',monospace;">
            <div>#</div><div>LEVEL</div><div>KEY</div><div>LABEL</div><div>PEAK</div><div>START</div><div>END</div><div>TICKS</div><div>STATUS</div></div>""",unsafe_allow_html=True)
        for a in hist_[:60]:
            lb=f'<span class="hb-crit">{a["level"]}</span>' if a["level"]=="CRIT" else f'<span class="hb-warn">{a["level"]}</span>'
            sb='<span class="hb-ok">RESOLVED</span>' if a["resolved"] else '<span class="hb-crit" style="animation:critglow 1.8s infinite;">ACTIVE</span>'
            ackb=' <span style="color:#00FFCC55;font-size:.62rem;">✓</span>' if a["ack"] else ""
            tc="#FF4B6E" if a["level"]=="CRIT" else "#FFB800"
            st.markdown(f'<div style="display:grid;grid-template-columns:36px 72px 100px 1fr 75px 72px 72px 62px 65px;gap:5px;padding:6px 8px;font-size:.7rem;border-bottom:1px solid #050510;align-items:center;">'
                        f'<div style="color:#1a1a1a;font-family:Share Tech Mono,monospace;">{a["id"]}</div><div>{lb}</div>'
                        f'<div style="color:#333;font-size:.65rem;font-family:Share Tech Mono,monospace;">{a["key"]}</div>'
                        f'<div style="color:#444;">{a["label"]}</div>'
                        f'<div style="color:{tc};font-weight:700;font-family:Share Tech Mono,monospace;">{a["peak"]:.1f}{a["unit"]}</div>'
                        f'<div style="color:#222;font-family:Share Tech Mono,monospace;font-size:.65rem;">{a["ts_start"]}</div>'
                        f'<div style="color:#1a1a1a;font-family:Share Tech Mono,monospace;font-size:.65rem;">{a["ts_end"] or "—"}</div>'
                        f'<div style="color:#222;font-family:Share Tech Mono,monospace;">{a["duration_ticks"]}</div>'
                        f'<div>{sb}{ackb}</div></div>',unsafe_allow_html=True)
        if len(hist_)>60:
            st.markdown(f'<p style="color:#1a1a1a;font-size:.7rem;padding:6px 8px;">… {len(hist_)-60} more entries</p>',unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# 🎤 VOICE COMMAND CENTER
# ══════════════════════════════════════════════════════════════════════════════
import streamlit.components.v1 as components

with t_voice:
    st.markdown("### IRIS Voice Command Center")
    st.markdown('<p style="color:#333;font-size:.78rem;margin-top:-8px;">Speak to IRIS directly — real-time neural speech recognition with AI command processing</p>', unsafe_allow_html=True)

    # ── Voice command definitions ───────────────────────────────────────────
    _VOICE_CMDS = {
        "show revenue":    ("📊", "Navigating to Revenue Intelligence — all financial streams are active and streaming.", "t_rev"),
        "show video":      ("🎥", "AI Video Engine is standing by. GPU cluster armed. Awaiting your DNA sequence.", "t_vid"),
        "show image":      ("🖼️", "Neural Image Manifestation Engine loaded. Latent space ready for sampling.", "t_img"),
        "show map":        ("🌍", "World Node Map active. All 14 satellite nodes online. Heatmap rendering.", "t_map"),
        "show markets":    ("💰", "Market Intelligence live. BTC, ETH, SOL and IRIS token feeds active.", "t_mkt"),
        "show developer":  ("💻", "Developer Hub unlocked. IDE and AAA Game Engine ready.", "t_dev"),
        "show neural":     ("🌐", "Neural Network Monitor online. Training metrics and topology view loaded.", "t_nn"),
        "show command":    ("⚡", "Returning to Command Center. All live telemetry streams active.", "t_cmd"),
        "show alerts":     ("🚨", "Alerts History loaded. Audit trail is current.", "t_hist"),
        "lock system":     ("🔒", "IRIS SUPREME entering secure standby. Shahenshah Protocol re-engaged.", None),
        "status":          ("📡", f"System status: {gpu_now:.0f}% GPU · {cpu_now:.0f}% CPU · {lat_now}ms latency · {jobs_now:,} active jobs. All 14 nodes online.", None),
        "system status":   ("📡", f"IRIS SUPREME — tick {s.tick} — GPU {gpu_now:.0f}% — VRAM {mem_now:.0f}% — Bandwidth {tp_now} TB/s.", None),
        "hello":           ("👋", "Welcome back, System Master. IRIS SUPREME is fully operational at your command.", None),
        "hello iris":      ("🤖", "System Master recognized. All 47 billion neural parameters are at your service.", None),
        "deploy":          ("🚀", "Initiating global deployment sequence across all 14 nodes. Shahenshah Protocol armed.", None),
        "help":            ("ℹ️", "Available commands: show revenue · show video · show image · show map · show markets · show developer · show neural · show alerts · status · lock system · deploy · hello iris", None),
        "who are you":     ("🧠", "I am IRIS SUPREME — a 47B parameter neural cloud command system running across 14 global nodes. Built for the System Master.", None),
        "shutdown":        ("⚠️", "HARD LOCK engaged. Neural pathways encrypted. Awaiting System Master authorization to resume.", None),
    }

    def _process_cmd(raw: str):
        raw = raw.strip().lower()
        for phrase, (icon, resp, nav) in _VOICE_CMDS.items():
            if phrase in raw:
                return icon, resp, nav
        return "🤖", f"Command received: '{raw.title()}'. Processing through IRIS neural graph... No exact match — try 'help' for available commands.", None

    # ── Voice Recognition Component ─────────────────────────────────────────
    components.html("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@700;900&display=swap');
    *{margin:0;padding:0;box-sizing:border-box;}
    body{background:#000007;display:flex;flex-direction:column;align-items:center;padding:16px;font-family:'Share Tech Mono',monospace;}
    .iris-voice{width:100%;max-width:680px;}
    .iris-header{text-align:center;margin-bottom:16px;}
    .iris-title{font-family:'Orbitron',monospace;font-size:1rem;font-weight:900;letter-spacing:.22em;
                background:linear-gradient(90deg,#00FFCC,#007AFF);-webkit-background-clip:text;-webkit-text-fill-color:transparent;}
    .iris-sub{font-size:.62rem;color:#222;letter-spacing:.18em;margin-top:3px;}
    .mic-ring{position:relative;width:90px;height:90px;margin:0 auto 14px;cursor:pointer;}
    .mic-ring .outer{position:absolute;inset:0;border-radius:50%;border:1.5px solid #00FFCC22;animation:ring 2.5s ease-in-out infinite;}
    .mic-ring .mid  {position:absolute;inset:12px;border-radius:50%;border:1.5px solid #00FFCC33;animation:ring 2.5s ease-in-out infinite .4s;}
    .mic-ring .inner{position:absolute;inset:24px;border-radius:50%;background:linear-gradient(135deg,#010118,#02022a);
                     border:2px solid #00FFCC44;display:flex;align-items:center;justify-content:center;
                     transition:all .2s;box-shadow:0 0 20px rgba(0,255,204,.08);}
    .mic-ring.active .inner{border-color:#FF4B6E;box-shadow:0 0 28px rgba(255,75,110,.35);}
    .mic-ring.active .outer{border-color:rgba(255,75,110,.3);animation:ringcrit 1s ease-in-out infinite;}
    .mic-ring.active .mid  {border-color:rgba(255,75,110,.25);animation:ringcrit 1s ease-in-out infinite .2s;}
    @keyframes ring    {0%,100%{transform:scale(1);opacity:.3;}50%{transform:scale(1.06);opacity:.7;}}
    @keyframes ringcrit{0%,100%{transform:scale(1);opacity:.5;}50%{transform:scale(1.1);opacity:1;}}
    .mic-icon{font-size:1.6rem;user-select:none;}
    .status-line{text-align:center;font-size:.68rem;letter-spacing:.14em;margin-bottom:12px;height:16px;}
    .s-idle   {color:#222;}
    .s-listen {color:#FF4B6E;animation:blink .9s step-end infinite;}
    .s-process{color:#FFB800;}
    .s-done   {color:#00FFCC;}
    @keyframes blink{0%,100%{opacity:1;}50%{opacity:.2;}}
    .waveform{display:flex;align-items:center;justify-content:center;gap:3px;height:32px;margin-bottom:12px;}
    .bar{width:3px;border-radius:3px;background:linear-gradient(180deg,#00FFCC,#007AFF);transition:height .1s ease;}
    .bar.idle{background:#111;height:4px!important;}
    .transcript-box{background:#01010a;border:1px solid #00FFCC18;border-radius:8px;padding:10px 14px;
                    min-height:44px;font-size:.78rem;color:#00FFCC;letter-spacing:.04em;margin-bottom:12px;
                    font-family:'Share Tech Mono',monospace;transition:border-color .2s;}
    .transcript-box.active{border-color:#00FFCC55;}
    .btn-row{display:flex;gap:8px;justify-content:center;}
    .btn{border:none;border-radius:6px;padding:8px 22px;font-family:'Share Tech Mono',monospace;
         font-size:.72rem;letter-spacing:.1em;font-weight:700;cursor:pointer;transition:all .2s;text-transform:uppercase;}
    .btn-speak{background:linear-gradient(135deg,#00FFCC,#007AFF);color:#000;}
    .btn-speak:hover{box-shadow:0 0 20px rgba(0,255,204,.35);transform:translateY(-1px);}
    .btn-speak.recording{background:linear-gradient(135deg,#FF4B6E,#CC0033);color:#fff;}
    .btn-send{background:#02020e;color:#00FFCC;border:1px solid #00FFCC33;}
    .btn-send:hover{border-color:#00FFCC88;}
    .btn-clear{background:#02020e;color:#333;border:1px solid #111;}
    .support-note{text-align:center;font-size:.6rem;color:#111;margin-top:10px;letter-spacing:.1em;}
    </style>
    <div class="iris-voice">
      <div class="iris-header">
        <div class="iris-title">◈ IRIS VOICE NEURAL INTERFACE ◈</div>
        <div class="iris-sub">SPEECH RECOGNITION ENGINE · COMMAND PROCESSOR V4.0</div>
      </div>
      <div class="mic-ring" id="micRing" onclick="toggleListen()">
        <div class="outer"></div><div class="mid"></div>
        <div class="inner"><span class="mic-icon">🎤</span></div>
      </div>
      <div class="status-line s-idle" id="statusLine">AWAITING VOICE COMMAND</div>
      <div class="waveform" id="waveform"></div>
      <div class="transcript-box" id="transcriptBox">[ Speak or type your command below ]</div>
      <div class="btn-row">
        <button class="btn btn-speak" id="speakBtn" onclick="toggleListen()">▶ SPEAK</button>
        <button class="btn btn-send" onclick="sendCommand()">⚡ SEND COMMAND</button>
        <button class="btn btn-clear" onclick="clearTranscript()">✕ CLEAR</button>
      </div>
      <div class="support-note" id="supportNote"></div>
    </div>
    <script>
    // Build waveform bars
    const wf = document.getElementById('waveform');
    for(let i=0;i<28;i++){const b=document.createElement('div');b.className='bar idle';b.style.height='4px';wf.appendChild(b);}
    const bars = wf.querySelectorAll('.bar');

    let recognition = null;
    let isListening = false;
    let animFrame = null;
    let transcript = '';

    const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
    const supportNote = document.getElementById('supportNote');

    if(!SpeechRec){
      supportNote.textContent = '⚠ Speech recognition requires Chrome or Edge — use the text input below';
      document.getElementById('speakBtn').disabled = true;
      document.getElementById('speakBtn').style.opacity = '.3';
    } else {
      supportNote.textContent = 'Works best in Chrome / Edge — tap SPEAK and allow microphone access';
      recognition = new SpeechRec();
      recognition.continuous = false;
      recognition.interimResults = true;
      recognition.lang = 'en-US';

      recognition.onstart = () => {
        isListening = true;
        document.getElementById('speakBtn').textContent = '■ STOP';
        document.getElementById('speakBtn').className = 'btn btn-speak recording';
        document.getElementById('statusLine').textContent = '● LISTENING — SPEAK NOW';
        document.getElementById('statusLine').className = 'status-line s-listen';
        document.getElementById('micRing').classList.add('active');
        document.getElementById('transcriptBox').textContent = '...';
        document.getElementById('transcriptBox').classList.add('active');
        animateBars();
      };
      recognition.onresult = (e) => {
        let interim = '', final_ = '';
        for(let i=e.resultIndex;i<e.results.length;i++){
          if(e.results[i].isFinal) final_ += e.results[i][0].transcript;
          else interim += e.results[i][0].transcript;
        }
        transcript = (final_ || interim).trim();
        document.getElementById('transcriptBox').textContent = transcript || '...';
        if(final_){ stopListening(); fillStreamlitInput(transcript); }
      };
      recognition.onerror = (e) => {
        stopListening();
        document.getElementById('statusLine').textContent = 'ERROR: ' + e.error.toUpperCase();
        document.getElementById('statusLine').className = 'status-line s-process';
      };
      recognition.onend = () => { if(isListening) stopListening(); };
    }

    function toggleListen(){
      if(!recognition) return;
      if(isListening){ recognition.stop(); stopListening(); }
      else { try{ recognition.start(); } catch(e){} }
    }
    function stopListening(){
      isListening = false;
      cancelAnimationFrame(animFrame);
      bars.forEach(b=>{ b.className='bar idle'; b.style.height='4px'; });
      document.getElementById('speakBtn').textContent = '▶ SPEAK';
      document.getElementById('speakBtn').className = 'btn btn-speak';
      document.getElementById('statusLine').textContent = transcript ? 'COMMAND CAPTURED — PRESS SEND' : 'AWAITING VOICE COMMAND';
      document.getElementById('statusLine').className = transcript ? 'status-line s-done' : 'status-line s-idle';
      document.getElementById('micRing').classList.remove('active');
      document.getElementById('transcriptBox').classList.remove('active');
    }
    function animateBars(){
      bars.forEach(b=>{ b.className='bar'; b.style.height=Math.floor(4+Math.random()*26)+'px'; });
      animFrame = requestAnimationFrame(()=>{ if(isListening) animateBars(); });
    }
    function clearTranscript(){
      transcript='';
      document.getElementById('transcriptBox').textContent='[ Speak or type your command below ]';
      document.getElementById('statusLine').textContent='AWAITING VOICE COMMAND';
      document.getElementById('statusLine').className='status-line s-idle';
    }
    function fillStreamlitInput(text){
      try{
        const inputs = window.parent.document.querySelectorAll('input[type=text]');
        inputs.forEach(inp=>{
          if(inp.placeholder && inp.placeholder.toLowerCase().includes('voice')){
            const setter = Object.getOwnPropertyDescriptor(window.parent.HTMLInputElement.prototype,'value').set;
            setter.call(inp, text);
            inp.dispatchEvent(new Event('input',{bubbles:true}));
          }
        });
      }catch(e){}
    }
    function sendCommand(){
      if(transcript){ fillStreamlitInput(transcript); }
    }
    </script>
    """, height=360)

    # ── Streamlit command input & processor ────────────────────────────────
    vc1, vc2 = st.columns([5, 1])
    with vc1:
        _cmd_input = st.text_input(
            "Voice command",
            placeholder="Voice command appears here — or type directly (try: status, show revenue, hello iris, help)...",
            key="voice_cmd_text",
            label_visibility="collapsed"
        )
    with vc2:
        _send_pressed = st.button("⚡ EXECUTE", key="voice_send")

    if _send_pressed and _cmd_input.strip():
        _icon, _response, _nav = _process_cmd(_cmd_input.strip())
        _ts = datetime.datetime.now().strftime("%H:%M:%S")
        st.session_state.voice_cmd_history.append({
            "ts": _ts, "cmd": _cmd_input.strip(),
            "icon": _icon, "response": _response,
        })
        st.session_state.voice_last_cmd = _cmd_input.strip()
        if _cmd_input.strip().lower() in ("lock system","shutdown"):
            st.session_state.card_swiped = False
        st.rerun()

    # ── Latest IRIS response ─────────────────────────────────────────────────
    if st.session_state.voice_cmd_history:
        _last = st.session_state.voice_cmd_history[-1]
        st.markdown(f"""
        <div style="background:linear-gradient(135deg,rgba(0,255,204,.03),rgba(0,122,255,.02));
                    border:1px solid rgba(0,255,204,.12);border-radius:12px;padding:1.2rem 1.4rem;margin:.5rem 0;">
            <div style="display:flex;align-items:flex-start;gap:14px;">
                <div style="font-size:1.5rem;margin-top:2px;">{_last['icon']}</div>
                <div style="flex:1;">
                    <div style="font-size:.62rem;color:#333;letter-spacing:.2em;font-family:'Share Tech Mono',monospace;margin-bottom:5px;">
                        IRIS RESPONSE &nbsp;·&nbsp; {_last['ts']}
                    </div>
                    <div style="font-size:.82rem;color:#00FFCC;font-weight:600;line-height:1.5;">
                        {_last['response']}
                    </div>
                    <div style="font-size:.68rem;color:#1a1a1a;font-family:'Share Tech Mono',monospace;margin-top:6px;">
                        COMMAND: "{_last['cmd'].upper()}"
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    # ── Quick command shortcuts ──────────────────────────────────────────────
    st.markdown('<span style="font-size:.66rem;letter-spacing:.18em;color:#444;">⚡ QUICK COMMANDS</span>', unsafe_allow_html=True)
    _qcmds = [
        ("📡 Status",       "status"),
        ("👋 Hello IRIS",   "hello iris"),
        ("🤖 Who are you",  "who are you"),
        ("📊 Revenue",      "show revenue"),
        ("🌍 World Map",    "show map"),
        ("💰 Markets",      "show markets"),
        ("💻 Dev Hub",      "show developer"),
        ("❓ Help",         "help"),
    ]
    _qcols = st.columns(8)
    for _i, (_qlabel, _qcmd) in enumerate(_qcmds):
        with _qcols[_i]:
            if st.button(_qlabel, key=f"qcmd_{_i}"):
                _icon2, _resp2, _ = _process_cmd(_qcmd)
                _ts2 = datetime.datetime.now().strftime("%H:%M:%S")
                st.session_state.voice_cmd_history.append({
                    "ts": _ts2, "cmd": _qcmd, "icon": _icon2, "response": _resp2,
                })
                st.rerun()

    # ── Command history log ─────────────────────────────────────────────────
    if len(st.session_state.voice_cmd_history) > 1:
        st.divider()
        st.markdown('<span style="font-size:.66rem;letter-spacing:.18em;color:#444;">🗂️ COMMAND HISTORY</span>', unsafe_allow_html=True)
        _hist_rows = "".join(
            f'<div style="display:flex;gap:10px;padding:6px 8px;border-bottom:1px solid #050510;align-items:flex-start;">'
            f'<span style="color:#1a1a1a;font-family:Share Tech Mono,monospace;font-size:.65rem;min-width:60px;">{e["ts"]}</span>'
            f'<span style="font-size:.9rem;">{e["icon"]}</span>'
            f'<div style="flex:1;">'
            f'<div style="font-size:.7rem;color:#00FFCC88;font-family:Share Tech Mono,monospace;">» {e["cmd"].upper()}</div>'
            f'<div style="font-size:.7rem;color:#444;margin-top:2px;">{e["response"][:120]}{"…" if len(e["response"])>120 else ""}</div>'
            f'</div></div>'
            for e in reversed(st.session_state.voice_cmd_history[-20:])
        )
        st.markdown(
            f'<div style="background:#01010a;border:1px solid #07071a;border-radius:10px;'
            f'max-height:320px;overflow-y:auto;">{_hist_rows}</div>',
            unsafe_allow_html=True
        )
        if st.button("🗑️ Clear History", key="clr_voice_hist"):
            st.session_state.voice_cmd_history = []
            st.rerun()


# ══════════════════════════════════════════════════════════════════════════════
# FOOTER
# ══════════════════════════════════════════════════════════════════════════════
st.divider()
ff1,ff2,ff3=st.columns([3,1,1])
with ff1:
    status_str="NOMINAL" if not _anow else f"ALERT ({len(_anow)})"
    st.markdown(f'<p style="color:#0d0d22;font-size:.65rem;letter-spacing:.1em;font-family:Share Tech Mono,monospace;margin:0;">IRIS GLOBAL © 2026 · NEURAL CLOUD ARCHITECTURE · SHAHENSHAH PROTOCOL · <span style="color:#00FFCC22;">ALL SYSTEMS {status_str}</span></p>',unsafe_allow_html=True)
with ff2:
    st.markdown('<p style="color:#0d0d22;font-size:.65rem;text-align:center;font-family:Share Tech Mono,monospace;">v4.0.0-supreme</p>',unsafe_allow_html=True)
with ff3:
    st.markdown(f'<p style="color:#0d0d22;font-size:.65rem;text-align:right;font-family:Share Tech Mono,monospace;">TICK {s.tick:,} · 14 NODES</p>',unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# AUTO-REFRESH
# ══════════════════════════════════════════════════════════════════════════════
if s.live_mode:
    time.sleep(s.refresh_interval)
    st.rerun()

