import re

V2 = "index.html"

with open(V2, 'r', encoding='utf-8') as f:
    html = f.read()

# ────────────────────────────────────────────────────────────────
# NEW PREMIUM CSS — replaces everything inside <style>...</style>
# ────────────────────────────────────────────────────────────────
NEW_CSS = """
        /* ═══════════════════════════════════════
           SAQUIMI DASHBOARD V2 — Premium Styles
           Best-practice CSS: custom properties,
           layered animations, micro-interactions,
           accessible focus states, clean layout.
        ═══════════════════════════════════════ */

        /* ── FONTS ── */
        @font-face {
            font-family: 'Special Gothic';
            src: url('./assets/font/Special Gothic Expanded One/SpecialGothicExpandedOne-Regular.ttf') format('truetype');
            font-weight: 400; font-style: normal; font-display: swap;
        }
        @font-face {
            font-family: 'Teachers';
            src: url('./assets/font/Teachers/static/Teachers-Regular.ttf') format('truetype');
            font-weight: 400; font-style: normal; font-display: swap;
        }
        @font-face {
            font-family: 'Teachers';
            src: url('./assets/font/Teachers/static/Teachers-Medium.ttf') format('truetype');
            font-weight: 500; font-style: normal; font-display: swap;
        }
        @font-face {
            font-family: 'Teachers';
            src: url('./assets/font/Teachers/static/Teachers-SemiBold.ttf') format('truetype');
            font-weight: 600; font-style: normal; font-display: swap;
        }
        @font-face {
            font-family: 'Teachers';
            src: url('./assets/font/Teachers/static/Teachers-Bold.ttf') format('truetype');
            font-weight: 700; font-style: normal; font-display: swap;
        }

        /* ── DESIGN TOKENS ── */
        :root {
            /* Brand */
            --navy:      #12507F;
            --navy-dk:   #0a2d47;
            --navy-xs:   #061120;
            --bg:        #071423;
            --mint:      #29DEA1;
            --teal:      #27A089;
            --light:     #E9EFF4;
            --text:      #e9eff4;
            --muted:     #6b8fa8;
            --dim:       #1c3f5c;
            --red:       #ef4444;
            --yellow:    #f59e0b;
            --green:     #10b981;

            /* Surfaces */
            --surface:   rgba(18, 80, 127, 0.16);
            --surface-2: rgba(18, 80, 127, 0.28);
            --card:      rgba(18, 80, 127, 0.36);
            --glass:     rgba(7, 20, 35, 0.72);

            /* Borders */
            --border:    rgba(41, 222, 161, 0.12);
            --border-md: rgba(41, 222, 161, 0.30);
            --border-hi: rgba(41, 222, 161, 0.55);

            /* Gradients */
            --grad-mint:  linear-gradient(135deg, var(--navy), var(--teal));
            --grad-glow:  linear-gradient(90deg, var(--mint), var(--teal));

            /* Shadows */
            --shadow-sm:  0 1px 4px rgba(0,0,0,.25);
            --shadow-md:  0 4px 24px rgba(0,0,0,.40);
            --shadow-lg:  0 12px 48px rgba(0,0,0,.55);
            --shadow-glow: 0 0 28px rgba(41,222,161,.15);

            /* Transitions */
            --ease:       cubic-bezier(.25,.46,.45,.94);
            --ease-out:   cubic-bezier(0,.55,.45,1);
            --dur-fast:   150ms;
            --dur-base:   220ms;
            --dur-slow:   360ms;

            /* Spacing */
            --space-sm:   8px;
            --space-md:   16px;
            --space-lg:   32px;
            --space-xl:   56px;
            --max-w:      1140px;
            --radius:     12px;
            --radius-lg:  20px;
        }

        /* ── RESET ── */
        *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

        html { scroll-behavior: smooth; }

        body {
            font-family: 'Teachers', system-ui, sans-serif;
            background: var(--bg);
            color: var(--text);
            min-height: 100vh;
            overflow-x: hidden;
            -webkit-font-smoothing: antialiased;
            -moz-osx-font-smoothing: grayscale;
        }

        h1, h2, h3, h4, h5 {
            font-family: 'Special Gothic', 'Teachers', sans-serif;
            font-weight: 400;
            line-height: 1.15;
        }

        /* ── CUSTOM SCROLLBAR ── */
        ::-webkit-scrollbar { width: 6px; height: 6px; }
        ::-webkit-scrollbar-track { background: var(--navy-xs); }
        ::-webkit-scrollbar-thumb {
            background: var(--dim);
            border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb:hover { background: var(--navy); }

        /* ── ACCESSIBLE FOCUS ── */
        :focus-visible {
            outline: 2px solid var(--mint);
            outline-offset: 3px;
            border-radius: 4px;
        }

        /* ── AMBIENT BACKGROUND EFFECTS ── */
        .page-blobs {
            position: fixed; inset: 0;
            pointer-events: none; z-index: 0; overflow: hidden;
        }
        .blob {
            position: absolute; border-radius: 50%;
            filter: blur(100px); will-change: transform;
        }
        .blob-1 {
            width: 640px; height: 640px;
            background: radial-gradient(circle, var(--mint), var(--teal));
            top: -200px; right: -120px; opacity: 0.065;
            animation: blobFloat 11s var(--ease) infinite;
        }
        .blob-2 {
            width: 480px; height: 480px;
            background: radial-gradient(circle, var(--teal), var(--navy));
            bottom: -130px; left: -90px; opacity: 0.07;
            animation: blobFloat 14s var(--ease) infinite reverse;
        }
        .blob-3 {
            width: 260px; height: 260px;
            background: var(--navy);
            top: 50%; left: 40%; opacity: 0.06;
            animation: blobFloat 8s var(--ease) infinite 2s;
        }
        @keyframes blobFloat {
            0%, 100% { transform: translate(0, 0)  scale(1);    }
            33%      { transform: translate(18px, -24px) scale(1.04); }
            66%      { transform: translate(-12px, 15px) scale(.96);  }
        }

        /* ── MOLECULAR DECORATIONS ── */
        .mol-deco {
            position: fixed; pointer-events: none; z-index: 0;
            user-select: none; opacity: 0.045; will-change: transform;
        }
        .mol-1 { width: 300px; top: 8%; right: 3%; animation: molFloat 16s var(--ease) infinite; }
        .mol-2 { width: 240px; bottom: 15%; left: 2%; animation: molFloat 12s var(--ease) infinite 4s; }
        @keyframes molFloat {
            0%, 100% { transform: translateY(0) rotate(0deg); }
            50%      { transform: translateY(-16px) rotate(5deg); }
        }

        /* ═══════════════════════
           LAYOUT — HEADER
        ═══════════════════════ */
        header {
            border-bottom: 1px solid var(--border);
            padding: 10px 40px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            position: sticky; top: 0;
            background: rgba(7, 20, 35, 0.88);
            backdrop-filter: blur(20px) saturate(1.4);
            -webkit-backdrop-filter: blur(20px) saturate(1.4);
            z-index: 100;
            transition: box-shadow var(--dur-base) var(--ease);
            gap: 16px;
        }
        header.scrolled { box-shadow: 0 4px 32px rgba(0,0,0,.5); }

        .logo-area { display: flex; align-items: center; gap: 12px; flex-shrink: 0; }
        .nav-logo-img { height: 36px; width: auto; display: block; transition: opacity var(--dur-base); }
        .nav-logo-img:hover { opacity: 0.85; }
        .logo-sub { font-size: 10px; color: var(--muted); font-weight: 500; letter-spacing: .5px; }

        .badge {
            display: inline-flex; align-items: center; gap: 8px;
            font-size: 11px; font-weight: 700; padding: 6px 14px;
            border-radius: 20px;
            background: rgba(41, 222, 161, 0.07);
            border: 1px solid var(--border-md);
            color: var(--mint); letter-spacing: .5px;
            white-space: nowrap;
        }
        .badge strong { color: #fff; }
        .badge::before {
            content: '';
            width: 6px; height: 6px;
            background: var(--mint); border-radius: 50%;
            animation: pulse 2.5s ease infinite;
        }
        @keyframes pulse {
            0%, 100% { opacity: 1; box-shadow: 0 0 0 0 rgba(41,222,161,.5); }
            50%       { opacity: .4; box-shadow: 0 0 0 6px rgba(41,222,161,0); }
        }

        /* Header controls */
        .header-controls { display: flex; align-items: center; gap: 10px; flex-shrink: 0; }

        /* ═══════════════════════
           LAYOUT — MAIN NAV
        ═══════════════════════ */
        .main-nav {
            display: flex;
            justify-content: center;
            gap: 4px;
            padding: 10px 40px;
            border-bottom: 1px solid var(--border);
            background: rgba(7, 20, 35, 0.45);
            backdrop-filter: blur(12px);
            position: sticky; top: 57px; z-index: 90;
            overflow-x: auto;
            scrollbar-width: none;
        }
        .main-nav::-webkit-scrollbar { display: none; }

        .main-tab-btn {
            display: inline-flex; align-items: center; gap: 7px;
            background: transparent;
            border: none;
            color: var(--muted);
            padding: 9px 18px;
            border-radius: 9px;
            font-size: 13px; font-weight: 600;
            cursor: pointer;
            transition: background var(--dur-fast), color var(--dur-fast), transform var(--dur-fast);
            font-family: inherit;
            white-space: nowrap;
            position: relative;
        }
        .main-tab-btn span { font-size: 15px; }
        .main-tab-btn:hover {
            color: var(--text);
            background: rgba(255, 255, 255, 0.06);
        }
        .main-tab-btn:active { transform: scale(.97); }
        .main-tab-btn.active {
            color: var(--mint);
            background: rgba(41, 222, 161, 0.10);
        }
        .main-tab-btn.active::after {
            content: '';
            position: absolute; bottom: -10px; left: 50%;
            transform: translateX(-50%);
            width: 20px; height: 2px;
            background: var(--mint);
            border-radius: 2px;
        }

        /* ═══════════════════════
           LAYOUT — MODULES
        ═══════════════════════ */
        .module-panel { display: none; padding-bottom: 80px; }
        .module-panel.active {
            display: block;
            animation: moduleIn var(--dur-slow) var(--ease-out) both;
        }
        @keyframes moduleIn {
            from { opacity: 0; transform: translateY(14px); }
            to   { opacity: 1; transform: translateY(0); }
        }

        /* ── HERO ── */
        .hero {
            padding: 52px 40px 28px;
            text-align: center;
            max-width: var(--max-w);
            margin: 0 auto;
            position: relative; z-index: 1;
        }
        .hero-tag {
            display: inline-flex; align-items: center; gap: 8px;
            font-size: 10px; font-weight: 700; letter-spacing: 2px;
            text-transform: uppercase; color: var(--mint);
            background: rgba(41, 222, 161, 0.07);
            border: 1px solid var(--border-md);
            padding: 5px 14px; border-radius: 20px;
            margin-bottom: 20px;
        }
        .hero h1 {
            font-size: clamp(26px, 4vw, 42px);
            font-weight: 400;
            line-height: 1.15;
            margin-bottom: 14px;
            letter-spacing: -.5px;
        }
        .hero h1 span {
            background: var(--grad-glow);
            -webkit-background-clip: text;
            background-clip: text;
            -webkit-text-fill-color: transparent;
            color: transparent;
        }
        .hero p { color: var(--muted); font-size: 15px; line-height: 1.7; max-width: 560px; margin: 0 auto; }

        /* ── CONTAINER ── */
        .container {
            max-width: var(--max-w);
            margin: 0 auto;
            padding: 32px 40px 0;
            position: relative; z-index: 1;
        }
        .tabs-wrapper {
            max-width: var(--max-w);
            margin: 0 auto;
            padding: 0 40px;
            position: relative; z-index: 1;
        }

        /* ── SECTION LABEL ── */
        .section-label {
            display: flex; align-items: center; gap: 8px;
            font-size: 10px; font-weight: 700;
            letter-spacing: 1.8px;
            text-transform: uppercase;
            color: var(--mint);
            margin-bottom: 16px;
        }
        .section-label::after {
            content: '';
            flex: 1; height: 1px;
            background: linear-gradient(90deg, var(--border), transparent);
        }

        /* ── CARD BOX ── */
        .card-box {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: var(--radius);
            padding: 24px;
            margin-bottom: 20px;
            backdrop-filter: blur(10px);
            transition: border-color var(--dur-base) var(--ease),
                        box-shadow var(--dur-base) var(--ease),
                        transform var(--dur-base) var(--ease);
        }
        .card-box:hover {
            border-color: var(--border-md);
            box-shadow: var(--shadow-glow);
            transform: translateY(-1px);
        }

        /* ── COPY BUTTON ── */
        .copy-btn {
            display: inline-flex; align-items: center; gap: 7px;
            padding: 9px 18px;
            background: rgba(41, 222, 161, .06);
            border: 1px solid var(--border-md);
            border-radius: 9px;
            color: var(--text);
            font-size: 12px; font-weight: 600;
            cursor: pointer;
            transition: all var(--dur-fast) var(--ease);
            font-family: 'Teachers', sans-serif;
            width: fit-content;
            margin-top: 16px;
            letter-spacing: .3px;
        }
        .copy-btn:hover {
            border-color: var(--mint);
            background: rgba(41, 222, 161, .12);
            color: var(--mint);
            transform: translateY(-1px);
            box-shadow: 0 4px 14px rgba(41,222,161,.12);
        }
        .copy-btn:active { transform: scale(.97); }
        .copy-btn.copied {
            border-color: var(--mint); color: var(--mint);
            background: rgba(41, 222, 161, .18);
        }

        /* ── SELECTS ── */
        .select-filter {
            width: 100%; max-width: 280px;
            padding: 11px 16px;
            background: rgba(7, 20, 35, 0.85);
            border: 1px solid var(--border-md);
            color: var(--text);
            border-radius: 9px;
            font-size: 13px; font-family: inherit;
            outline: none; margin-bottom: 20px;
            cursor: pointer;
            transition: border-color var(--dur-fast), box-shadow var(--dur-fast);
            appearance: none;
            background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='12' viewBox='0 0 12 12'%3E%3Cpath fill='%2329DEA1' d='M6 8L1 3h10z'/%3E%3C/svg%3E");
            background-repeat: no-repeat;
            background-position: right 12px center;
            padding-right: 36px;
        }
        .select-filter:focus { border-color: var(--mint); box-shadow: 0 0 0 3px rgba(41,222,161,.12); }
        .select-filter option { background: #0d1f35; }

        .filter-group { display: flex; gap: 14px; margin-bottom: 28px; flex-wrap: wrap; }

        /* ── BADGES ── */
        .badge-sm {
            display: inline-flex; align-items: center;
            font-size: 10px; font-weight: 700; letter-spacing: .8px;
            text-transform: uppercase;
            background: rgba(41, 222, 161, 0.10);
            color: var(--mint);
            padding: 4px 11px; border-radius: 20px;
            margin-bottom: 14px;
        }
        .badge-teal {
            background: rgba(39, 160, 137, 0.12);
            color: var(--teal);
        }

        /* ── TEXT AREAS (copy content) ── */
        .copy-text-area {
            font-size: 14px; line-height: 1.65;
            color: #c0d5e6;
            white-space: pre-line;
        }

        /* ═══════════════════════
           MODULE 1 — REELS
        ═══════════════════════ */
        .tabs {
            display: flex; gap: 8px;
            overflow-x: auto; padding-bottom: 4px; margin-bottom: 32px;
            scrollbar-width: none;
        }
        .tabs::-webkit-scrollbar { display: none; }

        .tab-btn {
            flex-shrink: 0;
            background: var(--surface);
            border: 1px solid var(--border);
            color: var(--muted);
            padding: 10px 20px;
            border-radius: 10px;
            font-size: 13px; font-weight: 600;
            cursor: pointer;
            transition: all var(--dur-base) var(--ease);
            white-space: nowrap;
            font-family: inherit;
            backdrop-filter: blur(8px);
        }
        .tab-btn:hover { border-color: var(--border-md); color: var(--text); }
        .tab-btn:active { transform: scale(.97); }
        .tab-btn.active {
            background: var(--grad-mint);
            border-color: var(--mint);
            color: #fff;
            box-shadow: var(--shadow-glow);
        }
        .tab-num {
            display: inline-flex; align-items: center; justify-content: center;
            width: 18px; height: 18px;
            background: rgba(255, 255, 255, .15);
            border-radius: 5px;
            font-size: 10px; font-weight: 700;
            margin-right: 6px;
        }

        .reel-panel { display: none; }
        .reel-panel.active { display: block; animation: moduleIn var(--dur-slow) var(--ease-out) both; }

        .reel-layout {
            display: grid;
            grid-template-columns: 280px 1fr;
            gap: 40px;
            align-items: start;
        }

        /* ── PHONE MOCKUP ── */
        .phone-wrap { position: sticky; top: 134px; }
        .phone {
            width: 240px; height: 430px;
            background: var(--navy-dk);
            border-radius: 38px;
            border: 2px solid rgba(41, 222, 161, .20);
            overflow: hidden; position: relative;
            box-shadow: 0 0 60px rgba(41,222,161,.07),
                        0 40px 80px rgba(0,0,0,.6),
                        inset 0 1px 0 rgba(255,255,255,.05);
            margin: 0 auto;
            transition: box-shadow var(--dur-base);
        }
        .phone:hover { box-shadow: 0 0 80px rgba(41,222,161,.12), 0 40px 80px rgba(0,0,0,.6); }
        .phone-notch {
            position: absolute; top: 0; left: 50%; transform: translateX(-50%);
            width: 76px; height: 22px;
            background: var(--navy-dk);
            border-radius: 0 0 14px 14px;
            z-index: 10;
        }
        .phone-screen {
            width: 100%; height: 100%;
            position: relative; overflow: hidden;
            background: linear-gradient(180deg, #091c30 0%, var(--bg) 100%);
        }
        /* animated scan line */
        .phone-screen::after {
            content: '';
            position: absolute;
            top: -100%; left: 0; right: 0;
            height: 100%; pointer-events: none;
            background: linear-gradient(180deg, transparent 60%, rgba(41,222,161,.03) 100%);
            animation: phoneScan 6s linear infinite;
        }
        @keyframes phoneScan {
            to { top: 100%; }
        }

        .scene-display {
            position: absolute; inset: 0;
            display: flex; flex-direction: column;
            align-items: center; justify-content: center;
            padding: 32px 16px 22px;
            text-align: center;
        }
        .scene-num-badge {
            position: absolute; top: 28px; right: 10px;
            font-size: 9px; font-weight: 700;
            letter-spacing: 1px; color: var(--mint);
            text-transform: uppercase; opacity: .75;
        }
        .scene-icon-big {
            font-size: 44px; margin-bottom: 12px;
            animation: floatIcon 3.5s ease-in-out infinite;
            filter: drop-shadow(0 4px 8px rgba(0,0,0,.4));
        }
        @keyframes floatIcon {
            0%, 100% { transform: translateY(0) scale(1); }
            50%       { transform: translateY(-7px) scale(1.05); }
        }
        .scene-label {
            font-size: 9px; font-weight: 700;
            letter-spacing: 1.2px; text-transform: uppercase;
            color: var(--mint); margin-bottom: 9px; opacity: .8;
        }
        .scene-quote {
            font-size: 11px; line-height: 1.55;
            color: var(--text); font-style: italic;
            padding: 0 6px;
        }
        .scene-overlay {
            position: absolute; bottom: 54px; left: 10px; right: 10px;
            background: rgba(41, 222, 161, .10);
            border: 1px solid rgba(41, 222, 161, .32);
            border-radius: 8px; padding: 6px 10px;
            font-size: 9px; color: var(--mint);
            text-align: center; font-weight: 600;
            letter-spacing: .5px;
            backdrop-filter: blur(4px);
        }
        .phone-progress {
            position: absolute; bottom: 28px; left: 16px; right: 16px;
            height: 3px; background: rgba(255, 255, 255, .08);
            border-radius: 3px; overflow: hidden;
        }
        .phone-progress-bar {
            height: 100%;
            background: var(--grad-glow);
            border-radius: 3px;
            transition: width .3s linear;
        }
        .scene-dots {
            display: flex; gap: 5px; justify-content: center;
            position: absolute; bottom: 12px; left: 0; right: 0;
        }
        .scene-dot {
            width: 5px; height: 5px; border-radius: 50%;
            background: var(--dim);
            transition: background var(--dur-base), transform var(--dur-base);
        }
        .scene-dot.active { background: var(--mint); transform: scale(1.4); }

        .characters-tag {
            margin-top: 14px; text-align: center;
            font-size: 11px; color: var(--muted);
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 9px; padding: 9px 12px;
            width: 240px; margin-inline: auto;
            line-height: 1.45; backdrop-filter: blur(8px);
        }
        .characters-tag strong {
            color: var(--mint); display: block;
            margin-bottom: 3px; font-size: 9px;
            text-transform: uppercase; letter-spacing: .9px;
        }

        /* ── REEL CONTENT ── */
        .reel-header {
            display: flex; align-items: center;
            gap: 12px; margin-bottom: 24px;
        }
        .reel-number {
            width: 44px; height: 44px; flex-shrink: 0;
            background: var(--grad-mint);
            border-radius: var(--radius);
            border: 1px solid rgba(41, 222, 161, .25);
            display: flex; align-items: center; justify-content: center;
            font-size: 17px; font-weight: 700; color: #fff;
            box-shadow: 0 2px 12px rgba(41,222,161,.15);
        }
        .reel-title {
            font-size: 22px; font-weight: 400; margin-bottom: 3px;
            font-family: 'Special Gothic', sans-serif;
        }
        .reel-subtitle { font-size: 12px; color: var(--muted); }

        .scenes-grid { display: flex; flex-direction: column; gap: 10px; margin-bottom: 32px; }
        .scene-card {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: var(--radius);
            padding: 14px 18px;
            display: grid;
            grid-template-columns: 30px 1fr 1fr auto;
            gap: 14px; align-items: start;
            cursor: pointer;
            transition: border-color var(--dur-fast), background var(--dur-fast), transform var(--dur-fast);
            position: relative; overflow: hidden;
        }
        .scene-card::before {
            content: '';
            position: absolute; left: 0; top: 0; bottom: 0; width: 3px;
            border-radius: 3px 0 0 3px;
            background: transparent;
            transition: background var(--dur-fast);
        }
        .scene-card:hover { border-color: var(--border-md); transform: translateX(3px); }
        .scene-card:hover::before { background: rgba(41,222,161,.5); }
        .scene-card.active-scene {
            border-color: rgba(41, 222, 161, .38);
            background: rgba(41, 222, 161, .05);
        }
        .scene-card.active-scene::before { background: var(--mint); }

        .sc-num {
            width: 28px; height: 28px;
            background: var(--card); border: 1px solid var(--border);
            border-radius: 8px;
            font-size: 12px; font-weight: 700; color: var(--muted);
            display: flex; align-items: center; justify-content: center;
            flex-shrink: 0; transition: all var(--dur-fast);
        }
        .scene-card.active-scene .sc-num {
            background: var(--mint); border-color: var(--mint);
            color: var(--navy-dk);
        }
        .sc-name { font-size: 12px; font-weight: 600; color: var(--text); margin-bottom: 4px; }
        .sc-desc { font-size: 11px; color: var(--muted); line-height: 1.5; }
        .sc-dialog { font-size: 12px; color: #92b8d4; font-style: italic; line-height: 1.5; }
        .sc-dialog strong {
            color: var(--mint); font-style: normal;
            font-size: 9px; display: block;
            margin-bottom: 3px; font-weight: 700; letter-spacing: .6px;
        }
        .sc-dur {
            font-size: 11px; font-weight: 600; color: var(--mint);
            background: rgba(41, 222, 161, .09);
            border: 1px solid rgba(41, 222, 161, .22);
            border-radius: 6px; padding: 4px 8px;
            white-space: nowrap; flex-shrink: 0; height: fit-content;
        }

        .copyout-box {
            border-left: 3px solid var(--mint);
            border-radius: 0 var(--radius) var(--radius) 0;
            background: var(--surface);
            border-top: 1px solid var(--border);
            border-right: 1px solid var(--border);
            border-bottom: 1px solid var(--border);
            padding: 20px;
            margin-bottom: 28px;
        }
        .copyout-text { font-size: 14px; line-height: 1.7; color: #b8d0e2; white-space: pre-line; }

        /* ═══════════════════════
           TIMELINE (WhatsApp & Mail)
        ═══════════════════════ */
        .timeline { display: flex; flex-direction: column; gap: 0; }
        .timeline-item {
            display: grid;
            grid-template-columns: 80px 2px 1fr;
            gap: 0 20px;
            padding-bottom: 32px;
        }
        .timeline-item:last-child { padding-bottom: 0; }
        .timeline-time {
            font-size: 11px; font-weight: 700; color: var(--mint);
            text-align: right; padding-top: 6px;
            letter-spacing: .3px; line-height: 1.3;
        }
        .timeline-line {
            display: flex; flex-direction: column; align-items: center;
        }
        .timeline-dot {
            width: 12px; height: 12px; flex-shrink: 0;
            background: var(--mint); border-radius: 50%;
            border: 2px solid var(--bg);
            box-shadow: 0 0 0 3px rgba(41,222,161,.25);
            margin-top: 4px;
        }
        .timeline-track {
            flex: 1; width: 2px;
            background: linear-gradient(180deg, rgba(41,222,161,.4), rgba(41,222,161,.06));
            margin-top: 4px;
        }
        .timeline-item:last-child .timeline-track { display: none; }
        .timeline-card {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: var(--radius);
            padding: 20px 22px;
            transition: border-color var(--dur-base), box-shadow var(--dur-base), transform var(--dur-base);
        }
        .timeline-card:hover {
            border-color: var(--border-md);
            box-shadow: var(--shadow-glow);
            transform: translateX(3px);
        }

        /* ═══════════════════════
           ARTES — Viewer
        ═══════════════════════ */
        .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 28px; }

        .arte-preview-box {
            width: 100%; height: 420px;
            border: 2px dashed var(--border-md);
            border-radius: var(--radius-lg);
            background: rgba(18, 80, 127, 0.08);
            display: flex; flex-direction: column;
            align-items: center; justify-content: center;
            overflow: hidden; position: relative;
            transition: border-color var(--dur-base), background var(--dur-base);
            cursor: pointer;
        }
        .arte-preview-box:hover,
        .arte-preview-box.drag-over {
            border-color: var(--mint);
            background: rgba(41, 222, 161, 0.04);
        }
        .arte-preview-box img {
            width: 100%; height: 100%;
            object-fit: contain; display: none;
        }
        .arte-placeholder { text-align: center; color: var(--muted); user-select: none; }
        .arte-placeholder span { font-size: 36px; display: block; margin-bottom: 12px; opacity: .45; }
        .arte-placeholder p { font-size: 13px; line-height: 1.5; }
        .upload-input {
            position: absolute; inset: 0;
            width: 100%; height: 100%; opacity: 0; cursor: pointer;
        }

        /* ═══════════════════════
           DISEÑOS INDEPENDIENTES
        ═══════════════════════ */
        .grid-3 { display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 24px; }

        .design-card {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: var(--radius-lg);
            overflow: hidden;
            backdrop-filter: blur(10px);
            display: flex; flex-direction: column;
            transition: border-color var(--dur-base), transform var(--dur-base), box-shadow var(--dur-base);
        }
        .design-card:hover {
            border-color: var(--border-md);
            transform: translateY(-3px);
            box-shadow: var(--shadow-glow);
        }
        .design-card-img {
            width: 100%; height: 220px;
            background: linear-gradient(135deg, rgba(18,80,127,.35), rgba(7,20,35,.8));
            display: flex; align-items: center; justify-content: center;
            position: relative; overflow: hidden;
        }
        .design-card-img img { width: 100%; height: 100%; object-fit: cover; }
        .design-card-content { padding: 22px; flex: 1; display: flex; flex-direction: column; }
        .design-card-title {
            font-size: 18px; font-weight: 600; margin-bottom: 8px;
            font-family: 'Special Gothic', sans-serif;
        }
        .design-card-desc { font-size: 13px; color: var(--muted); line-height: 1.55; margin-bottom: 16px; flex: 1; }

        /* ═══════════════════════
           ADMIN TABLES
        ═══════════════════════ */
        .admin-table { width: 100%; border-collapse: collapse; font-size: 13px; }
        .admin-table th {
            text-align: left; padding: 10px 14px;
            font-size: 10px; font-weight: 700; letter-spacing: .8px;
            text-transform: uppercase; color: var(--muted);
            border-bottom: 1px solid var(--border-md);
        }
        .admin-table td {
            padding: 13px 14px;
            border-bottom: 1px solid var(--border);
            vertical-align: middle;
        }
        .admin-table tr:hover td { background: rgba(41, 222, 161, 0.03); }
        .admin-select {
            background: rgba(7, 20, 35, .85);
            border: 1px solid var(--border-md);
            color: var(--text); border-radius: 7px;
            padding: 5px 10px; font-size: 12px;
            font-family: inherit; outline: none;
        }
        .admin-select:focus { border-color: var(--mint); }
        .admin-select option { background: #0a1d30; }
        .user-status-badge {
            font-size: 11px; font-weight: 700;
            padding: 4px 10px; border-radius: 20px;
        }
        .user-status-badge.active { color: var(--green); background: rgba(16,185,129,.1); }
        .user-status-badge.inactive { color: var(--muted); background: rgba(100,116,139,.1); }

        /* ── GOOGLE BTN ── */
        .google-btn {
            display: flex; align-items: center; justify-content: center; gap: 10px;
            width: 100%; padding: 12px;
            background: #fff; border: 1px solid #e2e8f0;
            border-radius: 10px; color: #1e293b;
            font-size: 14px; font-weight: 600; cursor: pointer;
            font-family: inherit; margin-bottom: 20px;
            transition: box-shadow var(--dur-base), transform var(--dur-base);
        }
        .google-btn:hover {
            box-shadow: 0 2px 14px rgba(0,0,0,.15);
            transform: translateY(-1px);
        }

        .auth-divider {
            display: flex; align-items: center; gap: 12px;
            margin-bottom: 20px; color: var(--muted); font-size: 12px;
        }
        .auth-divider::before, .auth-divider::after {
            content: ''; flex: 1; height: 1px;
            background: var(--border-md);
        }

        /* ── EMPTY STATE ── */
        .empty-state {
            text-align: center; padding: 60px 40px;
            color: var(--muted);
        }
        .empty-state span { font-size: 40px; display: block; margin-bottom: 16px; opacity: .4; }
        .empty-state p { font-size: 14px; line-height: 1.6; }

        /* ── FOOTER ── */
        footer {
            border-top: 1px solid var(--border);
            padding: 32px 40px;
            text-align: center; font-size: 11px;
            color: var(--muted); position: relative; z-index: 1;
        }
        .footer-logo {
            height: 26px; width: auto; opacity: .4;
            margin: 0 auto 12px; display: block;
            filter: grayscale(.3);
            transition: opacity var(--dur-base);
        }
        .footer-logo:hover { opacity: .7; }

        /* ── ADMIN NAV ── */
        .admin-nav-btn { display: none; }
        body.is-admin .admin-nav-btn { display: inline-flex !important; }

        /* ═══════════════════════
           RESPONSIVE
        ═══════════════════════ */
        @media (max-width: 860px) {
            header { padding: 10px 20px; }
            .logo-sub { display: none; }
            .main-nav { padding: 10px 16px; justify-content: flex-start; }
            .hero { padding: 36px 20px 20px; }
            .container, .tabs-wrapper { padding: 24px 20px 0; }
            .reel-layout, .grid-2 { grid-template-columns: 1fr; }
            .phone-wrap { position: static; margin-bottom: 24px; }
            .timeline-item { grid-template-columns: 60px 2px 1fr; }
            .scene-card { grid-template-columns: 28px 1fr; }
            .sc-dialog, .sc-dur { display: none; }
        }

        @media (max-width: 480px) {
            .timeline-time { font-size: 9px; }
            .timeline-item { grid-template-columns: 50px 2px 1fr; gap: 0 12px; }
            .badge { display: none; }
        }
"""

# Find and replace the entire <style> block
style_pattern = re.compile(r'(<style>)(.*?)(</style>)', re.DOTALL)
match = style_pattern.search(html)
if match:
    html = style_pattern.sub(r'<style>' + NEW_CSS + r'</style>', html, count=1)
    print("CSS replaced successfully.")
else:
    print("ERROR: <style> block not found")

# ────────────────────────────────────────────────────────────────
# UPGRADE WhatsApp module to use TIMELINE instead of plain cards
# ────────────────────────────────────────────────────────────────
OLD_WA_WRAPPER = '    <div style="display: flex; flex-direction: column; gap: 24px;">'
NEW_WA_WRAPPER = '    <div class="timeline">'
html = html.replace(OLD_WA_WRAPPER, NEW_WA_WRAPPER, 1)

# Convert each wa card-box to timeline-item
# We look for the pattern: <div class="card-box">\n        <div class="badge-sm badge-teal">TOQUE X — ...
import re as _re

def wa_card_to_timeline(m):
    full = m.group(0)
    # extract toque number label
    badge_m = _re.search(r'badge-teal">TOQUE (\d) — (.*?)</div>', full)
    if not badge_m:
        return full
    num, label = badge_m.group(1), badge_m.group(2)
    times = {"1":"Inmediato","2":"+6 hrs","3":"+24 hrs","4":"+48 hrs","5":"+72 hrs"}
    time_label = times.get(num, f"Toque {num}")
    # build timeline version
    copy_id_m = _re.search(r'id="(wa-\d)"', full)
    copy_id = copy_id_m.group(1) if copy_id_m else f"wa-{num}"
    body_m = _re.search(r'<div class="copy-text-area" id="' + copy_id + r'">(.*?)</div>', full, _re.DOTALL)
    body = body_m.group(1).strip() if body_m else ""
    result = f"""        <div class="timeline-item">
          <div class="timeline-time">{time_label}</div>
          <div class="timeline-line">
            <div class="timeline-dot"></div>
            <div class="timeline-track"></div>
          </div>
          <div class="timeline-card">
            <div class="badge-sm badge-teal">TOQUE {num} — {label}</div>
            <div class="copy-text-area" id="{copy_id}">{body}</div>
            <button class="copy-btn" onclick="copyText('{copy_id}', this)"><span>⎘</span> Copiar mensaje</button>
          </div>
        </div>"""
    return result

html = _re.sub(
    r'      <div class="card-box">\s*<div class="badge-sm badge-teal">TOQUE.*?</button>\s*</div>',
    wa_card_to_timeline,
    html,
    flags=_re.DOTALL
)

# ────────────────────────────────────────────────────────────────
# UPGRADE Mailing module to use TIMELINE
# ────────────────────────────────────────────────────────────────
OLD_MAIL_WRAP = '    <div style="display: flex; flex-direction: column; gap: 32px; max-width: 800px; margin: 0 auto;">'
NEW_MAIL_WRAP = '    <div class="timeline" style="max-width: 800px; margin: 0 auto;">'
html = html.replace(OLD_MAIL_WRAP, NEW_MAIL_WRAP, 1)

def mail_card_to_timeline(m):
    full = m.group(0)
    badge_m = _re.search(r'<div class="badge-sm">(.*?)</div>', full)
    if not badge_m:
        return full
    time_raw = badge_m.group(1).strip()
    time_map = {"AL MOMENTO":"Al momento", "6 HORAS DESPUÉS":"+6 hrs", "24 HORAS DESPUÉS":"+24 hrs",
                "48 HORAS DESPUÉS":"+48 hrs", "72 HORAS DESPUÉS (CIERRE)":"72 hrs\n(Cierre)"}
    time_label = time_map.get(time_raw, time_raw)
    
    sub_m = _re.search(r'id="(mail-sub-\d)"[^>]*>(.*?)</div>', full, _re.DOTALL)
    body_id_m = _re.search(r'id="(mail-body-\d)"', full)
    body_m = _re.search(r'<div class="copy-text-area" id="mail-body-\d">(.*?)</div>', full, _re.DOTALL) if body_id_m else None
    
    sub_id = sub_m.group(1) if sub_m else "mail-sub-x"
    sub_text = sub_m.group(2).strip() if sub_m else ""
    body_id = body_id_m.group(1) if body_id_m else "mail-body-x"
    body_text = body_m.group(1).strip() if body_m else ""
    
    result = f"""      <div class="timeline-item">
        <div class="timeline-time">{time_label}</div>
        <div class="timeline-line">
          <div class="timeline-dot"></div>
          <div class="timeline-track"></div>
        </div>
        <div class="timeline-card">
          <div class="badge-sm">{time_raw}</div>
          <div class="section-label" style="margin-top:14px;">Asunto</div>
          <div class="copy-text-area" id="{sub_id}" style="font-weight:600; font-size:17px; color:#fff; margin-bottom:18px;">{sub_text}</div>
          <div class="section-label">Cuerpo del correo</div>
          <div class="copy-text-area" id="{body_id}">{body_text}</div>
          <button class="copy-btn" onclick="copyText('{body_id}', this)"><span>⎘</span> Copiar cuerpo</button>
        </div>
      </div>"""
    return result

html = _re.sub(
    r'      <!-- MAIL \d+ -->\s*<div class="card-box">.*?</button>\s*</div>',
    mail_card_to_timeline,
    html,
    flags=_re.DOTALL
)

# ────────────────────────────────────────────────────────────────
# ADD scroll-activated header class via JS
# ────────────────────────────────────────────────────────────────
SCROLL_JS = """
        // Scroll header effect
        window.addEventListener('scroll', () => {
            document.querySelector('header').classList.toggle('scrolled', window.scrollY > 10);
        }, { passive: true });
"""
html = html.replace(
    "        // Script para manejar navegación",
    SCROLL_JS + "\n        // Script para manejar navegación"
)

with open(V2, 'w', encoding='utf-8') as f:
    f.write(html)
print("Done! Premium frontend upgrade applied.")
