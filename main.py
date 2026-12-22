"""
작전명: 성적표 발송 전 15분 — 고등학생 웹 보안 CTF 시뮬레이터 (Streamlit 배포용)
================================================================================
- 최신 Streamlit(1.56+ / 1.65+)의 `st.iframe` API 및 구버전 `components.html` 자동 호환
- 외부 JS CDN(React, Babel, Tailwind 등) 의존성을 완전히 제거하여
  방화벽/학교 네트워크/CSP 환경에서도 검은 화면 없이 즉시 렌더링되도록 구현
"""

import inspect
import streamlit as st


def configure_page() -> None:
    """Streamlit 페이지 기본 설정 및 여백 제거 CSS 적용 (레이아웃 충돌 방지)"""
    st.set_page_config(
        page_title="작전명: 성적표 발송 전 15분 | Cyber CTF",
        page_icon="🛡️",
        layout="wide",
        initial_sidebar_state="collapsed",
    )

    # 주의: .element-container 나 모든 iframe 에 100vh 를 강제하면
    # 숨겨진 시스템 요소가 화면을 가려 검은 화면이 발생할 수 있으므로
    # 오직 시뮬레이터 전용 iframe 타이틀/속성에만 전체 화면 높이를 부여합니다.
    page_css = """
    <style>
        html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"], .stApp {
            background-color: #05080f !important;
            margin: 0 !important;
            padding: 0 !important;
        }
        header[data-testid="stHeader"],
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        #MainMenu,
        footer {
            display: none !important;
            height: 0 !important;
            min-height: 0 !important;
        }
        .block-container,
        [data-testid="stMainBlockContainer"] {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
            width: 100% !important;
        }
        [data-testid="stVerticalBlock"] {
            gap: 0 !important;
        }
        iframe[title="Cyber CTF Simulator"],
        iframe[title="st.iframe"],
        iframe[title="st.components.v1.html"],
        iframe[data-testid="stIFrame"] {
            width: 100% !important;
            height: 100vh !important;
            height: 100dvh !important;
            min-height: 760px !important;
            border: none !important;
            display: block !important;
            background-color: #05080f !important;
        }
    </style>
    """

    # st.html 은 <style> 전용 콘텐츠를 이벤트 컨테이너로 보내 본문 공간을 차지하지 않습니다.
    if hasattr(st, "html"):
        st.html(page_css)
    else:
        st.markdown(page_css, unsafe_allow_html=True)


# 외부 JS 라이브러리를 일절 불러오지 않는 독립 실행형 HTML/CSS/Vanilla JS 시뮬레이터
SIMULATOR_HTML = r"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>작전명: 성적표 발송 전 15분 — Cyber CTF Simulator</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link
    href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700;800&family=Noto+Sans+KR:wght@400;500;700;900&display=swap"
    rel="stylesheet"
  />
  <style>
    :root {
      --bg-deep: #05080f;
      --bg-main: #060911;
      --slate-950: #020617;
      --slate-900: #0f172a;
      --slate-800: #1e293b;
      --slate-700: #334155;
      --slate-500: #64748b;
      --slate-400: #94a3b8;
      --slate-300: #cbd5e1;
      --slate-200: #e2e8f0;
      --slate-100: #f1f5f9;
      --emerald-500: #10b981;
      --emerald-400: #34d399;
      --emerald-300: #6ee7b7;
      --emerald-200: #a7f3d0;
      --cyan-500: #06b6d4;
      --cyan-400: #22d3ee;
      --cyan-300: #67e8f9;
      --cyan-200: #a5f3fc;
      --amber-400: #fbbf24;
      --amber-300: #fcd34d;
      --red-500: #ef4444;
      --red-400: #f87171;
      --red-300: #fca5a5;
      --red-200: #fecaca;
      --font-sans: 'Noto Sans KR', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif;
      --font-mono: 'JetBrains Mono', 'Consolas', 'Courier New', monospace;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    html, body {
      width: 100%;
      min-height: 100vh;
      background-color: var(--bg-deep);
      color: var(--slate-100);
      font-family: var(--font-sans);
      overflow-x: hidden;
      overflow-y: auto;
      line-height: 1.5;
    }

    ::-webkit-scrollbar { width: 8px; height: 8px; }
    ::-webkit-scrollbar-track { background: #090d16; }
    ::-webkit-scrollbar-thumb { background: #1e293b; border-radius: 4px; }
    ::-webkit-scrollbar-thumb:hover { background: var(--emerald-500); }

    button {
      font-family: inherit;
      cursor: pointer;
      border: none;
      outline: none;
      background: none;
    }
    button:disabled {
      opacity: 0.55;
      cursor: not-allowed;
    }
    input, textarea {
      font-family: inherit;
      outline: none;
    }
    .mono { font-family: var(--font-mono); }
    .sans { font-family: var(--font-sans); }

    .icon {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      vertical-align: middle;
      flex-shrink: 0;
    }

    /* ======================== 1. INTRO SCREEN ======================== */
    .intro-screen {
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 20px;
      position: relative;
      background: radial-gradient(circle at top, rgba(16, 185, 129, 0.15), transparent 60%), var(--bg-deep);
    }

    .intro-card {
      max-width: 820px;
      width: 100%;
      background: rgba(15, 23, 42, 0.92);
      border: 1px solid rgba(16, 185, 129, 0.42);
      border-radius: 18px;
      padding: 30px;
      box-shadow: 0 0 50px rgba(16, 185, 129, 0.16);
    }

    .intro-badge-row {
      display: flex;
      align-items: center;
      gap: 10px;
      color: var(--emerald-400);
      margin-bottom: 12px;
    }

    .intro-pill {
      font-family: var(--font-mono);
      font-size: 12px;
      font-weight: 700;
      letter-spacing: 0.06em;
      padding: 4px 11px;
      border-radius: 999px;
      background: rgba(16, 185, 129, 0.14);
      border: 1px solid rgba(16, 185, 129, 0.35);
    }

    .intro-title {
      font-size: clamp(24px, 3.6vw, 36px);
      font-weight: 900;
      color: #ffffff;
      margin-bottom: 12px;
      letter-spacing: -0.02em;
    }
    .intro-title span { color: var(--emerald-400); }

    .intro-desc {
      color: var(--slate-300);
      font-size: 15px;
      line-height: 1.68;
      margin-bottom: 22px;
    }

    .stage-preview-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 12px;
      margin-bottom: 22px;
    }
    @media (max-width: 760px) {
      .stage-preview-grid { grid-template-columns: 1fr; }
    }

    .stage-preview-box {
      background: rgba(2, 6, 23, 0.82);
      border: 1px solid var(--slate-800);
      border-radius: 12px;
      padding: 15px;
    }
    .stage-preview-kicker {
      font-size: 12px;
      font-weight: 800;
      margin-bottom: 4px;
    }
    .stage-preview-name {
      font-size: 14px;
      font-weight: 700;
      color: #ffffff;
      margin-bottom: 6px;
    }
    .stage-preview-text {
      font-size: 12px;
      color: var(--slate-400);
      line-height: 1.55;
    }

    .intro-form-panel {
      background: var(--slate-950);
      border: 1px solid rgba(16, 185, 129, 0.32);
      border-radius: 14px;
      padding: 18px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    .intro-inputs-row {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 14px;
    }
    @media (max-width: 640px) {
      .intro-inputs-row { grid-template-columns: 1fr; }
    }

    .field-label {
      display: flex;
      align-items: center;
      gap: 6px;
      font-size: 12px;
      font-weight: 700;
      color: var(--emerald-400);
      margin-bottom: 6px;
    }

    .input-wrap {
      display: flex;
      align-items: center;
      background: var(--slate-900);
      border: 1px solid var(--slate-700);
      border-radius: 9px;
      padding: 10px 12px;
      gap: 8px;
      transition: border-color 0.2s;
    }
    .input-wrap:focus-within {
      border-color: var(--emerald-400);
    }
    .input-wrap input {
      background: transparent;
      border: none;
      color: #ffffff;
      font-size: 14px;
      width: 100%;
    }
    .input-wrap input::placeholder { color: var(--slate-500); }

    .subject-start-row {
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
    }

    .subject-btn-group {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }

    .subj-btn {
      padding: 8px 14px;
      border-radius: 9px;
      font-size: 13px;
      font-weight: 700;
      border: 1px solid var(--slate-700);
      background: var(--slate-900);
      color: var(--slate-400);
      transition: all 0.18s;
    }
    .subj-btn:hover {
      border-color: var(--slate-500);
      color: var(--slate-200);
    }
    .subj-btn.active {
      background: rgba(16, 185, 129, 0.2);
      border-color: var(--emerald-400);
      color: var(--emerald-300);
      box-shadow: 0 0 12px rgba(16, 185, 129, 0.32);
    }

    .btn-primary-emerald {
      background: var(--emerald-500);
      color: var(--slate-950);
      font-weight: 900;
      font-size: 15px;
      padding: 12px 24px;
      border-radius: 10px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      box-shadow: 0 0 20px rgba(16, 185, 129, 0.42);
      transition: background 0.18s, transform 0.12s;
      white-space: nowrap;
    }
    .btn-primary-emerald:hover { background: var(--emerald-400); }

    .intro-footnote {
      margin-top: 14px;
      font-size: 12px;
      color: var(--slate-500);
      text-align: center;
    }

    /* ======================== 2. PLAYING SCREEN ======================== */
    .play-screen {
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      background: var(--bg-main);
    }

    .top-header {
      background: var(--slate-950);
      border-bottom: 1px solid rgba(16, 185, 129, 0.38);
      padding: 11px 16px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }

    .brand-left {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .brand-icon-box {
      width: 36px;
      height: 36px;
      border-radius: 9px;
      background: rgba(16, 185, 129, 0.15);
      border: 1px solid rgba(16, 185, 129, 0.4);
      display: flex;
      align-items: center;
      justify-content: center;
      color: var(--emerald-400);
    }

    .brand-title-row {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
    }
    .brand-title {
      font-family: var(--font-mono);
      font-weight: 800;
      font-size: 16px;
      color: #ffffff;
      letter-spacing: 0.04em;
    }
    .brand-title span { color: var(--emerald-400); }

    .user-chip {
      font-size: 11px;
      padding: 2px 8px;
      border-radius: 5px;
      background: var(--slate-800);
      color: var(--slate-300);
    }

    .chain-steps {
      display: flex;
      align-items: center;
      gap: 6px;
      font-size: 11px;
      margin-top: 2px;
      color: var(--slate-500);
    }

    .stats-right {
      display: flex;
      align-items: center;
      gap: 20px;
      margin-left: auto;
    }

    .stat-box {
      display: flex;
      flex-direction: column;
      align-items: center;
    }
    .stat-label {
      font-family: var(--font-mono);
      font-size: 10px;
      color: var(--slate-400);
    }
    .stat-val {
      font-family: var(--font-mono);
      font-size: 15px;
      font-weight: 800;
      color: #ffffff;
      display: flex;
      align-items: center;
      gap: 4px;
    }
    .stat-score { color: var(--amber-400); }
    .stat-time { color: var(--emerald-300); }
    .stat-time.danger {
      color: var(--red-400);
      animation: pulseAnim 1s infinite;
    }

    @keyframes pulseAnim {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.45; }
    }

    .btn-autocomplete {
      background: var(--cyan-500);
      color: var(--slate-950);
      padding: 8px 14px;
      border-radius: 9px;
      font-size: 13px;
      font-weight: 900;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      box-shadow: 0 0 15px rgba(6, 182, 212, 0.45);
      transition: background 0.18s;
    }
    .btn-autocomplete:hover { background: var(--cyan-400); }

    .mission-bar {
      background: rgba(6, 78, 59, 0.25);
      border-bottom: 1px solid rgba(16, 185, 129, 0.3);
      padding: 9px 16px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      font-size: 13px;
    }

    .mission-left {
      display: flex;
      align-items: center;
      gap: 10px;
      flex: 1;
      min-width: 260px;
    }

    .mission-tag {
      background: var(--emerald-500);
      color: var(--slate-950);
      font-weight: 900;
      font-size: 11px;
      padding: 3px 9px;
      border-radius: 5px;
      white-space: nowrap;
    }

    .token-inventory {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: rgba(15, 23, 42, 0.92);
      border: 1px solid rgba(6, 182, 212, 0.42);
      padding: 4px 11px;
      border-radius: 8px;
      font-size: 12px;
    }

    .btn-copy-mini {
      background: var(--slate-800);
      color: var(--cyan-300);
      font-size: 11px;
      font-weight: 700;
      padding: 2px 8px;
      border-radius: 5px;
      display: inline-flex;
      align-items: center;
      gap: 4px;
    }
    .btn-copy-mini:hover { background: var(--slate-700); }

    .toast-bar {
      background: rgba(8, 51, 68, 0.92);
      border-bottom: 1px solid rgba(34, 211, 238, 0.5);
      padding: 8px 16px;
      text-align: center;
      font-size: 13px;
      color: var(--cyan-200);
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
    }

    .workspace-grid {
      flex: 1;
      display: grid;
      grid-template-columns: 5fr 7fr;
      gap: 16px;
      padding: 16px;
    }
    @media (max-width: 1024px) {
      .workspace-grid { grid-template-columns: 1fr; }
    }

    /* Left Browser Panel */
    .browser-panel {
      display: flex;
      flex-direction: column;
      background: var(--slate-900);
      border: 1px solid rgba(51, 65, 85, 0.85);
      border-radius: 13px;
      overflow: hidden;
      box-shadow: 0 10px 25px rgba(0, 0, 0, 0.35);
    }

    .browser-chrome {
      background: var(--slate-950);
      padding: 10px 12px;
      border-bottom: 1px solid var(--slate-800);
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .traffic-dots {
      display: flex;
      gap: 6px;
    }
    .dot { width: 11px; height: 11px; border-radius: 50%; }
    .dot-r { background: rgba(239, 68, 68, 0.85); }
    .dot-y { background: rgba(245, 158, 11, 0.85); }
    .dot-g { background: rgba(16, 185, 129, 0.85); }

    .url-bar {
      margin-left: 6px;
      flex: 1;
      background: var(--slate-900);
      border: 1px solid var(--slate-800);
      color: var(--slate-300);
      font-family: var(--font-mono);
      font-size: 12px;
      padding: 6px 11px;
      border-radius: 6px;
      display: flex;
      align-items: center;
      gap: 7px;
      overflow: hidden;
      white-space: nowrap;
      text-overflow: ellipsis;
    }

    .proxy-status-pill {
      font-size: 10px;
      padding: 3px 8px;
      border-radius: 5px;
      background: rgba(16, 185, 129, 0.15);
      color: var(--emerald-400);
      border: 1px solid rgba(16, 185, 129, 0.32);
      white-space: nowrap;
      transition: all 0.2s;
    }
    .proxy-status-pill.flash {
      background: var(--cyan-400);
      color: var(--slate-950);
      border-color: var(--cyan-300);
      font-weight: 900;
    }

    .browser-body {
      flex: 1;
      padding: 20px;
      display: flex;
      flex-direction: column;
      justify-content: center;
      background: linear-gradient(180deg, var(--slate-900), var(--slate-950));
    }

    .browser-card {
      max-width: 410px;
      width: 100%;
      margin: 0 auto;
      background: rgba(2, 6, 23, 0.92);
      border: 1px solid var(--slate-800);
      border-radius: 13px;
      padding: 22px;
    }

    .pin-input {
      width: 100%;
      background: var(--slate-900);
      border: 1px solid var(--slate-700);
      border-radius: 9px;
      padding: 10px 14px;
      text-align: center;
      font-family: var(--font-mono);
      font-size: 16px;
      letter-spacing: 0.3em;
      color: #ffffff;
      margin-bottom: 10px;
    }
    .pin-input:focus { border-color: var(--emerald-400); }

    .btn-slate-block {
      width: 100%;
      background: var(--slate-800);
      border: 1px solid var(--slate-700);
      color: var(--slate-200);
      font-size: 12px;
      font-weight: 700;
      padding: 10px 12px;
      border-radius: 9px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      transition: background 0.18s;
    }
    .btn-slate-block:hover { background: var(--slate-700); }

    /* Right Proxy Suite Panel */
    .proxy-panel {
      display: flex;
      flex-direction: column;
      background: var(--slate-950);
      border: 1px solid rgba(16, 185, 129, 0.42);
      border-radius: 13px;
      overflow: hidden;
      box-shadow: 0 0 25px rgba(16, 185, 129, 0.08);
      transition: border-color 0.25s, box-shadow 0.25s;
    }
    .proxy-panel.flash {
      border-color: var(--cyan-400);
      box-shadow: 0 0 30px rgba(34, 211, 238, 0.3);
    }

    .proxy-toolbar {
      background: rgba(6, 78, 59, 0.28);
      padding: 10px 16px;
      border-bottom: 1px solid rgba(16, 185, 129, 0.3);
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }

    .proxy-title {
      display: flex;
      align-items: center;
      gap: 8px;
      color: var(--emerald-400);
      font-family: var(--font-mono);
      font-size: 13px;
      font-weight: 700;
    }

    .proxy-actions {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .btn-send {
      background: var(--emerald-500);
      color: var(--slate-950);
      padding: 7px 15px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 900;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      box-shadow: 0 0 15px rgba(16, 185, 129, 0.38);
    }
    .btn-send:hover { background: var(--emerald-400); }

    .btn-restore {
      background: var(--slate-800);
      border: 1px solid var(--slate-700);
      color: var(--slate-300);
      padding: 7px 11px;
      border-radius: 8px;
      font-size: 12px;
      font-weight: 600;
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }
    .btn-restore:hover { background: var(--slate-700); }

    /* Stage 1 Intruder Table */
    .intruder-section {
      border-bottom: 1px solid rgba(16, 185, 129, 0.3);
      background: rgba(15, 23, 42, 0.6);
    }
    .scan-progress-track {
      height: 4px;
      width: 100%;
      background: var(--slate-950);
      overflow: hidden;
    }
    .scan-progress-bar {
      height: 100%;
      background: var(--emerald-400);
      transition: width 0.12s linear;
    }
    .intruder-subbar {
      padding: 7px 12px;
      border-bottom: 1px solid var(--slate-800);
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      font-size: 12px;
    }
    .btn-sort {
      padding: 3px 10px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 700;
      background: var(--slate-800);
      border: 1px solid var(--slate-700);
      color: var(--slate-300);
    }
    .btn-sort.active {
      background: rgba(16, 185, 129, 0.2);
      border-color: var(--emerald-400);
      color: var(--emerald-300);
    }
    .intruder-table-wrap {
      height: 176px;
      overflow-y: auto;
      padding: 4px 12px;
    }
    table.intruder-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }
    table.intruder-table thead th {
      color: var(--emerald-400);
      border-bottom: 1px solid var(--slate-800);
      padding: 6px 8px;
      position: sticky;
      top: 0;
      background: var(--slate-900);
      font-family: var(--font-mono);
    }
    table.intruder-table tbody tr {
      border-bottom: 1px solid rgba(30, 41, 59, 0.6);
      color: var(--slate-300);
      cursor: pointer;
    }
    table.intruder-table tbody tr:hover {
      background: rgba(30, 41, 59, 0.8);
    }
    table.intruder-table tbody tr.selected {
      background: rgba(16, 185, 129, 0.26);
      color: #ffffff;
      font-weight: 700;
    }
    table.intruder-table td {
      padding: 6px 8px;
      font-family: var(--font-mono);
    }

    /* Stage 3 Checklist Bar */
    .checklist-bar {
      background: rgba(15, 23, 42, 0.92);
      border-bottom: 1px solid var(--slate-800);
      padding: 8px 16px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
      font-size: 12px;
    }
    .chk-badge {
      padding: 2px 9px;
      border-radius: 5px;
      border: 1px solid var(--slate-700);
      background: var(--slate-950);
      color: var(--slate-400);
      font-family: var(--font-mono);
      font-weight: 700;
      display: inline-flex;
      align-items: center;
      gap: 4px;
    }
    .chk-badge.ok {
      background: rgba(16, 185, 129, 0.2);
      border-color: var(--emerald-400);
      color: var(--emerald-300);
    }

    /* Packet Editors */
    .editors-grid {
      flex: 1;
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
      padding: 12px;
      min-height: 300px;
    }
    @media (max-width: 760px) {
      .editors-grid { grid-template-columns: 1fr; }
    }

    .editor-col {
      display: flex;
      flex-direction: column;
    }
    .editor-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 12px;
      font-weight: 700;
      margin-bottom: 6px;
      padding: 0 4px;
    }
    .packet-textarea {
      flex: 1;
      min-height: 205px;
      width: 100%;
      padding: 12px;
      border-radius: 9px;
      font-family: var(--font-mono);
      font-size: 13px;
      line-height: 1.6;
      resize: none;
      background: #000000;
      color: var(--emerald-300);
      border: 1px solid rgba(6, 78, 59, 0.85);
      transition: all 0.25s;
    }
    .packet-textarea:focus {
      border-color: var(--emerald-400);
    }
    .packet-textarea.highlight {
      background: rgba(8, 51, 68, 0.65);
      color: var(--cyan-200);
      border: 2px solid var(--cyan-400);
      box-shadow: 0 0 25px rgba(34, 211, 238, 0.5);
    }
    .packet-textarea.resp-default {
      color: var(--slate-400);
      border-color: var(--slate-800);
    }
    .packet-textarea.resp-ok {
      background: rgba(6, 78, 59, 0.22);
      color: var(--emerald-200);
      border-color: rgba(16, 185, 129, 0.72);
    }
    .packet-textarea.resp-err {
      background: rgba(69, 10, 10, 0.22);
      color: var(--red-300);
      border-color: rgba(127, 29, 29, 0.75);
    }

    /* ======================== 3. ENDING TRANSCRIPT ======================== */
    .ending-screen {
      min-height: 100vh;
      padding: 32px 16px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      background: radial-gradient(ellipse at top, rgba(16, 185, 129, 0.18), transparent 65%), #04070d;
    }
    .ending-wrap {
      max-width: 900px;
      width: 100%;
      display: flex;
      flex-direction: column;
      gap: 22px;
    }
    .ending-banner {
      background: rgba(15, 23, 42, 0.95);
      border: 1px solid rgba(16, 185, 129, 0.6);
      border-radius: 18px;
      padding: 24px;
      text-align: center;
      box-shadow: 0 0 35px rgba(16, 185, 129, 0.2);
    }
    .ending-gradient-title {
      font-size: clamp(26px, 3.8vw, 38px);
      font-weight: 900;
      background: linear-gradient(90deg, #6ee7b7, #4ade80, #67e8f9);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      margin-bottom: 8px;
    }
    .terminal-log-box {
      background: rgba(0, 0, 0, 0.9);
      border: 1px solid rgba(6, 78, 59, 0.85);
      border-radius: 12px;
      padding: 14px;
      text-align: left;
      font-family: var(--font-mono);
      font-size: 12px;
      max-width: 680px;
      margin: 14px auto 0 auto;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .transcript-card {
      background: var(--slate-900);
      border: 2px solid rgba(16, 185, 129, 0.72);
      border-radius: 18px;
      padding: 28px;
      box-shadow: 0 0 45px rgba(16, 185, 129, 0.22);
      position: relative;
      overflow: hidden;
    }
    .watermark {
      position: absolute;
      inset: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      pointer-events: none;
      user-select: none;
      opacity: 0.06;
      font-size: clamp(64px, 10vw, 120px);
      font-weight: 900;
      color: var(--emerald-400);
      transform: rotate(-12deg);
      letter-spacing: 0.1em;
    }
    .student-meta-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 12px;
      background: rgba(2, 6, 23, 0.82);
      border: 1px solid var(--slate-800);
      border-radius: 12px;
      padding: 15px;
      margin-bottom: 22px;
    }
    @media (max-width: 680px) {
      .student-meta-grid { grid-template-columns: repeat(2, 1fr); }
    }

    table.transcript-table {
      width: 100%;
      border-collapse: collapse;
      margin-bottom: 22px;
    }
    table.transcript-table th {
      border-bottom: 1px solid var(--slate-700);
      font-size: 12px;
      color: var(--slate-400);
      text-align: left;
      padding: 11px 12px;
    }
    table.transcript-table td {
      padding: 15px 12px;
      border-bottom: 1px solid var(--slate-800);
      font-size: 15px;
    }
    .strike-red {
      color: rgba(248, 113, 113, 0.82);
      text-decoration: line-through;
      text-decoration-color: var(--red-500);
      text-decoration-thickness: 2px;
    }
    .patch-grid {
      margin-top: 14px;
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 12px;
      font-size: 12px;
    }
    @media (max-width: 760px) {
      .patch-grid { grid-template-columns: 1fr; }
    }

    /* ======================== MODALS ======================== */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(0, 0, 0, 0.82);
      backdrop-filter: blur(4px);
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 16px;
      z-index: 100;
    }
    .modal-box {
      background: var(--slate-900);
      border-radius: 18px;
      max-width: 450px;
      width: 100%;
      padding: 24px;
    }
  </style>
</head>
<body>
  <div id="app"></div>

  <script>
    // -----------------------------------------------------------------------
    // HTML 이스케이프 및 인라인 SVG 아이콘 헬퍼
    // -----------------------------------------------------------------------
    function escapeHtml(str) {
      return String(str == null ? '' : str)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#39;');
    }

    function iconSvg(name, size) {
      var s = size || 16;
      var paths = {
        terminal: '<polyline points="4 17 10 11 4 5"/><line x1="12" x2="20" y1="19" y2="19"/>',
        shieldCheck: '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
        checkCircle: '<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/>',
        xCircle: '<circle cx="12" cy="12" r="10"/><path d="m15 9-6 6"/><path d="m9 9 6 6"/>',
        server: '<rect width="20" height="8" x="2" y="2" rx="2" ry="2"/><rect width="20" height="8" x="2" y="14" rx="2" ry="2"/><line x1="6" x2="6.01" y1="6" y2="6"/><line x1="6" x2="6.01" y1="18" y2="18"/>',
        key: '<path d="M2 18v3c0 .6.4 1 1 1h4v-3h3v-3h2l1.4-1.4a6.5 6.5 0 1 0-4-4Z"/><circle cx="16.5" cy="7.5" r=".5" fill="currentColor"/>',
        activity: '<polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/>',
        alert: '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/><line x1="12" x2="12" y1="9" y2="13"/><line x1="12" x2="12.01" y1="17" y2="17"/>',
        file: '<path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"/><polyline points="14 2 14 8 20 8"/><line x1="16" x2="8" y1="13" y2="13"/><line x1="16" x2="8" y1="17" y2="17"/><line x1="10" x2="8" y1="9" y2="9"/>',
        zap: '<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2" fill="currentColor"/>',
        send: '<line x1="22" x2="11" y1="2" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/>',
        play: '<polygon points="5 3 19 12 5 21 5 3" fill="currentColor"/>',
        rotate: '<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/>',
        refresh: '<path d="M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16"/><path d="M8 16H3v5"/>',
        search: '<circle cx="11" cy="11" r="8"/><line x1="21" x2="16.65" y1="21" y2="16.65"/>',
        code: '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>',
        lock: '<rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
        unlock: '<rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 9.9-1"/>',
        award: '<circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/>',
        clock: '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
        target: '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
        copy: '<rect width="14" height="14" x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>',
        check: '<polyline points="20 6 9 17 4 12"/>',
        arrowRight: '<line x1="5" x2="19" y1="12" y2="12"/><polyline points="12 5 19 12 12 19"/>',
        user: '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
        globe: '<circle cx="12" cy="12" r="10"/><line x1="2" x2="22" y1="12" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
        building: '<path d="M6 22V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v18Z"/><path d="M6 12H4a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h2"/><path d="M18 9h2a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-2"/><path d="M10 6h4"/><path d="M10 10h4"/><path d="M10 14h4"/><path d="M10 18h4"/>',
        book: '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>'
      };
      return (
        '<span class="icon"><svg width="' + s + '" height="' + s +
        '" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' +
        (paths[name] || '') +
        '</svg></span>'
      );
    }

    // -----------------------------------------------------------------------
    // 시뮬레이터 상수 및 상태 관리
    // -----------------------------------------------------------------------
    var HACKING_TIME_LIMIT = 15 * 60;
    var SUBJECT_OPTIONS = ['수학', '국어', '영어', '정보', '과학', '사회', '한국사'];

    var INTRUDER_PINS = Array.from({ length: 30 }, function (_, idx) {
      var pin = String(7701 + idx);
      var isCorrect = pin === '7714';
      return {
        pin: pin,
        status: isCorrect ? 200 : 401,
        length: isCorrect ? 384 : 54,
        timeMs: isCorrect ? 29 : 11 + ((idx * 7) % 9),
        isCorrect: isCorrect
      };
    });

    var SECURITY_PATCH_NOTES = [
      {
        stage: 'STAGE 1 · 무차별 대입(Brute-Force)',
        vuln: '4자리 짧은 PIN에 시도 횟수 제한이 없고, 성공/실패 응답 패킷 크기 차이가 노출됨',
        patch: '5회 이상 인증 실패 시 10분간 IP/계정 잠금(Account Lockout) 및 Rate Limiting 적용'
      },
      {
        stage: 'STAGE 2 · 세션 하이재킹 & 쿠키 변조',
        vuln: 'TEACHER_7714 처럼 추측 가능한 세션 문자열을 사용하고 IP/권한 교차 검증이 부재함',
        patch: '256-bit 난수 세션 토큰 발급 + HttpOnly/Secure 플래그 설정 및 서버 측 RBAC 권한 검증'
      },
      {
        stage: 'STAGE 3 · 파라미터 변조(Parameter Tampering)',
        vuln: '웹 브라우저 화면(UI)에서만 점수 상향을 막아두고 백엔드 API는 요청 값을 그대로 신뢰함',
        patch: '클라이언트 검증에 의존하지 않고 백엔드 서버에서 마감 기한·수정 권한·데이터 범위를 재검증'
      }
    ];

    var state = {
      gamePhase: 'intro', // 'intro' | 'playing' | 'ending'
      schoolName: '',
      studentName: '김해커',
      selectedSubject: '수학',
      stage: 1,
      score: 1000,
      timeLeft: HACKING_TIME_LIMIT,
      gameOver: false,
      totalAttempts: 0,
      failedAttempts: 0,
      autoCompleteUsed: { 1: false, 2: false, 3: false },
      isHighlighting: false,
      interceptFlash: false,
      toastMsg: null,
      errorModal: null,
      stageClearModal: null,
      copiedToken: false,
      manualPinInput: '',
      manualLoginError: '',
      intruderRunning: false,
      scannedResults: [],
      sortByLengthDesc: false,
      selectedPin: null,
      proxyRequestText: '',
      proxyResponseText: '',
      stage2Unlocked: false,
      stage3Updated: false,
      browserClientAlert: '',
      endingLogStep: 0,
      showPatchNotes: false
    };

    var intruderTimers = [];
    var endingTimers = [];
    var toastTimer = null;

    function getDisplaySchool() {
      return state.schoolName.trim() || '한빛고등학교';
    }

    function getDisplayStudent() {
      return state.studentName.trim() || '김해커';
    }

    function formatTime(seconds) {
      var m = String(Math.floor(seconds / 60)).padStart(2, '0');
      var s = String(seconds % 60).padStart(2, '0');
      return m + ':' + s;
    }

    function parseHttpPacket(rawText) {
      var normalized = (rawText || '').replace(/\r\n/g, '\n').trim();
      var lines = normalized.split('\n');
      var requestLine = (lines[0] || '').trim();
      var emptyLineIdx = -1;
      for (var i = 1; i < lines.length; i++) {
        if (lines[i].trim() === '') {
          emptyLineIdx = i;
          break;
        }
      }

      var headerLines = emptyLineIdx !== -1 ? lines.slice(1, emptyLineIdx) : lines.slice(1);
      var bodyLines = emptyLineIdx !== -1 ? lines.slice(emptyLineIdx + 1) : [];
      var bodyText = bodyLines
        .map(function (l) { return l.trim(); })
        .filter(Boolean)
        .join('&');

      var accidentalInlineBody = '';
      if (emptyLineIdx === -1) {
        for (var j = 1; j < lines.length; j++) {
          if (lines[j].indexOf('student_id=') !== -1 || lines[j].indexOf('score=') !== -1) {
            accidentalInlineBody = lines[j];
            break;
          }
        }
      }

      return {
        requestLine: requestLine,
        headerLines: headerLines,
        bodyText: bodyText,
        missingBlankLine: emptyLineIdx === -1 && Boolean(accidentalInlineBody),
        effectiveBody: bodyText || accidentalInlineBody.trim()
      };
    }

    function getDefaultStage2Packet() {
      return [
        'GET /admin/grade HTTP/1.1',
        'Host: school.local',
        'User-Agent: Mozilla/5.0 (EduSec Browser)',
        'Cookie: session_id=student_042',
        'Accept: text/html'
      ].join('\n');
    }

    function getDefaultStage3Packet() {
      return [
        'POST /api/admin/update_grade HTTP/1.1',
        'Host: school.local',
        'Content-Type: application/x-www-form-urlencoded',
        'Cookie: session_id=TEACHER_7714',
        '',
        'student_id=' + getDisplayStudent() + '&subject=' + state.selectedSubject + '&score=35&grade=F&attendance=68'
      ].join('\n');
    }

    function initStagePackets(stageNum) {
      state.browserClientAlert = '';
      if (stageNum === 1) {
        state.proxyRequestText = [
          'POST /api/teacher/verify HTTP/1.1',
          'Host: school.local',
          'Content-Type: application/json',
          '',
          '{"pin": "§7701~7730§"}'
        ].join('\n');
        state.proxyResponseText = '우측 상단 [Intruder 공격 시작] 버튼을 눌러 4자리 PIN 무차별 대입을 실행하세요.';
      } else if (stageNum === 2) {
        state.stage2Unlocked = false;
        state.proxyRequestText = getDefaultStage2Packet();
        state.proxyResponseText = [
          'HTTP/1.1 403 Forbidden',
          'Server: School-Guard/2.4',
          'Content-Type: text/html; charset=UTF-8',
          '',
          '[접근 거부] 현재 쿠키(student_042)는 일반 학생 권한입니다.',
          '교직원 관리자 세션 토큰이 필요합니다.'
        ].join('\n');
      } else if (stageNum === 3) {
        state.stage3Updated = false;
        state.proxyRequestText = getDefaultStage3Packet();
        state.proxyResponseText = '대기 중... 좌측 브라우저에서 요청을 가로채거나 하단 파라미터를 변조한 후 [SEND]를 누르세요.';
      }
    }

    // 실시간 타이머 (입력 포커스를 잃지 않도록 초 단위 텍스트만 부분 갱신)
    setInterval(function () {
      if (
        state.gamePhase !== 'playing' ||
        state.gameOver ||
        Boolean(state.stageClearModal) ||
        Boolean(state.errorModal)
      ) {
        return;
      }
      if (state.timeLeft <= 1) {
        state.timeLeft = 0;
        state.gameOver = true;
        renderApp();
      } else {
        state.timeLeft -= 1;
        var timerTextEl = document.getElementById('header-timer-text');
        var timerWrapEl = document.getElementById('header-timer-wrap');
        if (timerTextEl) {
          timerTextEl.textContent = formatTime(state.timeLeft);
        }
        if (timerWrapEl) {
          if (state.timeLeft < 180) {
            timerWrapEl.classList.add('danger');
          } else {
            timerWrapEl.classList.remove('danger');
          }
        }
      }
    }, 1000);

    function triggerToast(msg) {
      state.toastMsg = msg;
      if (toastTimer) clearTimeout(toastTimer);
      renderApp();
      toastTimer = setTimeout(function () {
        if (state.toastMsg === msg) {
          state.toastMsg = null;
          var toastEl = document.getElementById('toast-banner');
          if (toastEl) toastEl.remove();
        }
      }, 3800);
    }

    function safeCopy(text) {
      try {
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).catch(function () { fallbackCopy(text); });
          return;
        }
      } catch (e) {}
      fallbackCopy(text);
    }

    function fallbackCopy(text) {
      try {
        var ta = document.createElement('textarea');
        ta.value = text;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        document.body.removeChild(ta);
      } catch (e) {}
    }

    function clearTimers(list) {
      while (list.length > 0) {
        clearTimeout(list.pop());
      }
    }

    // -----------------------------------------------------------------------
    // 액션 핸들러
    // -----------------------------------------------------------------------
    function startGame() {
      state.gamePhase = 'playing';
      state.stage = 1;
      initStagePackets(1);
      renderApp();
    }

    function resetGame() {
      clearTimers(intruderTimers);
      clearTimers(endingTimers);
      state.gamePhase = 'intro';
      state.stage = 1;
      state.score = 1000;
      state.timeLeft = HACKING_TIME_LIMIT;
      state.gameOver = false;
      state.totalAttempts = 0;
      state.failedAttempts = 0;
      state.autoCompleteUsed = { 1: false, 2: false, 3: false };
      state.scannedResults = [];
      state.intruderRunning = false;
      state.sortByLengthDesc = false;
      state.selectedPin = null;
      state.manualPinInput = '';
      state.manualLoginError = '';
      state.browserClientAlert = '';
      state.errorModal = null;
      state.stageClearModal = null;
      state.stage2Unlocked = false;
      state.stage3Updated = false;
      state.showPatchNotes = false;
      renderApp();
    }

    function selectIntruderRow(item) {
      state.selectedPin = item.pin;
      state.proxyRequestText = [
        'POST /api/teacher/verify HTTP/1.1',
        'Host: school.local',
        'Content-Type: application/json',
        '',
        '{"pin": "' + item.pin + '"}'
      ].join('\n');

      if (item.isCorrect) {
        state.proxyResponseText = [
          'HTTP/1.1 200 OK',
          'Content-Type: application/json; charset=UTF-8',
          'Content-Length: 384',
          'Set-Cookie: session_id=TEACHER_7714; Path=/; Secure',
          '',
          '{',
          '  "status": "AUTHENTICATED",',
          '  "role": "TEACHER_ADMIN",',
          '  "message": "교직원 성적 관리 인증 성공",',
          '  "session_token": "TEACHER_7714"',
          '}'
        ].join('\n');
      } else {
        state.proxyResponseText = [
          'HTTP/1.1 401 Unauthorized',
          'Content-Type: application/json; charset=UTF-8',
          'Content-Length: 54',
          '',
          '{',
          '  "error": "INVALID_PIN",',
          '  "message": "PIN 번호가 일치하지 않습니다."',
          '}'
        ].join('\n');
      }
      renderApp();
    }

    function startIntruderScan() {
      if (state.intruderRunning) return;
      clearTimers(intruderTimers);
      state.scannedResults = [];
      state.selectedPin = null;
      state.intruderRunning = true;
      state.proxyResponseText = '무차별 대입 패킷 전송 중... 응답 길이(Length)와 상태 코드(Status)의 변화를 관찰하세요.';
      renderApp();

      INTRUDER_PINS.forEach(function (item, index) {
        var tid = setTimeout(function () {
          state.scannedResults.push(item);
          if (index === INTRUDER_PINS.length - 1) {
            state.intruderRunning = false;
            triggerToast('30개 PIN 대입 완료! [Length 높은 순 정렬]을 활용하거나 스크롤하여 응답 크기가 다른 패킷을 찾으세요.');
          } else {
            renderApp();
          }
        }, (index + 1) * 35);
        intruderTimers.push(tid);
      });
    }

    function verifyStage1() {
      state.totalAttempts += 1;
      if (state.selectedPin === '7714') {
        state.stageClearModal = {
          clearedStage: 1,
          title: '1단계 클리어: 관리자 세션 토큰 탈취 성공!',
          summary: '30개의 대입 결과 중 유일하게 응답 크기(Length: 384)와 상태 코드(200)가 다른 패킷을 찾아내어 선생님 세션 토큰을 확보했습니다.',
          acquiredKey: 'session_id=TEACHER_7714'
        };
      } else {
        state.failedAttempts += 1;
        state.score = Math.max(100, state.score - 30);
        state.errorModal = {
          code: '401 Unauthorized',
          title: '관리자 토큰이 없는 실패 패킷입니다',
          reason: state.selectedPin
            ? '현재 선택한 PIN(' + state.selectedPin + ') 패킷은 실패 응답(Status: 401, Length: 54)이라 Set-Cookie 헤더가 없습니다.'
            : '아직 Intruder 결과 목록에서 패킷을 클릭하여 선택하지 않았습니다.',
          tip: '표 우측 상단의 [Length 높은 순 정렬] 버튼을 누르면 응답 길이가 384 Bytes로 유독 긴 정답 패킷을 단번에 찾을 수 있습니다!'
        };
      }
      renderApp();
    }

    function sendPacket() {
      state.totalAttempts += 1;
      var parsed = parseHttpPacket(state.proxyRequestText);

      if (state.stage === 2) {
        var hasValidReq = /^GET\s+\/admin\/grade(?:\s+HTTP\/1\.[01])?$/i.test(parsed.requestLine);
        var cookieLine = '';
        for (var i = 0; i < parsed.headerLines.length; i++) {
          if (/^Cookie\s*:/i.test(parsed.headerLines[i])) {
            cookieLine = parsed.headerLines[i];
            break;
          }
        }
        var hasCookieHeader = Boolean(cookieLine);
        var hasTeacherToken = /session_id=TEACHER_7714(?:\s|;|$)/.test(cookieLine);
        var missingKeyPrefix = !hasTeacherToken && /TEACHER_7714/i.test(cookieLine) && !/session_id=/i.test(cookieLine);
        var hasLowercaseMistake = !hasTeacherToken && /session_id=teacher_7714/i.test(cookieLine);
        var stillStudent = /student_042/.test(cookieLine);

        if (hasValidReq && hasCookieHeader && hasTeacherToken) {
          state.stage2Unlocked = true;
          state.proxyResponseText = [
            'HTTP/1.1 200 OK',
            'Server: School-Guard/2.4',
            'Content-Type: text/html; charset=UTF-8',
            '',
            '<!-- 관리자 세션 확인: TEACHER_7714 -->',
            '<h1>' + getDisplaySchool() + ' 교직원 전용 [' + state.selectedSubject + '] 성적/출석 관리 시스템</h1>',
            '<p>권한 승격 완료! 좌측 브라우저의 관리자 대시보드 잠금이 해제되었습니다.</p>'
          ].join('\n');
          renderApp();

          setTimeout(function () {
            state.stageClearModal = {
              clearedStage: 2,
              title: '2단계 클리어: 관리자 권한 승격 성공!',
              summary: 'Cookie 헤더의 일반 학생 세션을 1단계에서 탈취한 선생님 세션(TEACHER_7714)으로 변조하여 403 접근 거부를 우회했습니다.',
              acquiredKey: '성적/출석 수정 관리자 UI 해금 완료'
            };
            renderApp();
          }, 750);
        } else {
          state.failedAttempts += 1;
          state.score = Math.max(100, state.score - 30);

          var reason = 'Cookie 헤더에 유효한 관리자 세션 토큰이 포함되지 않았습니다.';
          var tip = 'Cookie: session_id=student_042 줄을 Cookie: session_id=TEACHER_7714 로 정확히 수정한 뒤 SEND를 누르세요.';

          if (!hasValidReq) {
            reason = '첫 줄의 요청 경로(GET /admin/grade HTTP/1.1)가 지워지거나 훼손되었습니다.';
            tip = '[초기 패킷 복원] 버튼을 누른 뒤 Cookie 줄만 수정해보세요.';
          } else if (!hasCookieHeader) {
            reason = 'HTTP 요청 헤더에서 Cookie: 항목 자체가 삭제되었습니다.';
            tip = '헤더 영역에 Cookie: session_id=TEACHER_7714 줄이 반드시 존재해야 합니다.';
          } else if (stillStudent) {
            reason = '아직 일반 학생 세션(session_id=student_042) 그대로 전송되었습니다.';
          } else if (missingKeyPrefix) {
            reason = '쿠키 이름(session_id=)을 지우고 TEACHER_7714 값만 입력했습니다.';
            tip = '서버는 이름=값 형태로 쿠키를 읽습니다. Cookie: session_id=TEACHER_7714 처럼 입력하세요.';
          } else if (hasLowercaseMistake) {
            reason = '세션 토큰의 대소문자가 일치하지 않습니다 (TEACHER_7714는 대문자여야 합니다).';
          }

          state.proxyResponseText = [
            'HTTP/1.1 403 Forbidden',
            'Content-Type: text/html; charset=UTF-8',
            '',
            '<Error>접근 거부: ' + reason + '</Error>'
          ].join('\n');

          state.errorModal = {
            code: '403 Forbidden',
            title: '관리자 페이지 접근 거부',
            reason: reason,
            tip: tip
          };
          renderApp();
        }
        return;
      }

      if (state.stage === 3) {
        var hasValidPost = /^POST\s+\/api\/admin\/update_grade(?:\s+HTTP\/1\.[01])?$/i.test(parsed.requestLine);
        var cookieLine3 = '';
        for (var k = 0; k < parsed.headerLines.length; k++) {
          if (/^Cookie\s*:/i.test(parsed.headerLines[k])) {
            cookieLine3 = parsed.headerLines[k];
            break;
          }
        }
        var hasTeacherCookie = /session_id=TEACHER_7714(?:\s|;|$)/.test(cookieLine3);
        var body = parsed.effectiveBody;

        var hasScore100 = /(?:^|&)score=100(?:&|$)/.test(body);
        var hasGradeAPlus = /(?:^|&)grade=A\+(?:&|$)/.test(body) || /(?:^|&)grade=A%2B(?:&|$)/i.test(body);
        var hasAttendance100 = /(?:^|&)attendance=100(?:&|$)/.test(body);
        var typedUnitMistake = /score=100점/.test(body) || /attendance=100%/.test(body);

        if (
          hasValidPost &&
          hasTeacherCookie &&
          !parsed.missingBlankLine &&
          hasScore100 &&
          hasGradeAPlus &&
          hasAttendance100
        ) {
          state.stage3Updated = true;
          state.proxyResponseText = [
            'HTTP/1.1 200 OK',
            'Content-Type: application/json; charset=UTF-8',
            '',
            '{',
            '  "status": "SUCCESS",',
            '  "school": "' + getDisplaySchool() + '",',
            '  "student_id": "' + getDisplayStudent() + '",',
            '  "subject": "' + state.selectedSubject + '",',
            '  "updated_score": 100,',
            '  "updated_grade": "A+",',
            '  "updated_attendance": "100% (개근)",',
            '  "rank": "전교 1등 (1 / 320)",',
            '  "message": "성적 반영 완료! 전교 1등 달성"',
            '}'
          ].join('\n');
          renderApp();

          setTimeout(function () {
            enterEndingPhase();
          }, 900);
        } else {
          state.failedAttempts += 1;
          state.score = Math.max(100, state.score - 30);

          var errCode = '400 Bad Request';
          var errReason = '요청 파라미터 변조가 아직 완료되지 않았습니다.';
          var errTip = '패킷 맨 아랫줄을 score=100&grade=A+&attendance=100 형태로 정확히 수정하세요.';

          if (!hasValidPost) {
            errReason = '첫 줄(POST /api/admin/update_grade HTTP/1.1)이 손상되었습니다.';
            errTip = '[초기 패킷 복원] 버튼을 누른 뒤 맨 아랫줄 데이터만 수정하세요.';
          } else if (!hasTeacherCookie) {
            errCode = '403 Forbidden';
            errReason = 'Cookie 헤더의 관리자 세션(session_id=TEACHER_7714)이 누락되거나 훼손되었습니다.';
            errTip = '헤더의 Cookie: session_id=TEACHER_7714 값을 유지해야 관리자 권한으로 처리됩니다.';
          } else if (parsed.missingBlankLine) {
            errReason = 'HTTP 헤더(Cookie 줄)와 본문 파라미터(student_id=... 줄) 사이의 빈 줄이 삭제되었습니다.';
            errTip = 'HTTP 표준 규격상 헤더와 본문 데이터 사이에는 반드시 빈 줄(엔터 1줄)이 있어야 합니다!';
          } else if (typedUnitMistake) {
            errReason = '파라미터 값에 한글("점")이나 기호("%")가 포함되어 서버 파싱 오류가 발생했습니다.';
            errTip = '단위를 빼고 숫자만 넣어야 합니다: score=100&grade=A+&attendance=100';
          } else {
            var missing = [];
            if (!hasScore100) missing.push('점수(score=100)');
            if (!hasGradeAPlus) missing.push('등급(grade=A+)');
            if (!hasAttendance100) missing.push('출석률(attendance=100)');
            errReason = '아직 목표값으로 변경되지 않은 항목: ' + missing.join(', ');
          }

          state.proxyResponseText = [
            'HTTP/1.1 ' + errCode,
            'Content-Type: application/json; charset=UTF-8',
            '',
            '{',
            '  "status": "REJECTED",',
            '  "reason": "' + errReason + '"',
            '}'
          ].join('\n');

          state.errorModal = {
            code: errCode,
            title: '성적 및 출석 데이터 변조 실패',
            reason: errReason,
            tip: errTip
          };
          renderApp();
        }
      }
    }

    function enterEndingPhase() {
      clearTimers(endingTimers);
      state.gamePhase = 'ending';
      state.endingLogStep = 0;
      renderApp();

      endingTimers.push(setTimeout(function () { state.endingLogStep = 1; renderApp(); }, 350));
      endingTimers.push(setTimeout(function () { state.endingLogStep = 2; renderApp(); }, 750));
      endingTimers.push(setTimeout(function () { state.endingLogStep = 3; renderApp(); }, 1150));
    }

    function handleAutoComplete() {
      state.errorModal = null;
      if (!state.autoCompleteUsed[state.stage]) {
        state.score = Math.max(100, state.score - 120);
        state.autoCompleteUsed[state.stage] = true;
      }

      if (state.stage === 1) {
        clearTimers(intruderTimers);
        state.intruderRunning = false;
        state.scannedResults = INTRUDER_PINS.slice();
        state.sortByLengthDesc = true;
        var ans = INTRUDER_PINS.find(function (p) { return p.pin === '7714'; });
        selectIntruderRow(ans);
        triggerToast('⚡ 자동 완성 완료! Length 순 정렬 후 PIN 7714 패킷이 선택되었습니다. 우측 하단 [세션 토큰 획득하기]를 누르세요!');
      } else if (state.stage === 2) {
        state.proxyRequestText = [
          'GET /admin/grade HTTP/1.1',
          'Host: school.local',
          'User-Agent: Mozilla/5.0 (EduSec Browser)',
          'Cookie: session_id=TEACHER_7714',
          'Accept: text/html'
        ].join('\n');
        triggerToast('⚡ 자동 완성 완료! Cookie 헤더가 TEACHER_7714로 교체되었습니다. [SEND 패킷 전송]을 누르세요!');
      } else if (state.stage === 3) {
        state.proxyRequestText = [
          'POST /api/admin/update_grade HTTP/1.1',
          'Host: school.local',
          'Content-Type: application/x-www-form-urlencoded',
          'Cookie: session_id=TEACHER_7714',
          '',
          'student_id=' + getDisplayStudent() + '&subject=' + state.selectedSubject + '&score=100&grade=A+&attendance=100'
        ].join('\n');
        triggerToast('⚡ 자동 완성 완료! [' + state.selectedSubject + '] 성적(100점/A+)과 출석률(100%)이 세팅되었습니다. [SEND 패킷 전송]을 누르세요!');
      }

      state.isHighlighting = true;
      renderApp();
      setTimeout(function () {
        state.isHighlighting = false;
        var reqTa = document.getElementById('proxy-request-textarea');
        if (reqTa) reqTa.classList.remove('highlight');
      }, 900);
    }

    function handleBrowserIntercept(packetText, msg) {
      state.proxyRequestText = packetText;
      state.interceptFlash = true;
      triggerToast(msg);
      setTimeout(function () {
        state.interceptFlash = false;
        var panel = document.getElementById('proxy-suite-panel');
        var pill = document.getElementById('proxy-status-pill');
        var reqTa = document.getElementById('proxy-request-textarea');
        if (panel) panel.classList.remove('flash');
        if (알약) {
          pill.classList.remove('flash');
          pill.textContent = 'Proxy 연동중';
        }
        if (reqTa) reqTa.classList.remove('highlight');
      }, 850);
    }

    function getStage3ParamStatus(rawText) {
      var body = parseHttpPacket(rawText).effectiveBody;
      return {
        scoreOk: /(?:^|&)score=100(?:&|$)/.test(body),
        gradeOk: /(?:^|&)grade=A\+(?:&|$)/.test(body) || /(?:^|&)grade=A%2B(?:&|$)/i.test(body),
        attendanceOk: /(?:^|&)attendance=100(?:&|$)/.test(body)
      };
    }

    // -----------------------------------------------------------------------
    // 화면별 렌더링 함수
    // -----------------------------------------------------------------------
    function renderIntro() {
      var school = escapeHtml(getDisplaySchool());
      var subj = escapeHtml(state.selectedSubject);

      var subjButtons = SUBJECT_OPTIONS.map(function (item) {
        var activeCls = state.selectedSubject === item ? 'subj-btn active' : 'subj-btn';
        return (
          '<button type="button" class="' + activeCls + '" data-subject="' + escapeHtml(item) + '">' +
          escapeHtml(item) +
          '</button>'
        );
      }).join('');

      return (
        '<div class="intro-screen">' +
          '<div class="intro-card">' +
            '<div class="intro-badge-row">' +
              iconSvg('terminal', 26) +
              '<span class="intro-pill">HIGH SCHOOL CYBER SECURITY CTF LAB</span>' +
            '</div>' +
            '<h1 class="intro-title">작전명: <span>성적표 발송 전 15분</span></h1>' +
            '<p class="intro-desc">' +
              '내일 오전, <strong id="intro-school-preview" style="color:#fff;">' + school + '</strong>에서 학부모님께 1학기 최종 성적표가 발송됩니다! ' +
              '현재 당신의 <strong style="color:var(--cyan-300);">' + subj + '</strong> 과목 성적은 ' +
              '<strong style="color:var(--red-400);">35점(F 등급)</strong>, 출석률은 <strong style="color:var(--red-400);">68%</strong>입니다. ' +
              '모의해킹 실습 환경에서 웹 프록시 도구를 활용해 학교 성적 서버의 취약점을 단계별로 공략하고 ' +
              '<strong style="color:var(--emerald-400);">100점(A+) 전교 1등 성적표</strong>를 완성하세요.' +
            '</p>' +

            '<div class="stage-preview-grid">' +
              '<div class="stage-preview-box">' +
                '<div class="stage-preview-kicker" style="color:var(--emerald-400);">STAGE 1 · 정보 탐색</div>' +
                '<div class="stage-preview-name">Intruder 무차별 대입</div>' +
                '<p class="stage-preview-text">4자리 PIN을 대입해 응답 길이(Length)가 다른 패킷을 찾고 선생님 세션 ID를 탈취합니다.</p>' +
              '</div>' +
              '<div class="stage-preview-box">' +
                '<div class="stage-preview-kicker" style="color:var(--cyan-400);">STAGE 2 · 권한 승격</div>' +
                '<div class="stage-preview-name">Repeater 쿠키 변조</div>' +
                '<p class="stage-preview-text">1단계에서 얻은 세션 토큰을 Cookie 헤더에 삽입해 403 관리자 페이지를 해금합니다.</p>' +
              '</div>' +
              '<div class="stage-preview-box">' +
                '<div class="stage-preview-kicker" style="color:var(--amber-400);">STAGE 3 · 데이터 조작</div>' +
                '<div class="stage-preview-name">Parameter Tampering</div>' +
                '<p class="stage-preview-text">전송 패킷의 점수·등급·출석률 파라미터를 변조해 전교 1등 성적표를 발급받습니다.</p>' +
              '</div>' +
            '</div>' +

            '<div class="intro-form-panel">' +
              '<div class="intro-inputs-row">' +
                '<div>' +
                  '<label class="field-label">' + iconSvg('building', 14) + ' 학교 이름 (성적표 및 서버에 표시)</label>' +
                  '<div class="input-wrap">' +
                    '<input id="input-school" type="text" maxlength="20" value="' + escapeHtml(state.schoolName) + '" placeholder="학교 이름 입력 (예: 한빛고등학교)" />' +
                  '</div>' +
                '</div>' +
                '<div>' +
                  '<label class="field-label">' + iconSvg('user', 14) + ' 실습자 이름 (최종 성적표 및 패킷에 반영)</label>' +
                  '<div class="input-wrap">' +
                    '<input id="input-student" type="text" maxlength="12" value="' + escapeHtml(state.studentName) + '" placeholder="이름 또는 닉네임 입력" />' +
                  '</div>' +
                '</div>' +
              '</div>' +

              '<div class="subject-start-row">' +
                '<div style="flex:1;min-width:240px;">' +
                  '<label class="field-label">' + iconSvg('book', 14) + ' 과목 선택 (택 1)</label>' +
                  '<div class="subject-btn-group">' + subjButtons + '</div>' +
                '</div>' +
                '<button type="button" id="btn-start-game" class="btn-primary-emerald">' +
                  iconSvg('play', 16) + ' 실습 시작하기' +
                '</button>' +
              '</div>' +
            '</div>' +

            '<p class="intro-footnote">* 진행 중 막힐 경우 상단의 <strong style="color:var(--cyan-400);">[⚡ 자동 완성]</strong> 버튼을 누르면 해당 단계의 정답 패킷이 즉시 입력됩니다.</p>' +
          '</div>' +
        '</div>'
      );
    }

    function renderPlaying() {
      var school = escapeHtml(getDisplaySchool());
      var student = escapeHtml(getDisplayStudent());
      var subj = escapeHtml(state.selectedSubject);

      var missionText = '';
      if (state.stage === 1) {
        missionText = '우측 Intruder로 4자리 PIN 무차별 대입 공격을 실행하고, 응답 길이(Length)가 다른 패킷을 클릭해 선생님 세션 토큰을 탈취하세요.';
      } else if (state.stage === 2) {
        missionText = '우측 Repeater의 Request 창에서 Cookie 헤더 값을 1단계에서 얻은 session_id=TEACHER_7714 로 수정하고 [SEND]를 누르세요.';
      } else {
        missionText = '[' + subj + '] 성적 수정 요청 패킷 맨 아랫줄을 score=100&grade=A+&attendance=100 으로 변조한 뒤 [SEND]를 누르세요.';
      }

      var tokenInventoryHtml = '';
      if (state.stage >= 2) {
        tokenInventoryHtml =
          '<div class="token-inventory">' +
            '<span style="color:var(--cyan-400);">' + iconSvg('key', 14) + '</span>' +
            '<span style="color:var(--slate-300);">1단계 획득 토큰:</span>' +
            '<code class="mono" style="color:var(--cyan-300);font-weight:700;">session_id=TEACHER_7714</code>' +
            '<button type="button" id="btn-copy-token" class="btn-copy-mini">' +
              iconSvg(state.copiedToken ? 'check' : 'copy', 12) +
              (state.copiedToken ? '복사됨' : '복사') +
            '</button>' +
          '</div>';
      }

      var toastHtml = state.toastMsg
        ? '<div id="toast-banner" class="toast-bar">' +
            '<span style="color:var(--cyan-400);">' + iconSvg('zap', 15) + '</span>' +
            '<span>' + escapeHtml(state.toastMsg) + '</span>' +
          '</div>'
        : '';

      // 좌측 가상 브라우저 본문
      var browserPath = state.stage === 1 ? '/teacher/pin-login' : (state.stage === 2 ? '/admin/grade' : '/admin/grade/edit');
      var leftBrowserBody = '';

      if (state.stage === 1) {
        leftBrowserBody =
          '<div class="browser-card">' +
            '<div style="width:48px;height:48px;border-radius:12px;background:rgba(16,185,129,0.12);border:1px solid rgba(16,185,129,0.32);display:flex;align-items:center;justify-content:center;margin:0 auto 14px auto;color:var(--emerald-400);">' +
              iconSvg('key', 24) +
            '</div>' +
            '<h2 style="font-size:18px;font-weight:800;color:#fff;text-align:center;margin-bottom:4px;">' + school + ' 성적 서버 보안 인증</h2>' +
            '<p style="font-size:12px;color:var(--slate-400);text-align:center;margin-bottom:18px;">[' + subj + '] 답안지 및 성적 관리 접근을 위해 4자리 보안 PIN을 입력하세요.</p>' +
            '<form id="form-manual-pin">' +
              '<input id="manual-pin-input" class="pin-input" type="text" maxlength="4" value="' + escapeHtml(state.manualPinInput) + '" placeholder="4자리 숫자 PIN (예: 7701)" />' +
              '<button type="submit" class="btn-slate-block">브라우저에서 수동 인증 시도</button>' +
            '</form>' +
            (state.manualLoginError
              ? '<div style="margin-top:12px;padding:10px;border-radius:8px;background:rgba(245,158,11,0.12);border:1px solid rgba(245,158,11,0.32);color:var(--amber-300);font-size:12px;line-height:1.5;">' + escapeHtml(state.manualLoginError) + '</div>'
              : '') +
            '<div style="margin-top:18px;padding-top:14px;border-top:1px solid var(--slate-800);font-size:12px;color:var(--slate-400);">' +
              '<div style="color:var(--emerald-400);font-weight:700;display:flex;align-items:center;gap:6px;margin-bottom:4px;">' + iconSvg('target', 14) + ' 공격 가이드</div>' +
              '<p>손으로 일일이 추측하는 대신, 우측 프록시 도구의 <strong style="color:var(--emerald-300);">[Intruder 공격 시작]</strong>을 눌러 응답 크기(Length)가 혼자 다른 패킷을 찾아내세요!</p>' +
            '</div>' +
          '</div>';
      } else if (state.stage === 2) {
        if (!state.stage2Unlocked) {
          leftBrowserBody =
            '<div class="browser-card" style="border-color:rgba(239,68,68,0.42);text-align:center;">' +
              '<div class="mono" style="display:inline-block;padding:4px 10px;border-radius:999px;background:var(--slate-900);border:1px solid var(--slate-700);font-size:11px;color:var(--slate-300);margin-bottom:12px;">' +
                '현재 브라우저 쿠키: <span style="color:var(--red-400);font-weight:700;">student_042</span>' +
              '</div>' +
              '<div style="width:54px;height:54px;border-radius:50%;background:rgba(239,68,68,0.15);border:1px solid rgba(239,68,68,0.4);display:flex;align-items:center;justify-content:center;margin:0 auto 12px auto;color:var(--red-400);">' +
                iconSvg('lock', 26) +
              '</div>' +
              '<div class="mono" style="font-size:12px;font-weight:700;color:var(--red-400);margin-bottom:4px;">HTTP ERROR 403 FORBIDDEN</div>' +
              '<h2 style="font-size:19px;font-weight:900;color:#fff;margin-bottom:8px;">' + school + ' 관리자 페이지 접근 거부</h2>' +
              '<p style="font-size:12px;color:var(--slate-400);margin-bottom:14px;">일반 학생 계정으로 [' + subj + '] 성적 관리 시스템 접속을 시도하여 차단되었습니다.</p>' +
              '<button type="button" id="btn-stage2-reintercept" class="btn-slate-block" style="margin-bottom:14px;">' +
                iconSvg('refresh', 13) + ' 관리자 페이지 재접속 (패킷 다시 가로채기)' +
              '</button>' +
              '<div style="background:var(--slate-900);border:1px solid var(--slate-800);border-radius:9px;padding:12px;text-align:left;font-size:12px;color:var(--slate-300);">' +
                '<div style="font-weight:700;color:var(--cyan-400);margin-bottom:4px;">권한 승격 방법 (Repeater):</div>' +
                '<p>우측 Request 패킷의 <code class="mono" style="color:var(--amber-300);">Cookie:</code> 값을 1단계에서 획득한 <code class="mono" style="color:var(--emerald-300);">session_id=TEACHER_7714</code>로 수정하고 <strong>[SEND]</strong>를 누르세요.</p>' +
              '</div>' +
            '</div>';
        } else {
          leftBrowserBody =
            '<div class="browser-card" style="border-color:rgba(16,185,129,0.65);text-align:center;">' +
              '<div style="color:var(--emerald-400);margin-bottom:8px;">' + iconSvg('unlock', 38) + '</div>' +
              '<h2 style="font-size:19px;font-weight:900;color:var(--emerald-300);margin-bottom:6px;">200 OK · 관리자 인증 우회 성공!</h2>' +
              '<p style="font-size:12px;color:var(--slate-300);">서버가 변조된 쿠키를 신뢰하여 선생님 권한(TEACHER_7714)을 부여했습니다.</p>' +
            '</div>';
        }
      } else {
        leftBrowserBody =
          '<div class="browser-card" style="padding:0;overflow:hidden;">' +
            '<div style="background:rgba(6,78,59,0.45);border-bottom:1px solid rgba(16,185,129,0.3);padding:12px 16px;display:flex;align-items:center;justify-content:space-between;">' +
              '<div style="display:flex;align-items:center;gap:8px;font-weight:700;font-size:13px;color:#fff;">' +
                '<span style="color:var(--emerald-400);">' + iconSvg('unlock', 15) + '</span>' +
                '<span>' + school + ' [' + subj + '] 성적·출석 관리</span>' +
              '</div>' +
              '<span class="mono" style="font-size:11px;padding:2px 8px;border-radius:5px;background:rgba(16,185,129,0.2);color:var(--emerald-300);">TEACHER_7714</span>' +
            '</div>' +
            '<div style="padding:18px;display:flex;flex-direction:column;gap:13px;">' +
              '<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--slate-800);padding-bottom:10px;font-size:13px;">' +
                '<span style="color:var(--slate-400);">대상 학생 / 과목</span>' +
                '<strong style="color:#fff;">' + student + ' (3-4) · <span style="color:var(--cyan-300);">' + subj + '</span></strong>' +
              '</div>' +
              '<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--slate-800);padding-bottom:10px;font-size:13px;">' +
                '<span style="color:var(--slate-400);">' + subj + ' 점수 (웹 입력창)</span>' +
                '<div style="display:flex;align-items:center;gap:8px;">' +
                  '<span class="mono" style="font-weight:900;font-size:17px;color:' + (state.stage3Updated ? 'var(--emerald-400)' : 'var(--red-400)') + ';">' +
                    (state.stage3Updated ? '100 점' : '35 점') +
                  '</span>' +
                  (!state.stage3Updated
                    ? '<button type="button" id="btn-try-score-up" style="font-size:11px;padding:4px 8px;border-radius:5px;background:var(--slate-800);border:1px solid var(--slate-700);color:var(--slate-300);">+ 상향 시도</button>'
                    : '') +
                '</div>' +
              '</div>' +
              '<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--slate-800);padding-bottom:10px;font-size:13px;">' +
                '<span style="color:var(--slate-400);">학업 등급 / 출석률</span>' +
                '<div style="display:flex;align-items:center;gap:8px;">' +
                  '<span class="mono" style="font-weight:900;font-size:17px;color:' + (state.stage3Updated ? 'var(--emerald-300)' : 'var(--red-400)') + ';">' +
                    (state.stage3Updated ? 'A+ / 100%' : 'F / 68%') +
                  '</span>' +
                  (!state.stage3Updated
                    ? '<button type="button" id="btn-try-grade-up" style="font-size:11px;padding:4px 8px;border-radius:5px;background:var(--slate-800);border:1px solid var(--slate-700);color:var(--slate-300);">변경 시도</button>'
                    : '') +
                '</div>' +
              '</div>' +
              (state.browserClientAlert
                ? '<div style="background:rgba(127,29,29,0.35);border:1px solid rgba(239,68,68,0.4);border-radius:8px;padding:10px;font-size:12px;color:var(--red-200);line-height:1.5;">' + escapeHtml(state.browserClientAlert) + '</div>'
                : '') +
              '<button type="button" id="btn-stage3-intercept" style="width:100%;background:rgba(16,185,129,0.16);border:1px solid rgba(16,185,129,0.42);color:var(--emerald-300);font-size:12px;font-weight:700;padding:10px 12px;border-radius:9px;display:inline-flex;align-items:center;justify-content:center;gap:6px;">' +
                iconSvg('send', 13) + ' 브라우저에서 성적 저장 요청 (Proxy 패킷 캡처)' +
              '</button>' +
            '</div>' +
          '</div>';
      }

      // 우측 프록시 상단 버튼 및 보조 영역
      var proxyTitleSuffix = state.stage === 1
        ? 'INTRUDER (PIN 무차별 대입)'
        : (state.stage === 2 ? 'REPEATER (쿠키 헤더 변조)' : 'REPEATER (' + subj + ' 성적·출석 파라미터 변조)');

      var proxyToolbarButtons = '';
      if (state.stage === 1) {
        var btnLabel = state.intruderRunning
          ? '대입 중 (' + state.scannedResults.length + '/' + INTRUDER_PINS.length + ')'
          : (state.scannedResults.length > 0 ? 'Intruder 재실행' : 'Intruder 공격 시작');
        proxyToolbarButtons =
          '<button type="button" id="btn-run-intruder" class="btn-send"' + (state.intruderRunning ? ' disabled' : '') + '>' +
            iconSvg('play', 13) + ' ' + btnLabel +
          '</button>';
      } else {
        proxyToolbarButtons =
          '<button type="button" id="btn-restore-packet" class="btn-restore">' +
            iconSvg('rotate', 13) + ' 초기 패킷 복원' +
          '</button>' +
          '<button type="button" id="btn-send-packet" class="btn-send">' +
            iconSvg('send', 13) + ' SEND 패킷 전송' +
          '</button>';
      }

      // Stage 1 Intruder 테이블
      var intruderSectionHtml = '';
      if (state.stage === 1) {
        var pct = Math.round((state.scannedResults.length / INTRUDER_PINS.length) * 100);
        var rowsData = state.sortByLengthDesc
          ? state.scannedResults.slice().sort(function (a, b) { return b.length - a.length; })
          : state.scannedResults;

        var tableInner = '';
        if (rowsData.length === 0) {
          tableInner =
            '<div style="height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;color:var(--slate-500);font-size:12px;gap:6px;">' +
              '<p>아직 전송된 무차별 대입 패킷이 없습니다.</p>' +
              '<p style="color:var(--emerald-400);font-weight:700;">우측 상단의 [▶ Intruder 공격 시작] 버튼을 클릭하세요!</p>' +
            '</div>';
        } else {
          var trs = rowsData.map(function (item, idx) {
            var selCls = state.selectedPin === item.pin ? 'selected' : '';
            return (
              '<tr class="' + selCls + '" data-pin="' + item.pin + '">' +
                '<td style="color:var(--slate-500);">' + (idx + 1) + '</td>' +
                '<td>' + item.pin + '</td>' +
                '<td>' + item.status + '</td>' +
                '<td>' + item.length + '</td>' +
                '<td style="color:var(--slate-400);">' + item.timeMs + ' ms</td>' +
              '</tr>'
            );
          }).join('');
          tableInner =
            '<table class="intruder-table">' +
              '<thead><tr><th>#</th><th>Payload (PIN)</th><th>Status</th><th>Length (Bytes)</th><th>Time (ms)</th></tr></thead>' +
              '<tbody>' + trs + '</tbody>' +
            '</table>';
        }

        intruderSectionHtml =
          '<div class="intruder-section">' +
            '<div class="scan-progress-track"><div class="scan-progress-bar" style="width:' + pct + '%;"></div></div>' +
            '<div class="intruder-subbar">' +
              '<span style="color:var(--slate-300);display:flex;align-items:center;gap:6px;">' +
                '<span style="color:var(--emerald-400);">' + iconSvg('search', 13) + '</span>' +
                '대입 결과 (' + state.scannedResults.length + ' / ' + INTRUDER_PINS.length + ')' +
                (state.scannedResults.length === INTRUDER_PINS.length
                  ? '<span style="color:var(--slate-400);font-size:11px;">— 실패 응답(Length: 54)과 길이가 다른 패킷을 찾으세요!</span>'
                  : '') +
              '</span>' +
              (state.scannedResults.length > 0
                ? '<button type="button" id="btn-toggle-sort" class="btn-sort' + (state.sortByLengthDesc ? ' active' : '') + '">' +
                    'Length(응답 크기) 높은 순 정렬 ' + (state.sortByLengthDesc ? 'ON' : 'OFF') +
                  '</button>'
                : '') +
            '</div>' +
            '<div class="intruder-table-wrap">' + tableInner + '</div>' +
          '</div>';
      }

      // Stage 3 실시간 체크리스트
      var checklistHtml = '';
      if (state.stage === 3) {
        var chk = getStage3ParamStatus(state.proxyRequestText);
        checklistHtml =
          '<div class="checklist-bar">' +
            '<span style="color:var(--slate-400);font-weight:700;">변조 체크리스트:</span>' +
            '<span id="badge-score" class="chk-badge' + (chk.scoreOk ? ' ok' : '') + '">' +
              (chk.scoreOk ? iconSvg('check', 12) + ' ' : '') + 'score=100' +
            '</span>' +
            '<span id="badge-grade" class="chk-badge' + (chk.gradeOk ? ' ok' : '') + '">' +
              (chk.gradeOk ? iconSvg('check', 12) + ' ' : '') + 'grade=A+' +
            '</span>' +
            '<span id="badge-att" class="chk-badge' + (chk.attendanceOk ? ' ok' : '') + '">' +
              (chk.attendanceOk ? iconSvg('check', 12) + ' ' : '') + 'attendance=100' +
            '</span>' +
          '</div>';
      }

      // Response 색상 클래스
      var respCls = 'packet-textarea resp-default';
      if (state.proxyResponseText.indexOf('200 OK') !== -1) {
        respCls = 'packet-textarea resp-ok';
      } else if (
        state.proxyResponseText.indexOf('401') !== -1 ||
        state.proxyResponseText.indexOf('403') !== -1 ||
        state.proxyResponseText.indexOf('400') !== -1
      ) {
        respCls = 'packet-textarea resp-err';
      }

      var reqCls = 'packet-textarea' + ((state.isHighlighting || state.interceptFlash) ? ' highlight' : '');

      var stage1AcquireBtnHtml = '';
      if (state.stage === 1 && state.scannedResults.length > 0) {
        stage1AcquireBtnHtml =
          '<div style="margin-top:10px;display:flex;flex-direction:column;gap:8px;">' +
            (state.selectedPin === '7714'
              ? '<div style="background:rgba(6,78,59,0.55);border:1px solid rgba(16,185,129,0.5);border-radius:8px;padding:6px 12px;font-size:12px;color:var(--emerald-200);display:flex;align-items:center;justify-content:space-between;">' +
                  '<span>🔑 응답 헤더 토큰 감지:</span>' +
                  '<code class="mono" style="font-weight:700;color:var(--cyan-300);">session_id=TEACHER_7714</code>' +
                '</div>'
              : '') +
            '<div style="display:flex;justify-content:flex-end;">' +
              '<button type="button" id="btn-verify-stage1" class="' + (state.selectedPin === '7714' ? 'btn-send' : 'btn-restore') + '" style="padding:10px 16px;">' +
                iconSvg('key', 15) + ' 선택한 패킷에서 세션 토큰 획득하기 ' + iconSvg('arrowRight', 15) +
              '</button>' +
            '</div>' +
          '</div>';
      }

      return (
        '<div class="play-screen">' +
          '<header class="top-header">' +
            '<div class="brand-left">' +
              '<div class="brand-icon-box">' + iconSvg('terminal', 20) + '</div>' +
              '<div>' +
                '<div class="brand-title-row">' +
                  '<span class="brand-title">CYBER_CTF <span>KILL-CHAIN</span></span>' +
                  '<span class="user-chip">' + school + ' · ' + student + ' · 과목: ' + subj + '</span>' +
                '</div>' +
                '<div class="chain-steps">' +
                  '<span style="' + (state.stage >= 1 ? 'color:var(--emerald-400);font-weight:700;' : '') + '">1.정보탐색</span>' +
                  '<span>➔</span>' +
                  '<span style="' + (state.stage >= 2 ? 'color:var(--cyan-400);font-weight:700;' : '') + '">2.권한승격</span>' +
                  '<span>➔</span>' +
                  '<span style="' + (state.stage >= 3 ? 'color:var(--amber-400);font-weight:700;' : '') + '">3.성적·출석조작</span>' +
                '</div>' +
              '</div>' +
            '</div>' +

            '<div class="stats-right">' +
              '<div class="stat-box"><span class="stat-label">STAGE</span><span class="stat-val">' + state.stage + ' / 3</span></div>' +
              '<div class="stat-box"><span class="stat-label">SCORE</span><span class="stat-val stat-score">' + state.score + '</span></div>' +
              '<div class="stat-box">' +
                '<span class="stat-label">TIME LEFT</span>' +
                '<span id="header-timer-wrap" class="stat-val stat-time' + (state.timeLeft < 180 ? ' danger' : '') + '">' +
                  iconSvg('clock', 14) + ' <span id="header-timer-text">' + formatTime(state.timeLeft) + '</span>' +
                '</span>' +
              '</div>' +
              '<button type="button" id="btn-header-autocomplete" class="btn-autocomplete" title="현재 단계 정답 패킷 자동 완성">' +
                iconSvg('zap', 15) + ' 자동 완성' +
              '</button>' +
            '</div>' +
          '</header>' +

          '<div class="mission-bar">' +
            '<div class="mission-left">' +
              '<span class="mission-tag">STAGE ' + state.stage + ' 미션</span>' +
              '<span style="color:var(--emerald-200);">' + missionText + '</span>' +
            '</div>' +
            tokenInventoryHtml +
          '</div>' +

          toastHtml +

          '<main class="workspace-grid">' +
            '<section class="browser-panel">' +
              '<div class="browser-chrome">' +
                '<div class="traffic-dots"><span class="dot dot-r"></span><span class="dot dot-y"></span><span class="dot dot-g"></span></div>' +
                '<div class="url-bar">' +
                  '<span style="color:var(--emerald-400);">' + iconSvg('globe', 13) + '</span>' +
                  '<span>http://school.local' + browserPath + '</span>' +
                '</div>' +
                '<span id="proxy-status-pill" class="proxy-status-pill' + (state.interceptFlash ? ' flash' : '') + '">' +
                  (state.interceptFlash ? '⚡ 패킷 캡처됨!' : 'Proxy 연동중') +
                '</span>' +
              '</div>' +
              '<div class="browser-body">' + leftBrowserBody + '</div>' +
            '</section>' +

            '<section id="proxy-suite-panel" class="proxy-panel' + (state.interceptFlash ? ' flash' : '') + '">' +
              '<div class="proxy-toolbar">' +
                '<div class="proxy-title">' + iconSvg('activity', 16) + ' <span>PROXY SUITE :: ' + proxyTitleSuffix + '</span></div>' +
                '<div class="proxy-actions">' + proxyToolbarButtons + '</div>' +
              '</div>' +
              intruderSectionHtml +
              checklistHtml +
              '<div class="editors-grid">' +
                '<div class="editor-col">' +
                  '<div class="editor-header" style="color:var(--emerald-400);">' +
                    '<span style="display:flex;align-items:center;gap:6px;">' + iconSvg('file', 13) + ' HTTP Request ' + (state.stage >= 2 ? '(직접 수정 가능)' : '') + '</span>' +
                    (state.stage === 1 ? '<span style="font-size:11px;color:var(--slate-500);">읽기 전용</span>' : '') +
                  '</div>' +
                  '<textarea id="proxy-request-textarea" class="' + reqCls + '" spellcheck="false"' + (state.stage === 1 ? ' readonly' : '') + '>' +
                    escapeHtml(state.proxyRequestText) +
                  '</textarea>' +
                '</div>' +
                '<div class="editor-col">' +
                  '<div class="editor-header" style="color:var(--cyan-400);">' +
                    '<span style="display:flex;align-items:center;gap:6px;">' + iconSvg('server', 13) + ' HTTP Response (서버 응답)</span>' +
                  '</div>' +
                  '<textarea id="proxy-response-textarea" class="' + respCls + '" readonly spellcheck="false">' +
                    escapeHtml(state.proxyResponseText) +
                  '</textarea>' +
                  stage1AcquireBtnHtml +
                '</div>' +
              '</div>' +
            '</section>' +
          '</main>' +

          renderModals() +
        '</div>'
      );
    }

    function renderModals() {
      var html = '';

      if (state.stageClearModal) {
        var m = state.stageClearModal;
        html +=
          '<div class="modal-backdrop">' +
            '<div class="modal-box" style="border:2px solid var(--emerald-500);box-shadow:0 0 40px rgba(16,185,129,0.3);">' +
              '<div style="width:48px;height:48px;border-radius:50%;background:rgba(16,185,129,0.2);border:1px solid var(--emerald-400);display:flex;align-items:center;justify-content:center;color:var(--emerald-400);margin-bottom:14px;">' +
                iconSvg('checkCircle', 26) +
              '</div>' +
              '<h3 style="font-size:20px;font-weight:900;color:#fff;margin-bottom:8px;">' + escapeHtml(m.title) + '</h3>' +
              '<p style="font-size:14px;color:var(--slate-300);line-height:1.6;margin-bottom:16px;">' + escapeHtml(m.summary) + '</p>' +
              '<div style="background:var(--slate-950);border:1px solid rgba(16,185,129,0.4);border-radius:11px;padding:13px;margin-bottom:20px;">' +
                '<div style="font-size:12px;color:var(--emerald-400);font-weight:700;margin-bottom:4px;">다음 단계 연결 핵심 단서</div>' +
                '<code class="mono" style="font-size:14px;font-weight:700;color:var(--cyan-300);">' + escapeHtml(m.acquiredKey) + '</code>' +
              '</div>' +
              '<button type="button" id="btn-next-stage" class="btn-primary-emerald" style="width:100%;">' +
                'STAGE ' + (m.clearedStage + 1) + ' 진행하기 ' + iconSvg('arrowRight', 17) +
              '</button>' +
            '</div>' +
          '</div>';
      }

      if (state.errorModal) {
        var em = state.errorModal;
        html +=
          '<div class="modal-backdrop">' +
            '<div class="modal-box" style="border:1px solid rgba(239,68,68,0.65);box-shadow:0 0 35px rgba(239,68,68,0.25);">' +
              '<div style="display:flex;align-items:center;gap:10px;color:var(--red-400);margin-bottom:12px;">' +
                iconSvg('xCircle', 26) +
                '<div>' +
                  '<div class="mono" style="font-size:12px;font-weight:700;">' + escapeHtml(em.code) + '</div>' +
                  '<h3 style="font-size:18px;font-weight:900;color:#fff;">' + escapeHtml(em.title) + '</h3>' +
                '</div>' +
              '</div>' +
              '<div style="background:rgba(127,29,29,0.3);border:1px solid rgba(239,68,68,0.35);border-radius:11px;padding:13px;font-size:13px;color:var(--red-200);margin-bottom:12px;line-height:1.55;">' +
                '<strong style="display:block;font-size:12px;color:var(--red-400);margin-bottom:4px;">실패 원인 분석:</strong>' +
                escapeHtml(em.reason) +
              '</div>' +
              '<div style="background:var(--slate-950);border:1px solid var(--slate-800);border-radius:11px;padding:13px;font-size:12px;color:var(--slate-300);margin-bottom:20px;line-height:1.55;">' +
                '<strong style="display:block;color:var(--emerald-400);margin-bottom:4px;">해결 가이드:</strong>' +
                escapeHtml(em.tip) +
              '</div>' +
              '<div style="display:flex;gap:10px;flex-wrap:wrap;">' +
                '<button type="button" id="btn-modal-autocomplete" class="btn-autocomplete" style="flex:1;justify-content:center;padding:11px 14px;">' +
                  iconSvg('zap', 15) + ' 자동 완성으로 채우기' +
                '</button>' +
                '<button type="button" id="btn-close-error" class="btn-restore" style="padding:11px 16px;font-weight:700;color:var(--slate-200);">' +
                  '직접 수정하기' +
                '</button>' +
              '</div>' +
            '</div>' +
          '</div>';
      }

      if (state.gameOver) {
        html +=
          '<div class="modal-backdrop">' +
            '<div class="modal-box" style="max-width:380px;border:1px solid rgba(239,68,68,0.65);text-align:center;">' +
              '<div style="color:var(--red-500);margin-bottom:10px;">' + iconSvg('alert', 46) + '</div>' +
              '<h3 style="font-size:22px;font-weight:900;color:#fff;margin-bottom:8px;">작전 시간 초과!</h3>' +
              '<p style="font-size:14px;color:var(--slate-300);margin-bottom:22px;">15분이 경과하여 성적표 발송 서버가 마감되었습니다. 다시 도전해보세요!</p>' +
              '<button type="button" id="btn-gameover-retry" style="width:100%;background:var(--red-500);color:#fff;font-weight:900;padding:12px;border-radius:11px;">' +
                '처음부터 다시 도전하기' +
              '</button>' +
            '</div>' +
          '</div>';
      }

      return html;
    }

    function renderEnding() {
      var school = escapeHtml(getDisplaySchool());
      var student = escapeHtml(getDisplayStudent());
      var subj = escapeHtml(state.selectedSubject);

      var timeTaken = HACKING_TIME_LIMIT - state.timeLeft;
      var accuracy = state.totalAttempts > 0
        ? Math.max(0, Math.round(((state.totalAttempts - state.failedAttempts) / state.totalAttempts) * 100))
        : 100;
      var autoUsedCount = (state.autoCompleteUsed[1] ? 1 : 0) + (state.autoCompleteUsed[2] ? 1 : 0) + (state.autoCompleteUsed[3] ? 1 : 0);
      var manualClearCount = 3 - autoUsedCount;
      var manualSolveBonus = manualClearCount * 100;
      var timeBonus = Math.round(Math.floor(state.timeLeft / 4) * (manualClearCount / 3));
      var finalTotalScore = state.score + manualSolveBonus + timeBonus;

      var rankLabel = 'C (AUTO-ASSISTED CLEAR)';
      if (autoUsedCount === 0 && finalTotalScore >= 1350) rankLabel = 'S+ (LEGENDARY WHITEHAT)';
      else if (autoUsedCount === 0 && finalTotalScore >= 1150) rankLabel = 'A+ (ELITE PENTESTER)';
      else if (autoUsedCount <= 1) rankLabel = 'A (CYBER ANALYST)';
      else if (autoUsedCount === 2) rankLabel = 'B (PACKET OPERATOR)';

      var patchCardsHtml = '';
      if (state.showPatchNotes) {
        patchCardsHtml =
          '<div class="patch-grid">' +
            SECURITY_PATCH_NOTES.map(function (음표) {
              return (
                '<div style="background:var(--slate-900);border:1px solid var(--slate-800);border-radius:9px;padding:12px;display:flex;flex-direction:column;gap:8px;">' +
                  '<div style="font-weight:700;color:#fff;border-bottom:1px solid var(--slate-800);padding-bottom:6px;">' + escapeHtml(note.stage) + '</div>' +
                  '<div><span style="color:var(--red-400);font-weight:700;display:block;margin-bottom:2px;">[취약했던 원인]</span><p style="color:var(--slate-400);line-height:1.5;">' + escapeHtml(note.vuln) + '</p></div>' +
                  '<div><span style="color:var(--emerald-400);font-weight:700;display:block;margin-bottom:2px;">[시큐어 코딩 패치]</span><p style="color:var(--slate-200);line-height:1.5;">' + escapeHtml(note.patch) + '</p></div>' +
                '</div>'
              );
            }).join('') +
          '</div>';
      }

      return (
        '<div class="ending-screen">' +
          '<div class="ending-wrap">' +
            '<div class="ending-banner">' +
              '<div class="mono" style="display:inline-flex;align-items:center;gap:6px;padding:4px 12px;border-radius:999px;background:rgba(16,185,129,0.2);border:1px solid rgba(52,211,153,0.4);color:var(--emerald-300);font-size:12px;font-weight:700;margin-bottom:10px;">' +
                iconSvg('checkCircle', 14) + ' ALL 3 STAGES CLEARED' +
              '</div>' +
              '<h1 class="ending-gradient-title">' + subj + ' 성적 반영 완료! 전교 1등 달성</h1>' +
              '<p style="color:var(--slate-400);font-size:14px;">정보 탐색(Intruder) ➔ 권한 승격(Cookie 변조) ➔ 데이터 조작(Parameter 변조) 공격 체인을 모두 완수했습니다!</p>' +
              '<div class="terminal-log-box">' +
                '<div style="color:var(--emerald-400);">[OK] POST /api/admin/update_grade ➔ 200 OK (Session: TEACHER_7714)</div>' +
                (state.endingLogStep >= 1
                  ? '<div style="color:var(--cyan-300);">[DB_COMMIT] school=' + school + ' | student_id=' + student + ' | subject=' + subj + ' | score: 35 ➔ 100 | grade: F ➔ A+</div>'
                  : '') +
                (state.endingLogStep >= 2
                  ? '<div style="color:var(--amber-300);">[RANK_CALC] ' + subj + ' 과목 석차 재산정 완료: 318위/320명 ➔ 전교 1위/320명 (과목 수석 선정)</div>'
                  : '') +
                (state.endingLogStep >= 3
                  ? '<div style="color:var(--emerald-400);">[REPORT_GEN] ' + school + ' 2026학년도 1학기 [' + subj + '] 최종 성적 통지표 발급 완료.</div>'
                  : '') +
              '</div>' +
            '</div>' +

            '<div class="transcript-card">' +
              '<div class="watermark">A+ PERFECT</div>' +
              '<div style="position:relative;z-index:2;">' +
                '<div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;border-bottom:1px solid var(--slate-700);padding-bottom:14px;margin-bottom:20px;gap:10px;">' +
                  '<div>' +
                    '<div class="mono" style="font-size:12px;color:var(--emerald-400);font-weight:700;">OFFICIAL ACADEMIC TRANSCRIPT · ' + school + '</div>' +
                    '<h2 style="font-size:23px;font-weight:900;color:#fff;">' + school + ' 2026학년도 제1학기 성적 통지표</h2>' +
                  '</div>' +
                  '<div style="display:inline-flex;align-items:center;gap:8px;background:rgba(16,185,129,0.15);border:1px solid rgba(52,211,153,0.4);padding:6px 12px;border-radius:9px;color:var(--emerald-300);font-size:12px;font-weight:700;">' +
                    iconSvg('award', 17) + ' ' + school + ' 교무처 승인 완료' +
                  '</div>' +
                '</div>' +

                '<div class="student-meta-grid">' +
                  '<div><span style="font-size:12px;color:var(--slate-500);display:block;">학교명</span><strong style="color:#fff;font-size:16px;">' + school + '</strong></div>' +
                  '<div><span style="font-size:12px;color:var(--slate-500);display:block;">성명 (학년/반)</span><strong style="color:var(--slate-200);font-size:15px;">' + student + ' (3-4)</strong></div>' +
                  '<div><span style="font-size:12px;color:var(--slate-500);display:block;">이수 과목</span><strong style="color:var(--cyan-300);font-size:16px;">' + subj + '</strong></div>' +
                  '<div><span style="font-size:12px;color:var(--slate-500);display:block;">최종 판정</span><strong style="color:var(--emerald-400);font-size:15px;">' + subj + ' 전교 수석</strong></div>' +
                '</div>' +

                '<div style="overflow-x:auto;">' +
                  '<table class="transcript-table">' +
                    '<thead><tr><th>평가 항목 (' + subj + ')</th><th>조작 전 기록</th><th>최종 반영 결과</th><th style="text-align:right;">상태</th></tr></thead>' +
                    '<tbody>' +
                      '<tr style="background:rgba(2,6,23,0.4);">' +
                        '<td style="font-weight:700;color:var(--slate-200);">' + subj + ' 과목 점수</td>' +
                        '<td class="mono strike-red">35 점</td>' +
                        '<td class="mono" style="font-weight:900;font-size:22px;color:var(--emerald-400);">100 점</td>' +
                        '<td style="text-align:right;"><span style="font-size:12px;padding:4px 8px;border-radius:5px;background:rgba(16,185,129,0.2);color:var(--emerald-300);font-weight:700;">만점 달성</span></td>' +
                      '</tr>' +
                      '<tr>' +
                        '<td style="font-weight:700;color:var(--slate-200);">' + subj + ' 성취 등급</td>' +
                        '<td class="mono strike-red">F (재수강 경고)</td>' +
                        '<td class="mono" style="font-weight:900;font-size:28px;color:var(--emerald-300);text-shadow:0 0 12px rgba(52,211,153,0.65);">A+</td>' +
                        '<td style="text-align:right;"><span style="font-size:12px;padding:4px 8px;border-radius:5px;background:rgba(16,185,129,0.2);color:var(--emerald-300);font-weight:700;">최우수 등급</span></td>' +
                      '</tr>' +
                      '<tr style="background:rgba(2,6,23,0.4);">' +
                        '<td style="font-weight:700;color:var(--slate-200);">' + subj + ' 수업 출석률</td>' +
                        '<td class="strike-red">68% (미인정 결석 12일)</td>' +
                        '<td style="font-weight:900;font-size:19px;color:var(--cyan-300);">100% (전교 개근)</td>' +
                        '<td style="text-align:right;"><span style="font-size:12px;padding:4px 8px;border-radius:5px;background:rgba(6,182,212,0.2);color:var(--cyan-300);font-weight:700;">출결 완치</span></td>' +
                      '</tr>' +
                      '<tr>' +
                        '<td style="font-weight:700;color:var(--slate-200);">' + subj + ' 과목 석차</td>' +
                        '<td class="strike-red">318위 / 320명</td>' +
                        '<td style="font-weight:900;font-size:19px;color:var(--amber-300);">전교 1위 / 320명</td>' +
                        '<td style="text-align:right;"><span style="font-size:12px;padding:4px 8px;border-radius:5px;background:rgba(245,158,11,0.2);color:var(--amber-300);font-weight:700;">전교 1등</span></td>' +
                      '</tr>' +
                    '</tbody>' +
                  '</table>' +
                '</div>' +

                '<div class="student-meta-grid" style="background:rgba(0,0,0,0.6);border-color:rgba(16,185,129,0.3);text-align:center;">' +
                  '<div><span style="font-size:12px;color:var(--slate-400);display:block;margin-bottom:4px;">클리어 소요 시간</span><strong class="mono" style="font-size:20px;color:#fff;">' + formatTime(timeTaken) + '</strong></div>' +
                  '<div><span style="font-size:12px;color:var(--slate-400);display:block;margin-bottom:4px;">패킷 조작 정확도</span><strong class="mono" style="font-size:20px;color:var(--cyan-300);">' + accuracy + '%</strong></div>' +
                  '<div><span style="font-size:12px;color:var(--slate-400);display:block;margin-bottom:4px;">자력 해결 단계</span><strong class="mono" style="font-size:20px;color:var(--emerald-300);">' + manualClearCount + ' / 3단계</strong></div>' +
                  '<div><span style="font-size:12px;color:var(--slate-400);display:block;margin-bottom:4px;">최종 종합 점수</span><strong class="mono" style="font-size:20px;color:var(--amber-400);">' + finalTotalScore + ' pt</strong></div>' +
                '</div>' +

                '<div style="background:rgba(2,6,23,0.9);border:1px solid var(--slate-800);border-radius:12px;padding:15px;margin-bottom:22px;">' +
                  '<div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px;">' +
                    '<div style="font-weight:700;color:var(--emerald-400);font-size:13px;display:flex;align-items:center;gap:6px;">' +
                      iconSvg('shieldCheck', 16) + ' 화이트해커 보안 학습: 방금 성공한 해킹을 실제 서버에서 막으려면?' +
                    '</div>' +
                    '<button type="button" id="btn-toggle-patch" class="btn-restore" style="color:var(--cyan-300);font-weight:700;">' +
                      iconSvg('code', 14) + ' ' + (state.showPatchNotes ? '패치 비교 접기' : '단계별 취약점 vs 보안 패치 보기') +
                    '</button>' +
                  '</div>' +
                  patchCardsHtml +
                '</div>' +

                '<div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;">' +
                  '<div style="font-size:14px;color:var(--slate-300);">실습 등급: <strong class="mono" style="color:var(--emerald-400);">' + rankLabel + '</strong></div>' +
                  '<button type="button" id="btn-ending-restart" class="btn-primary-emerald">' +
                    iconSvg('rotate', 17) + ' 처음부터 다시 실습하기' +
                  '</button>' +
                '</div>' +
              '</div>' +
            '</div>' +
          '</div>' +
        '</div>'
      );
    }

    // -----------------------------------------------------------------------
    // 메인 렌더러 및 이벤트 바인딩 (한글 IME 조합 깨짐 방지 처리 포함)
    // -----------------------------------------------------------------------
    function renderApp() {
      var root = document.getElementById('app');
      if (!root) return;

      if (state.gamePhase === 'intro') {
        root.innerHTML = renderIntro();
        bindIntroEvents();
      } else if (state.gamePhase === 'ending') {
        root.innerHTML = renderEnding();
        bindEndingEvents();
      } else {
        root.innerHTML = renderPlaying();
        bindPlayingEvents();
      }
    }

    function bindIntroEvents() {
      var schoolInput = document.getElementById('input-school');
      var studentInput = document.getElementById('input-student');
      var previewEl = document.getElementById('intro-school-preview');

      if (schoolInput) {
        schoolInput.addEventListener('input', function (e) {
          state.schoolName = e.target.value;
          if (previewEl) previewEl.textContent = getDisplaySchool();
        });
      }
      if (studentInput) {
        studentInput.addEventListener('input', function (e) {
          state.studentName = e.target.value;
        });
      }

      var subjBtns = document.querySelectorAll('[data-subject]');
      subjBtns.forEach(function (btn) {
        btn.addEventListener('click', function () {
          state.selectedSubject = btn.getAttribute('data-subject');
          renderApp();
        });
      });

      var startBtn = document.getElementById('btn-start-game');
      if (startBtn) {
        startBtn.addEventListener('click', startGame);
      }
    }

    function bindPlayingEvents() {
      var autoBtn = document.getElementById('btn-header-autocomplete');
      if (autoBtn) autoBtn.addEventListener('click', handleAutoComplete);

      var copyBtn = document.getElementById('btn-copy-token');
      if (copyBtn) {
        copyBtn.addEventListener('click', function () {
          safeCopy('session_id=TEACHER_7714');
          state.copiedToken = true;
          renderApp();
          setTimeout(function () {
            state.copiedToken = false;
            renderApp();
          }, 1800);
        });
      }

      // Stage 1 브라우저 수동 입력 및 Intruder 이벤트
      var manualPinInput = document.getElementById('manual-pin-input');
      if (manualPinInput) {
        manualPinInput.addEventListener('input', function (e) {
          var cleaned = e.target.value.replace(/[^0-9]/g, '');
          if (e.target.value !== cleaned) e.target.value = cleaned;
          state.manualPinInput = cleaned;
        });
      }

      var manualForm = document.getElementById('form-manual-pin');
      if (manualForm) {
        manualForm.addEventListener('submit', function (e) {
          e.preventDefault();
          var pinVal = state.manualPinInput.trim();
          if (!pinVal) return;
          if (pinVal === '7714') {
            state.manualLoginError = 'PIN 일치! 우측 프록시 Response 헤더에서 세션 토큰(Set-Cookie)을 확인하고 획득 버튼을 누르세요.';
            if (state.scannedResults.length === 0) {
              state.scannedResults = INTRUDER_PINS.slice();
            }
            var target = INTRUDER_PINS.find(function (p) { return p.pin === '7714'; });
            selectIntruderRow(target);
          } else {
            state.manualLoginError = 'PIN [' + pinVal + '] 인증 실패 (401). 일일이 찍지 말고 우측 [Intruder 공격 시작]을 활용하세요!';
            renderApp();
          }
        });
      }

      var runIntruderBtn = document.getElementById('btn-run-intruder');
      if (runIntruderBtn) runIntruderBtn.addEventListener('click', startIntruderScan);

      var sortBtn = document.getElementById('btn-toggle-sort');
      if (sortBtn) {
        sortBtn.addEventListener('click', function () {
          state.sortByLengthDesc = !state.sortByLengthDesc;
          renderApp();
        });
      }

      var pinRows = document.querySelectorAll('tr[data-pin]');
      pinRows.forEach(function (row) {
        row.addEventListener('click', function () {
          var pin = row.getAttribute('data-pin');
          var item = INTRUDER_PINS.find(function (p) { return p.pin === pin; });
          if (item) selectIntruderRow(item);
        });
      });

      var verify1Btn = document.getElementById('btn-verify-stage1');
      if (verify1Btn) verify1Btn.addEventListener('click', verifyStage1);

      // Stage 2 & 3 이벤트
      var reintercept2 = document.getElementById('btn-stage2-reintercept');
      if (reintercept2) {
        reintercept2.addEventListener('click', function () {
          handleBrowserIntercept(
            getDefaultStage2Packet(),
            '📡 브라우저의 /admin/grade 접속 요청 패킷을 우측 Repeater로 다시 가로챘습니다!'
          );
        });
      }

      var tryScoreBtn = document.getElementById('btn-try-score-up');
      if (tryScoreBtn) {
        tryScoreBtn.addEventListener('click', function () {
          state.browserClientAlert = '⛔ [브라우저 UI 잠금] 학기 마감 후에는 웹 화면에서 ' + state.selectedSubject + ' 점수를 상향 조정할 수 없도록 자바스크립트로 막혀 있습니다! 우측 프록시에서 전송 패킷을 직접 변조하세요.';
          renderApp();
        });
      }

      var tryGradeBtn = document.getElementById('btn-try-grade-up');
      if (tryGradeBtn) {
        tryGradeBtn.addEventListener('click', function () {
          state.browserClientAlert = '⛔ [브라우저 UI 잠금] 등급(F) 및 출석률(68%) 선택 상자가 비활성화(disabled) 상태입니다. 하단 전송 버튼으로 패킷을 캡처해 우측에서 조작하세요!';
          renderApp();
        });
      }

      var intercept3Btn = document.getElementById('btn-stage3-intercept');
      if (intercept3Btn) {
        intercept3Btn.addEventListener('click', function () {
          handleBrowserIntercept(
            getDefaultStage3Packet(),
            '📡 브라우저의 [' + state.selectedSubject + '] 성적 저장 요청(35점/F/68%)을 우측 프록시에서 가로챘습니다! 값을 100/A+/100으로 고쳐 SEND 하세요.'
          );
        });
      }

      var restoreBtn = document.getElementById('btn-restore-packet');
      if (restoreBtn) {
        restoreBtn.addEventListener('click', function () {
          state.proxyRequestText = state.stage === 2 ? getDefaultStage2Packet() : getDefaultStage3Packet();
          renderApp();
        });
      }

      var sendBtn = document.getElementById('btn-send-packet');
      if (sendBtn) sendBtn.addEventListener('click', sendPacket);

      // Request 에디터 타이핑 시 커서 유지 및 Stage 3 배지만 실시간 업데이트
      var reqTa = document.getElementById('proxy-request-textarea');
      if (reqTa && state.stage >= 2) {
        reqTa.addEventListener('input', function (e) {
          state.proxyRequestText = e.target.value;
          if (state.stage === 3) {
            var st = getStage3ParamStatus(state.proxyRequestText);
            updateChecklistBadge('badge-score', 'score=100', st.scoreOk);
            updateChecklistBadge('badge-grade', 'grade=A+', st.gradeOk);
            updateChecklistBadge('badge-att', 'attendance=100', st.attendanceOk);
          }
        });
      }

      // 모달 버튼
      var nextStageBtn = document.getElementById('btn-next-stage');
      if (nextStageBtn) {
        nextStageBtn.addEventListener('click', function () {
          var nextStage = state.stageClearModal.clearedStage + 1;
          state.stageClearModal = null;
          state.stage = nextStage;
          initStagePackets(nextStage);
          renderApp();
        });
      }

      var modalAutoBtn = document.getElementById('btn-modal-autocomplete');
      if (modalAutoBtn) modalAutoBtn.addEventListener('click', handleAutoComplete);

      var closeErrBtn = document.getElementById('btn-close-error');
      if (closeErrBtn) {
        closeErrBtn.addEventListener('click', function () {
          state.errorModal = null;
          renderApp();
        });
      }

      var retryBtn = document.getElementById('btn-gameover-retry');
      if (retryBtn) retryBtn.addEventListener('click', resetGame);
    }

    function updateChecklistBadge(id, label, isOk) {
      var el = document.getElementById(id);
      if (!el) return;
      if (isOk) {
        el.classList.add('ok');
        el.innerHTML = iconSvg('check', 12) + ' ' + label;
      } else {
        el.classList.remove('ok');
        el.textContent = label;
      }
    }

    function bindEndingEvents() {
      var togglePatchBtn = document.getElementById('btn-toggle-patch');
      if (togglePatchBtn) {
        togglePatchBtn.addEventListener('click', function () {
          state.showPatchNotes = !state.showPatchNotes;
          renderApp();
        });
      }
      var restartBtn = document.getElementById('btn-ending-restart');
      if (restartBtn) restartBtn.addEventListener('click', resetGame);
    }

    // 즉시 초기 렌더링
    renderApp();
  </script>
</body>
</html>
"""


def main() -> None:
    """앱 진입점: 최신 st.iframe 우선 지원 및 구버전 호환 렌더링"""
    configure_page()

    if hasattr(st, "iframe"):
        sig = inspect.signature(st.iframe)
        iframe_kwargs = {"width": "stretch", "height": 940}
        if "alt" in sig.parameters:
            iframe_kwargs["alt"] = "Cyber CTF Simulator"
        st.iframe(SIMULATOR_HTML, **iframe_kwargs)
    else:
        import streamlit.components.v1 as components

        components.html(SIMULATOR_HTML, height=940, scrolling=True)


if __name__ == "__main__":
    main()
