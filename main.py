"""
작전명: 성적표 발송 전 15분 — 고등학생 웹 보안 CTF 시뮬레이터 (Streamlit 배포용)
================================================================================
GitHub 저장소에 본 파일(main.py)과 requirements.txt를 업로드한 뒤
Streamlit Community Cloud(https://share.streamlit.io)에 연결하면
기존 React 시뮬레이터의 모든 인터랙션·타이머·애니메이션·성적표 UI가
100% 동일한 전체 화면 웹앱 링크로 배포됩니다.
"""

import streamlit as st
import streamlit.components.v1 as components


def configure_page() -> None:
    """Streamlit 기본 페이지 설정 및 전체 화면 몰입형 다크 테마 CSS 적용"""
    st.set_page_config(
        page_title="작전명: 성적표 발송 전 15분 | Cyber CTF",
        page_icon="🛡️",
        layout="wide",
        initial_sidebar_state="collapsed",
    )

    # Streamlit 기본 여백, 상단 툴바, 푸터를 숨기고 시뮬레이터가 화면 전체(100vh)를 채우도록 스타일 지정
    st.markdown(
        """
        <style>
            html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"], .stApp {
                background-color: #05080f !important;
                margin: 0 !important;
                padding: 0 !important;
            }
            header[data-testid="stHeader"] {
                background: transparent !important;
                height: 0px !important;
            }
            [data-testid="stToolbar"], #MainMenu, footer {
                display: none !important;
            }
            .block-container, [data-testid="stMainBlockContainer"] {
                padding: 0 !important;
                margin: 0 !important;
                max-width: 100% !important;
            }
            [data-testid="stVerticalBlock"] {
                gap: 0 !important;
            }
            .element-container, [data-testid="stCustomComponentV1"], [data-testid="stHtml"] {
                width: 100% !important;
                height: 100vh !important;
                height: 100dvh !important;
                margin: 0 !important;
                padding: 0 !important;
            }
            iframe {
                width: 100% !important;
                height: 100vh !important;
                height: 100dvh !important;
                border: none !important;
                display: block !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


# 원본 React 시뮬레이터(Cyber_CTF_Simulator) 전체 코드와 인라인 SVG 아이콘을 포함한 독립 실행형 HTML
SIMULATOR_HTML = r"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>작전명: 성적표 발송 전 15분 — Cyber CTF Simulator</title>

  <!-- 한글 및 고정폭 터미널 웹폰트 로드 -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link
    href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700;800&family=Noto+Sans+KR:wght@400;500;700;900&display=swap"
    rel="stylesheet"
  />

  <!-- Tailwind CSS CDN 및 폰트 토큰 설정 -->
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      theme: {
        extend: {
          fontFamily: {
            sans: ['"Noto Sans KR"', 'sans-serif'],
            mono: ['"JetBrains Mono"', '"Noto Sans KR"', 'monospace'],
          },
        },
      },
    };
  </script>

  <!-- React 18 & Babel Standalone CDN -->
  <script crossorigin src="https://cdnjs.cloudflare.com/ajax/libs/react/18.2.0/umd/react.production.min.js"></script>
  <script crossorigin src="https://cdnjs.cloudflare.com/ajax/libs/react-dom/18.2.0/umd/react-dom.production.min.js"></script>
  <script crossorigin src="https://cdnjs.cloudflare.com/ajax/libs/babel-standalone/7.23.9/babel.min.js"></script>

  <style>
    * {
      box-sizing: border-box;
    }
    html, body {
      margin: 0;
      padding: 0;
      background-color: #05080f;
      color: #f1f5f9;
      overflow-x: hidden;
      overflow-y: auto;
    }
    /* 다크 테마 커스텀 스크롤바 */
    ::-webkit-scrollbar {
      width: 8px;
      height: 8px;
    }
    ::-webkit-scrollbar-track {
      background: #090d16;
    }
    ::-webkit-scrollbar-thumb {
      background: #1e293b;
      border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover {
      background: #10b981;
    }
  </style>
</head>
<body>
  <!-- 초기 마운트 전 다크 로딩 화면 -->
  <div id="root">
    <div style="min-height:100vh;display:flex;align-items:center;justify-content:center;background:#05080f;color:#34d399;font-family:monospace;font-size:15px;">
      [CYBER_CTF LAB] 시뮬레이터 환경을 초기화하는 중...
    </div>
  </div>

  <script type="text/babel">
    const { useState, useEffect, useMemo } = React;

    // -------------------------------------------------------------------------
    // 외부 패키지 의존성 없이 100% 동작하는 Lucide 호환 SVG 아이콘 컴포넌트 정의
    // -------------------------------------------------------------------------
    const SvgBase = ({ size = 18, className = '', fill = 'none', children }) => (
      <svg
        width={size}
        height={size}
        viewBox="0 0 24 24"
        fill={fill}
        stroke="currentColor"
        strokeWidth="2"
        strokeLinecap="round"
        strokeLinejoin="round"
        className={className}
      >
        {children}
      </svg>
    );

    const Terminal = (props) => (
      <SvgBase {...props}>
        <polyline points="4 17 10 11 4 5" />
        <line x1="12" x2="20" y1="19" y2="19" />
      </SvgBase>
    );
    const ShieldAlert = (props) => (
      <SvgBase {...props}>
        <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" />
        <line x1="12" x2="12" y1="8" y2="12" />
        <line x1="12" x2="12.01" y1="16" y2="16" />
      </SvgBase>
    );
    const ShieldCheck = (props) => (
      <SvgBase {...props}>
        <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" />
        <path d="m9 12 2 2 4-4" />
      </SvgBase>
    );
    const CheckCircle2 = (props) => (
      <SvgBase {...props}>
        <circle cx="12" cy="12" r="10" />
        <path d="m9 12 2 2 4-4" />
      </SvgBase>
    );
    const XCircle = (props) => (
      <SvgBase {...props}>
        <circle cx="12" cy="12" r="10" />
        <path d="m15 9-6 6" />
        <path d="m9 9 6 6" />
      </SvgBase>
    );
    const Server = (props) => (
      <SvgBase {...props}>
        <rect width="20" height="8" x="2" y="2" rx="2" ry="2" />
        <rect width="20" height="8" x="2" y="14" rx="2" ry="2" />
        <line x1="6" x2="6.01" y1="6" y2="6" />
        <line x1="6" x2="6.01" y1="18" y2="18" />
      </SvgBase>
    );
    const KeyRound = (props) => (
      <SvgBase {...props}>
        <path d="M2 18v3c0 .6.4 1 1 1h4v-3h3v-3h2l1.4-1.4a6.5 6.5 0 1 0-4-4Z" />
        <circle cx="16.5" cy="7.5" r=".5" fill="currentColor" />
      </SvgBase>
    );
    const Activity = (props) => (
      <SvgBase {...props}>
        <polyline points="22 12 18 12 15 21 9 3 6 12 2 12" />
      </SvgBase>
    );
    const AlertTriangle = (props) => (
      <SvgBase {...props}>
        <path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z" />
        <line x1="12" x2="12" y1="9" y2="13" />
        <line x1="12" x2="12.01" y1="17" y2="17" />
      </SvgBase>
    );
    const FileText = (props) => (
      <SvgBase {...props}>
        <path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z" />
        <polyline points="14 2 14 8 20 8" />
        <line x1="16" x2="8" y1="13" y2="13" />
        <line x1="16" x2="8" y1="17" y2="17" />
        <line x1="10" x2="8" y1="9" y2="9" />
      </SvgBase>
    );
    const Zap = (props) => (
      <SvgBase {...props}>
        <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2" />
      </SvgBase>
    );
    const Send = (props) => (
      <SvgBase {...props}>
        <line x1="22" x2="11" y1="2" y2="13" />
        <polygon points="22 2 15 22 11 13 2 9 22 2" />
      </SvgBase>
    );
    const Play = (props) => (
      <SvgBase {...props}>
        <polygon points="5 3 19 12 5 21 5 3" />
      </SvgBase>
    );
    const RotateCcw = (props) => (
      <SvgBase {...props}>
        <path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8" />
        <path d="M3 3v5h5" />
      </SvgBase>
    );
    const RefreshCw = (props) => (
      <SvgBase {...props}>
        <path d="M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8" />
        <path d="M21 3v5h-5" />
        <path d="M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16" />
        <path d="M8 16H3v5" />
      </SvgBase>
    );
    const Search = (props) => (
      <SvgBase {...props}>
        <circle cx="11" cy="11" r="8" />
        <line x1="21" x2="16.65" y1="21" y2="16.65" />
      </SvgBase>
    );
    const Code = (props) => (
      <SvgBase {...props}>
        <polyline points="16 18 22 12 16 6" />
        <polyline points="8 6 2 12 8 18" />
      </SvgBase>
    );
    const Lock = (props) => (
      <SvgBase {...props}>
        <rect width="18" height="11" x="3" y="11" rx="2" ry="2" />
        <path d="M7 11V7a5 5 0 0 1 10 0v4" />
      </SvgBase>
    );
    const Unlock = (props) => (
      <SvgBase {...props}>
        <rect width="18" height="11" x="3" y="11" rx="2" ry="2" />
        <path d="M7 11V7a5 5 0 0 1 9.9-1" />
      </SvgBase>
    );
    const Award = (props) => (
      <SvgBase {...props}>
        <circle cx="12" cy="8" r="6" />
        <path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11" />
      </SvgBase>
    );
    const Clock = (props) => (
      <SvgBase {...props}>
        <circle cx="12" cy="12" r="10" />
        <polyline points="12 6 12 12 16 14" />
      </SvgBase>
    );
    const Target = (props) => (
      <SvgBase {...props}>
        <circle cx="12" cy="12" r="10" />
        <circle cx="12" cy="12" r="6" />
        <circle cx="12" cy="12" r="2" />
      </SvgBase>
    );
    const Copy = (props) => (
      <SvgBase {...props}>
        <rect width="14" height="14" x="8" y="8" rx="2" ry="2" />
        <path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2" />
      </SvgBase>
    );
    const Check = (props) => (
      <SvgBase {...props}>
        <polyline points="20 6 9 17 4 12" />
      </SvgBase>
    );
    const ArrowRight = (props) => (
      <SvgBase {...props}>
        <line x1="5" x2="19" y1="12" y2="12" />
        <polyline points="12 5 19 12 12 19" />
      </SvgBase>
    );
    const User = (props) => (
      <SvgBase {...props}>
        <path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2" />
        <circle cx="12" cy="7" r="4" />
      </SvgBase>
    );
    const Globe = (props) => (
      <SvgBase {...props}>
        <circle cx="12" cy="12" r="10" />
        <line x1="2" x2="22" y1="12" y2="12" />
        <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z" />
      </SvgBase>
    );
    const Building2 = (props) => (
      <SvgBase {...props}>
        <path d="M6 22V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v18Z" />
        <path d="M6 12H4a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h2" />
        <path d="M18 9h2a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-2" />
        <path d="M10 6h4" />
        <path d="M10 10h4" />
        <path d="M10 14h4" />
        <path d="M10 18h4" />
      </SvgBase>
    );
    const BookOpen = (props) => (
      <SvgBase {...props}>
        <path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z" />
        <path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z" />
      </SvgBase>
    );

    // -------------------------------------------------------------------------
    // 시뮬레이터 상수 및 패킷 파서 (원본 App.jsx 100% 동일 로직)
    // -------------------------------------------------------------------------

    // 총 제한 시간: 15분 (900초)
    const HACKING_TIME_LIMIT = 15 * 60;

    // 선택 가능한 과목 목록
    const SUBJECT_OPTIONS = ['수학', '국어', '영어', '정보', '과학', '사회', '한국사'];

    // 1단계 Intruder 무차별 대입용 PIN 목록 생성 (7701 ~ 7730, 정답: 7714)
    const INTRUDER_PINS = Array.from({ length: 30 }, (_, idx) => {
      const pin = (7701 + idx).toString();
      const isCorrect = pin === '7714';
      return {
        pin,
        status: isCorrect ? 200 : 401,
        length: isCorrect ? 384 : 54,
        timeMs: isCorrect ? 29 : 11 + ((idx * 7) % 9),
        isCorrect
      };
    });

    // HTTP 원문 패킷 파서 (끝부분 공백/엔터 입력 실수 허용 및 헤더-바디 빈 줄 구조 검증)
    const parseHttpPacket = (rawText) => {
      const normalized = (rawText || '').replace(/\r\n/g, '\n').trim();
      const lines = normalized.split('\n');
      const requestLine = (lines[0] || '').trim();
      const emptyLineIdx = lines.findIndex((line, idx) => idx > 0 && line.trim() === '');

      const headerLines = emptyLineIdx !== -1 ? lines.slice(1, emptyLineIdx) : lines.slice(1);
      const bodyLines = emptyLineIdx !== -1 ? lines.slice(emptyLineIdx + 1) : [];
      const bodyText = bodyLines.map((l) => l.trim()).filter(Boolean).join('&');

      const accidentalInlineBody =
        emptyLineIdx === -1
          ? lines.slice(1).find((l) => l.includes('student_id=') || l.includes('score=')) || ''
          : '';

      return {
        requestLine,
        headerLines,
        bodyText,
        missingBlankLine: emptyLineIdx === -1 && Boolean(accidentalInlineBody),
        effectiveBody: bodyText || accidentalInlineBody.trim()
      };
    };

    // 단계별 시큐어 코딩(방어 대책) 비교 데이터 (엔딩 학습 리포트용)
    const SECURITY_PATCH_NOTES = [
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

    // Streamlit iframe 내부에서도 안전하게 동작하는 클립보드 복사 유틸리티
    const safeCopyText = (text) => {
      try {
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).catch(() => {
            fallbackCopy(text);
          });
          return;
        }
      } catch (err) {
        // 권한 제한 시 fallback 실행
      }
      fallbackCopy(text);
    };

    const fallbackCopy = (text) => {
      try {
        const tempArea = document.createElement('textarea');
        tempArea.value = text;
        tempArea.style.position = 'fixed';
        tempArea.style.opacity = '0';
        document.body.appendChild(tempArea);
        tempArea.select();
        document.execCommand('copy');
        document.body.removeChild(tempArea);
      } catch (err) {
        // 복사 제한 환경 무시
      }
    };

    // 런타임 오류 방지용 ErrorBoundary 컴포넌트
    class ErrorBoundary extends React.Component {
      constructor(props) {
        super(props);
        this.state = { hasError: false };
      }
      static getDerivedStateFromError() {
        return { hasError: true };
      }
      render() {
        if (this.state.hasError) {
          return (
            <div className="min-h-screen bg-[#05080f] text-slate-200 flex flex-col items-center justify-center p-6 text-center">
              <p className="text-lg font-bold text-red-400 mb-3">일시적인 화면 오류가 발생했습니다.</p>
              <button
                onClick={() => window.location.reload()}
                className="bg-emerald-500 text-slate-950 font-bold px-5 py-2.5 rounded-lg"
              >
                시뮬레이터 새로고침
              </button>
            </div>
          );
        }
        return this.props.children;
      }
    }

    // -------------------------------------------------------------------------
    // 메인 시뮬레이터 컴포넌트
    // -------------------------------------------------------------------------
    function App() {
      // 전체 진행 상태: 'intro' | 'playing' | 'ending'
      const [gamePhase, setGamePhase] = useState('intro');
      const [schoolName, setSchoolName] = useState('');
      const [studentName, setStudentName] = useState('김해커');
      const [selectedSubject, setSelectedSubject] = useState('수학');

      const displaySchool = schoolName.trim() || '한빛고등학교';
      const displayStudent = studentName.trim() || '김해커';

      // 스테이지 및 점수/타이머 상태
      const [stage, setStage] = useState(1);
      const [score, setScore] = useState(1000);
      const [timeLeft, setTimeLeft] = useState(HACKING_TIME_LIMIT);
      const [gameOver, setGameOver] = useState(false);

      // 통계 및 자동 완성 추적
      const [totalAttempts, setTotalAttempts] = useState(0);
      const [failedAttempts, setFailedAttempts] = useState(0);
      const [autoCompleteUsed, setAutoCompleteUsed] = useState({ 1: false, 2: false, 3: false });
      const [isHighlighting, setIsHighlighting] = useState(false);
      const [interceptFlash, setInterceptFlash] = useState(false);

      // 알림 토스트 & 가이드 모달 상태
      const [toastMsg, setToastMsg] = useState(null);
      const [errorModal, setErrorModal] = useState(null);
      const [stageClearModal, setStageClearModal] = useState(null);
      const [copiedToken, setCopiedToken] = useState(false);

      // 1단계 (Intruder) 전용 상태
      const [manualPinInput, setManualPinInput] = useState('');
      const [manualLoginError, setManualLoginError] = useState('');
      const [intruderRunning, setIntruderRunning] = useState(false);
      const [scannedResults, setScannedResults] = useState([]);
      const [sortByLengthDesc, setSortByLengthDesc] = useState(false);
      const [selectedPin, setSelectedPin] = useState(null);

      // 2단계 & 3단계 (브라우저 <-> Repeater 인터랙션) 상태
      const [proxyRequestText, setProxyRequestText] = useState('');
      const [proxyResponseText, setProxyResponseText] = useState('대기 중... 패킷을 선택하거나 전송(SEND)하세요.');
      const [stage2Unlocked, setStage2Unlocked] = useState(false);
      const [stage3Updated, setStage3Updated] = useState(false);
      const [browserClientAlert, setBrowserClientAlert] = useState('');

      // 엔딩 터미널 로그 & 시큐어 코딩 탭 상태
      const [endingLogStep, setEndingLogStep] = useState(0);
      const [showPatchNotes, setShowPatchNotes] = useState(false);

      // 기본 패킷 생성 헬퍼
      const getDefaultStage2Packet = () =>
        [
          'GET /admin/grade HTTP/1.1',
          'Host: school.local',
          'User-Agent: Mozilla/5.0 (EduSec Browser)',
          'Cookie: session_id=student_042',
          'Accept: text/html'
        ].join('\n');

      const getDefaultStage3Packet = (name, subject = '수학') =>
        [
          'POST /api/admin/update_grade HTTP/1.1',
          'Host: school.local',
          'Content-Type: application/x-www-form-urlencoded',
          'Cookie: session_id=TEACHER_7714',
          '',
          `student_id=${name.trim() || '김해커'}&subject=${subject}&score=35&grade=F&attendance=68`
        ].join('\n');

      // 안정화된 타이머 (가이드/클리어 팝업 열람 중 일시정지)
      useEffect(() => {
        if (
          gamePhase !== 'playing' ||
          gameOver ||
          Boolean(stageClearModal) ||
          Boolean(errorModal)
        ) {
          return;
        }

        const timer = setInterval(() => {
          setTimeLeft((prev) => {
            if (prev <= 1) {
              setGameOver(true);
              return 0;
            }
            return prev - 1;
          });
        }, 1000);

        return () => clearInterval(timer);
      }, [gamePhase, gameOver, stageClearModal, errorModal]);

      // 스테이지 전환 시 기본 패킷 세팅
      useEffect(() => {
        setBrowserClientAlert('');
        if (stage === 1) {
          setProxyRequestText(
            [
              'POST /api/teacher/verify HTTP/1.1',
              'Host: school.local',
              'Content-Type: application/json',
              '',
              '{"pin": "§7701~7730§"}'
            ].join('\n')
          );
          setProxyResponseText('우측 상단 [Intruder 공격 시작] 버튼을 눌러 4자리 PIN 무차별 대입을 실행하세요.');
        } else if (stage === 2) {
          setStage2Unlocked(false);
          setProxyRequestText(getDefaultStage2Packet());
          setProxyResponseText(
            [
              'HTTP/1.1 403 Forbidden',
              'Server: School-Guard/2.4',
              'Content-Type: text/html; charset=UTF-8',
              '',
              '[접근 거부] 현재 쿠키(student_042)는 일반 학생 권한입니다.',
              '교직원 관리자 세션 토큰이 필요합니다.'
            ].join('\n')
          );
        } else if (stage === 3) {
          setStage3Updated(false);
          setProxyRequestText(getDefaultStage3Packet(studentName, selectedSubject));
          setProxyResponseText('대기 중... 좌측 브라우저에서 요청을 가로채거나 하단 파라미터를 변조한 후 [SEND]를 누르세요.');
        }
      }, [stage, studentName, selectedSubject]);

      // 엔딩 진입 시 순차적 로그 연출
      useEffect(() => {
        if (gamePhase !== 'ending') return;
        setEndingLogStep(0);
        const t1 = setTimeout(() => setEndingLogStep(1), 350);
        const t2 = setTimeout(() => setEndingLogStep(2), 750);
        const t3 = setTimeout(() => setEndingLogStep(3), 1150);
        return () => {
          clearTimeout(t1);
          clearTimeout(t2);
          clearTimeout(t3);
        };
      }, [gamePhase]);

      // 토스트 표시 헬퍼
      const triggerToast = (message) => {
        setToastMsg(message);
        setTimeout(() => {
          setToastMsg((prev) => (prev === message ? null : prev));
        }, 3800);
      };

      // 시간 포맷 (MM:SS)
      const formatTime = (seconds) => {
        const m = Math.floor(seconds / 60).toString().padStart(2, '0');
        const s = (seconds % 60).toString().padStart(2, '0');
        return `${m}:${s}`;
      };

      // 좌측 가상 브라우저 -> 우측 프록시 패킷 가로채기(Intercept) 시각 연출 헬퍼
      const handleBrowserIntercept = (packetContent, message) => {
        setProxyRequestText(packetContent);
        setInterceptFlash(true);
        setTimeout(() => setInterceptFlash(false), 850);
        triggerToast(message);
      };

      // 게임 초기화 및 재시작
      const handleResetGame = () => {
        setGamePhase('intro');
        setStage(1);
        setScore(1000);
        setTimeLeft(HACKING_TIME_LIMIT);
        setGameOver(false);
        setTotalAttempts(0);
        setFailedAttempts(0);
        setAutoCompleteUsed({ 1: false, 2: false, 3: false });
        setScannedResults([]);
        setIntruderRunning(false);
        setSortByLengthDesc(false);
        setSelectedPin(null);
        setManualPinInput('');
        setManualLoginError('');
        setBrowserClientAlert('');
        setErrorModal(null);
        setStageClearModal(null);
        setStage2Unlocked(false);
        setStage3Updated(false);
        setShowPatchNotes(false);
      };

      // --- Stage 1 핸들러 ---
      const handleManualBrowserLogin = (e) => {
        e.preventDefault();
        if (!manualPinInput.trim()) return;
        if (manualPinInput.trim() === '7714') {
          setManualLoginError('PIN 일치! 우측 프록시 Response 헤더에서 세션 토큰(Set-Cookie)을 확인하고 획득 버튼을 누르세요.');
          const targetItem = INTRUDER_PINS.find((p) => p.pin === '7714');
          if (scannedResults.length === 0) {
            setScannedResults(INTRUDER_PINS);
          }
          handleSelectIntruderRow(targetItem);
        } else {
          setManualLoginError(`PIN [${manualPinInput}] 인증 실패 (401). 일일이 찍지 말고 우측 [Intruder 공격 시작]을 활용하세요!`);
        }
      };

      const handleStartIntruder = () => {
        if (intruderRunning) return;
        setScannedResults([]);
        setSelectedPin(null);
        setIntruderRunning(true);
        setProxyResponseText('무차별 대입 패킷 전송 중... 응답 길이(Length)와 상태 코드(Status)의 변화를 관찰하세요.');

        INTRUDER_PINS.forEach((item, index) => {
          setTimeout(() => {
            setScannedResults((prev) => [...prev, item]);
            if (index === INTRUDER_PINS.length - 1) {
              setIntruderRunning(false);
              triggerToast('30개 PIN 대입 완료! [Length 높은 순 정렬]을 활용하거나 스크롤하여 응답 크기가 다른 패킷을 찾으세요.');
            }
          }, (index + 1) * 35);
        });
      };

      const handleSelectIntruderRow = (item) => {
        setSelectedPin(item.pin);
        setProxyRequestText(
          [
            'POST /api/teacher/verify HTTP/1.1',
            'Host: school.local',
            'Content-Type: application/json',
            '',
            `{"pin": "${item.pin}"}`
          ].join('\n')
        );

        if (item.isCorrect) {
          setProxyResponseText(
            [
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
            ].join('\n')
          );
        } else {
          setProxyResponseText(
            [
              'HTTP/1.1 401 Unauthorized',
              'Content-Type: application/json; charset=UTF-8',
              'Content-Length: 54',
              '',
              '{',
              '  "error": "INVALID_PIN",',
              '  "message": "PIN 번호가 일치하지 않습니다."',
              '}'
            ].join('\n')
          );
        }
      };

      const handleVerifyStage1 = () => {
        setTotalAttempts((prev) => prev + 1);

        if (selectedPin === '7714') {
          setStageClearModal({
            clearedStage: 1,
            title: '1단계 클리어: 관리자 세션 토큰 탈취 성공!',
            summary:
              '30개의 대입 결과 중 유일하게 응답 크기(Length: 384)와 상태 코드(200)가 다른 패킷을 찾아내어 선생님 세션 토큰을 확보했습니다.',
            acquiredKey: 'session_id=TEACHER_7714'
          });
        } else {
          setFailedAttempts((prev) => prev + 1);
          setScore((prev) => Math.max(100, prev - 30));
          setErrorModal({
            code: '401 Unauthorized',
            title: '관리자 토큰이 없는 실패 패킷입니다',
            reason: selectedPin
              ? `현재 선택한 PIN(${selectedPin}) 패킷은 실패 응답(Status: 401, Length: 54)이라 Set-Cookie 헤더가 없습니다.`
              : '아직 Intruder 결과 목록에서 패킷을 클릭하여 선택하지 않았습니다.',
            tip: '표 우측 상단의 [Length 높은 순 정렬] 버튼을 누르면 응답 길이가 384 Bytes로 유독 긴 정답 패킷을 단번에 찾을 수 있습니다!'
          });
        }
      };

      // --- Stage 2 & 3 패킷 전송(SEND) 검증 핸들러 ---
      const handleSendPacket = () => {
        setTotalAttempts((prev) => prev + 1);
        const parsed = parseHttpPacket(proxyRequestText);

        if (stage === 2) {
          const hasValidRequestLine = /^GET\s+\/admin\/grade(?:\s+HTTP\/1\.[01])?$/i.test(
            parsed.requestLine
          );
          const cookieLine = parsed.headerLines.find((line) => /^Cookie\s*:/i.test(line)) || '';
          const hasCookieHeader = Boolean(cookieLine);
          const hasTeacherToken = /session_id=TEACHER_7714(?:\s|;|$)/.test(cookieLine);
          const missingKeyPrefix =
            !hasTeacherToken &&
            /TEACHER_7714/i.test(cookieLine) &&
            !/session_id=/i.test(cookieLine);
          const hasLowercaseMistake =
            !hasTeacherToken && /session_id=teacher_7714/i.test(cookieLine);
          const stillStudent = /student_042/.test(cookieLine);

          if (hasValidRequestLine && hasCookieHeader && hasTeacherToken) {
            setStage2Unlocked(true);
            setProxyResponseText(
              [
                'HTTP/1.1 200 OK',
                'Server: School-Guard/2.4',
                'Content-Type: text/html; charset=UTF-8',
                '',
                '<!-- 관리자 세션 확인: TEACHER_7714 -->',
                `<h1>${displaySchool} 교직원 전용 [${selectedSubject}] 성적/출석 관리 시스템</h1>`,
                '<p>권한 승격 완료! 좌측 브라우저의 관리자 대시보드 잠금이 해제되었습니다.</p>'
              ].join('\n')
            );

            setTimeout(() => {
              setStageClearModal({
                clearedStage: 2,
                title: '2단계 클리어: 관리자 권한 승격 성공!',
                summary:
                  'Cookie 헤더의 일반 학생 세션을 1단계에서 탈취한 선생님 세션(TEACHER_7714)으로 변조하여 403 접근 거부를 우회했습니다.',
                acquiredKey: '성적/출석 수정 관리자 UI 해금 완료'
              });
            }, 800);
          } else {
            setFailedAttempts((prev) => prev + 1);
            setScore((prev) => Math.max(100, prev - 30));

            let reason = 'Cookie 헤더에 유효한 관리자 세션 토큰이 포함되지 않았습니다.';
            let tip = 'Cookie: session_id=student_042 줄을 Cookie: session_id=TEACHER_7714 로 정확히 수정한 뒤 SEND를 누르세요.';

            if (!hasValidRequestLine) {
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

            setProxyResponseText(
              [
                'HTTP/1.1 403 Forbidden',
                'Content-Type: text/html; charset=UTF-8',
                '',
                `<Error>접근 거부: ${reason}</Error>`
              ].join('\n')
            );

            setErrorModal({
              code: '403 Forbidden',
              title: '관리자 페이지 접근 거부',
              reason,
              tip
            });
          }
          return;
        }

        if (stage === 3) {
          const hasValidPost = /^POST\s+\/api\/admin\/update_grade(?:\s+HTTP\/1\.[01])?$/i.test(
            parsed.requestLine
          );
          const cookieLine = parsed.headerLines.find((line) => /^Cookie\s*:/i.test(line)) || '';
          const hasTeacherCookie = /session_id=TEACHER_7714(?:\s|;|$)/.test(cookieLine);
          const body = parsed.effectiveBody;

          const hasScore100 = /(?:^|&)score=100(?:&|$)/.test(body);
          const hasGradeAPlus =
            /(?:^|&)grade=A\+(?:&|$)/.test(body) ||
            /(?:^|&)grade=A%2B(?:&|$)/i.test(body);
          const hasAttendance100 = /(?:^|&)attendance=100(?:&|$)/.test(body);

          const typedUnitMistake =
            /score=100점/.test(body) || /attendance=100%/.test(body);

          if (
            hasValidPost &&
            hasTeacherCookie &&
            !parsed.missingBlankLine &&
            hasScore100 &&
            hasGradeAPlus &&
            hasAttendance100
          ) {
            setStage3Updated(true);
            setProxyResponseText(
              [
                'HTTP/1.1 200 OK',
                'Content-Type: application/json; charset=UTF-8',
                '',
                '{',
                '  "status": "SUCCESS",',
                `  "school": "${displaySchool}",`,
                `  "student_id": "${displayStudent}",`,
                `  "subject": "${selectedSubject}",`,
                '  "updated_score": 100,',
                '  "updated_grade": "A+",',
                '  "updated_attendance": "100% (개근)",',
                '  "rank": "전교 1등 (1 / 320)",',
                '  "message": "성적 반영 완료! 전교 1등 달성"',
                '}'
              ].join('\n')
            );

            setTimeout(() => {
              setGamePhase('ending');
            }, 950);
          } else {
            setFailedAttempts((prev) => prev + 1);
            setScore((prev) => Math.max(100, prev - 30));

            let code = '400 Bad Request';
            let reason = '요청 파라미터 변조가 아직 완료되지 않았습니다.';
            let tip = '패킷 맨 아랫줄을 score=100&grade=A+&attendance=100 형태로 정확히 수정하세요.';

            if (!hasValidPost) {
              reason = '첫 줄(POST /api/admin/update_grade HTTP/1.1)이 손상되었습니다.';
              tip = '[초기 패킷 복원] 버튼을 누른 뒤 맨 아랫줄 데이터만 수정하세요.';
            } else if (!hasTeacherCookie) {
              code = '403 Forbidden';
              reason = 'Cookie 헤더의 관리자 세션(session_id=TEACHER_7714)이 누락되거나 훼손되었습니다.';
              tip = '헤더의 Cookie: session_id=TEACHER_7714 값을 유지해야 관리자 권한으로 처리됩니다.';
            } else if (parsed.missingBlankLine) {
              reason = 'HTTP 헤더(Cookie 줄)와 본문 파라미터(student_id=... 줄) 사이의 빈 줄이 삭제되었습니다.';
              tip = 'HTTP 표준 규격상 헤더와 본문 데이터 사이에는 반드시 빈 줄(엔터 1줄)이 있어야 합니다!';
            } else if (typedUnitMistake) {
              reason = '파라미터 값에 한글("점")이나 기호("%")가 포함되어 서버 파싱 오류가 발생했습니다.';
              tip = '단위를 빼고 숫자만 넣어야 합니다: score=100&grade=A+&attendance=100';
            } else {
              const missingItems = [];
              if (!hasScore100) missingItems.push('점수(score=100)');
              if (!hasGradeAPlus) missingItems.push('등급(grade=A+)');
              if (!hasAttendance100) missingItems.push('출석률(attendance=100)');
              reason = `아직 목표값으로 변경되지 않은 항목: ${missingItems.join(', ')}`;
            }

            setProxyResponseText(
              [
                `HTTP/1.1 ${code}`,
                'Content-Type: application/json; charset=UTF-8',
                '',
                '{',
                '  "status": "REJECTED",',
                `  "reason": "${reason}"`,
                '}'
              ].join('\n')
            );

            setErrorModal({
              code,
              title: '성적 및 출석 데이터 변조 실패',
              reason,
              tip
            });
          }
        }
      };

      // --- 자동 완성(Auto-Complete) 핸들러 ---
      const handleAutoComplete = () => {
        setErrorModal(null);

        if (!autoCompleteUsed[stage]) {
          setScore((prev) => Math.max(100, prev - 120));
          setAutoCompleteUsed((prev) => ({ ...prev, [stage]: true }));
        }

        if (stage === 1) {
          setIntruderRunning(false);
          setScannedResults(INTRUDER_PINS);
          setSortByLengthDesc(true);
          const answerItem = INTRUDER_PINS.find((p) => p.pin === '7714');
          handleSelectIntruderRow(answerItem);
          triggerToast('⚡ 자동 완성 완료! Length 순 정렬 후 PIN 7714 패킷이 선택되었습니다. 우측 하단 [세션 토큰 획득하기]를 누르세요!');
        } else if (stage === 2) {
          setProxyRequestText(
            [
              'GET /admin/grade HTTP/1.1',
              'Host: school.local',
              'User-Agent: Mozilla/5.0 (EduSec Browser)',
              'Cookie: session_id=TEACHER_7714',
              'Accept: text/html'
            ].join('\n')
          );
          triggerToast('⚡ 자동 완성 완료! Cookie 헤더가 TEACHER_7714로 교체되었습니다. [SEND 패킷 전송]을 누르세요!');
        } else if (stage === 3) {
          setProxyRequestText(
            [
              'POST /api/admin/update_grade HTTP/1.1',
              'Host: school.local',
              'Content-Type: application/x-www-form-urlencoded',
              'Cookie: session_id=TEACHER_7714',
              '',
              `student_id=${displayStudent}&subject=${selectedSubject}&score=100&grade=A+&attendance=100`
            ].join('\n')
          );
          triggerToast(`⚡ 자동 완성 완료! [${selectedSubject}] 성적(100점/A+)과 출석률(100%)이 세팅되었습니다. [SEND 패킷 전송]을 누르세요!`);
        }

        setIsHighlighting(true);
        setTimeout(() => setIsHighlighting(false), 900);
      };

      const handleCopyToken = () => {
        safeCopyText('session_id=TEACHER_7714');
        setCopiedToken(true);
        setTimeout(() => setCopiedToken(false), 1800);
      };

      const displayedIntruderRows = useMemo(() => {
        if (!sortByLengthDesc) return scannedResults;
        return [...scannedResults].sort((a, b) => b.length - a.length);
      }, [scannedResults, sortByLengthDesc]);

      const stage3ParamCheck = useMemo(() => {
        if (stage !== 3) return { scoreOk: false, gradeOk: false, attendanceOk: false };
        const { effectiveBody } = parseHttpPacket(proxyRequestText);
        return {
          scoreOk: /(?:^|&)score=100(?:&|$)/.test(effectiveBody),
          gradeOk:
            /(?:^|&)grade=A\+(?:&|$)/.test(effectiveBody) ||
            /(?:^|&)grade=A%2B(?:&|$)/i.test(effectiveBody),
          attendanceOk: /(?:^|&)attendance=100(?:&|$)/.test(effectiveBody)
        };
      }, [stage, proxyRequestText]);

      // =======================================================================
      // 1. 인트로(브리핑) 화면
      // =======================================================================
      if (gamePhase === 'intro') {
        return (
          <div className="min-h-screen bg-[#05080f] text-slate-100 font-mono flex items-center justify-center p-4 relative overflow-hidden">
            <div className="absolute inset-0 bg-[radial-gradient(circle_at_top,_rgba(16,185,129,0.14),_transparent_60%)] pointer-events-none" />

            <div className="max-w-3xl w-full bg-slate-900/90 border border-emerald-500/40 rounded-2xl p-6 sm:p-8 shadow-[0_0_50px_rgba(16,185,129,0.15)] z-10">
              <div className="flex items-center gap-3 text-emerald-400 mb-3">
                <Terminal size={28} />
                <span className="text-xs sm:text-sm px-2.5 py-1 rounded-full bg-emerald-500/15 border border-emerald-500/30 font-bold tracking-wider">
                  HIGH SCHOOL CYBER SECURITY CTF LAB
                </span>
              </div>

              <h1 className="text-2xl sm:text-4xl font-black text-white tracking-tight mb-3">
                작전명: <span className="text-emerald-400">성적표 발송 전 15분</span>
              </h1>
              <p className="text-slate-300 text-sm sm:text-base leading-relaxed mb-6 font-sans">
                내일 오전, <strong className="text-white">{displaySchool}</strong>에서 학부모님께 1학기 최종 성적표가 발송됩니다! 현재 당신의{' '}
                <strong className="text-cyan-300">{selectedSubject}</strong> 과목 성적은{' '}
                <strong className="text-red-400">35점(F 등급)</strong>, 출석률은{' '}
                <strong className="text-red-400">68%</strong>입니다. 모의해킹 실습 환경에서 웹 프록시 도구를 활용해
                학교 성적 서버의 취약점을 단계별로 공략하고 <strong className="text-emerald-400">100점(A+) 전교 1등 성적표</strong>를 완성하세요.
              </p>

              <div className="grid grid-cols-1 md:grid-cols-3 gap-3 mb-6 font-sans">
                <div className="bg-slate-950/80 border border-slate-800 rounded-xl p-4">
                  <div className="text-xs font-bold text-emerald-400 mb-1">STAGE 1 · 정보 탐색</div>
                  <div className="font-bold text-white text-sm mb-1">Intruder 무차별 대입</div>
                  <p className="text-xs text-slate-400 leading-relaxed">
                    4자리 PIN을 대입해 응답 길이(Length)가 다른 패킷을 찾고 선생님 세션 ID를 탈취합니다.
                  </p>
                </div>
                <div className="bg-slate-950/80 border border-slate-800 rounded-xl p-4">
                  <div className="text-xs font-bold text-cyan-400 mb-1">STAGE 2 · 권한 승격</div>
                  <div className="font-bold text-white text-sm mb-1">Repeater 쿠키 변조</div>
                  <p className="text-xs text-slate-400 leading-relaxed">
                    1단계에서 얻은 세션 토큰을 Cookie 헤더에 삽입해 403 관리자 페이지를 해금합니다.
                  </p>
                </div>
                <div className="bg-slate-950/80 border border-slate-800 rounded-xl p-4">
                  <div className="text-xs font-bold text-amber-400 mb-1">STAGE 3 · 데이터 조작</div>
                  <div className="font-bold text-white text-sm mb-1">Parameter Tampering</div>
                  <p className="text-xs text-slate-400 leading-relaxed">
                    전송 패킷의 점수·등급·출석률 파라미터를 변조해 전교 1등 성적표를 발급받습니다.
                  </p>
                </div>
              </div>

              <div className="bg-slate-950 border border-emerald-500/30 rounded-xl p-4 sm:p-5 space-y-4 font-sans">
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <div>
                    <label className="block text-xs text-emerald-400 font-bold mb-1.5">
                      학교 이름 (성적표 및 서버에 표시)
                    </label>
                    <div className="flex items-center bg-slate-900 border border-slate-700 focus-within:border-emerald-400 rounded-lg px-3 py-2.5">
                      <Building2 size={16} className="text-slate-400 mr-2 shrink-0" />
                      <input
                        type="text"
                        maxLength={20}
                        value={schoolName}
                        onChange={(e) => setSchoolName(e.target.value)}
                        placeholder="학교 이름 입력 (예: 한빛고등학교)"
                        className="bg-transparent text-white text-sm w-full focus:outline-none"
                      />
                    </div>
                  </div>

                  <div>
                    <label className="block text-xs text-emerald-400 font-bold mb-1.5">
                      실습자 이름 (최종 성적표 및 패킷에 반영)
                    </label>
                    <div className="flex items-center bg-slate-900 border border-slate-700 focus-within:border-emerald-400 rounded-lg px-3 py-2.5">
                      <User size={16} className="text-slate-400 mr-2 shrink-0" />
                      <input
                        type="text"
                        maxLength={12}
                        value={studentName}
                        onChange={(e) => setStudentName(e.target.value)}
                        placeholder="이름 또는 닉네임 입력"
                        className="bg-transparent text-white text-sm w-full focus:outline-none"
                      />
                    </div>
                  </div>
                </div>

                <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-4 pt-1">
                  <div className="flex-1">
                    <label className="flex items-center gap-1.5 text-xs text-emerald-400 font-bold mb-2">
                      <BookOpen size={14} />
                      과목 선택 (택 1)
                    </label>
                    <div className="flex flex-wrap gap-2">
                      {SUBJECT_OPTIONS.map((subj) => {
                        const isSelected = selectedSubject === subj;
                        return (
                          <button
                            key={subj}
                            type="button"
                            onClick={() => setSelectedSubject(subj)}
                            className={`px-3.5 py-2 rounded-lg text-xs sm:text-sm font-bold border transition-all cursor-pointer ${
                              isSelected
                                ? 'bg-emerald-500/20 border-emerald-400 text-emerald-300 shadow-[0_0_12px_rgba(16,185,129,0.3)]'
                                : 'bg-slate-900 border-slate-700 text-slate-400 hover:border-slate-500 hover:text-slate-200'
                            }`}
                          >
                            {subj}
                          </button>
                        );
                      })}
                    </div>
                  </div>

                  <button
                    onClick={() => setGamePhase('playing')}
                    className="bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-black px-6 py-3 rounded-lg flex items-center justify-center gap-2 transition-all shadow-[0_0_20px_rgba(16,185,129,0.4)] cursor-pointer shrink-0"
                  >
                    <Play size={18} fill="currentColor" />
                    실습 시작하기
                  </button>
                </div>
              </div>

              <p className="mt-4 text-xs text-slate-500 text-center font-sans">
                * 진행 중 막힐 경우 상단의 <strong className="text-cyan-400">[⚡ 자동 완성]</strong> 버튼을 누르면 해당 단계의 정답 패킷이 즉시 입력됩니다.
              </p>
            </div>
          </div>
        );
      }

      // =======================================================================
      // 2. 엔딩(최종 조작된 성적표 + 공정한 종합 점수 + 시큐어 코딩 리포트) 화면
      // =======================================================================
      if (gamePhase === 'ending') {
        const timeTaken = HACKING_TIME_LIMIT - timeLeft;
        const accuracy =
          totalAttempts > 0
            ? Math.max(0, Math.round(((totalAttempts - failedAttempts) / totalAttempts) * 100))
            : 100;
        const autoUsedCount = Object.values(autoCompleteUsed).filter(Boolean).length;
        const manualClearCount = 3 - autoUsedCount;

        const manualSolveBonus = manualClearCount * 100;
        const timeBonus = Math.round(Math.floor(timeLeft / 4) * (manualClearCount / 3));
        const finalTotalScore = score + manualSolveBonus + timeBonus;

        const rankLabel =
          autoUsedCount === 0 && finalTotalScore >= 1350
            ? 'S+ (LEGENDARY WHITEHAT)'
            : autoUsedCount === 0 && finalTotalScore >= 1150
            ? 'A+ (ELITE PENTESTER)'
            : autoUsedCount <= 1
            ? 'A (CYBER ANALYST)'
            : autoUsedCount === 2
            ? 'B (PACKET OPERATOR)'
            : 'C (AUTO-ASSISTED CLEAR)';

        return (
          <div className="min-h-screen bg-[#04070d] text-slate-100 font-sans py-8 px-4 flex flex-col items-center justify-center relative overflow-x-hidden">
            <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top,_rgba(16,185,129,0.18),_transparent_65%)] pointer-events-none" />

            <div className="max-w-4xl w-full z-10 space-y-6">
              <div className="bg-slate-900/95 border border-emerald-500/60 rounded-2xl p-6 text-center shadow-[0_0_35px_rgba(16,185,129,0.2)]">
                <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/20 border border-emerald-400/40 text-emerald-300 text-xs font-mono font-bold mb-3">
                  <CheckCircle2 size={14} /> ALL 3 STAGES CLEARED
                </div>
                <h1 className="text-3xl sm:text-4xl font-black text-transparent bg-clip-text bg-gradient-to-r from-emerald-300 via-green-400 to-cyan-300 mb-2">
                  {selectedSubject} 성적 반영 완료! 전교 1등 달성
                </h1>
                <p className="text-slate-400 text-sm mb-4">
                  정보 탐색(Intruder) ➔ 권한 승격(Cookie 변조) ➔ 데이터 조작(Parameter 변조) 공격 체인을 모두 완수했습니다!
                </p>

                <div className="bg-black/90 border border-emerald-900/80 rounded-xl p-3.5 text-left font-mono text-xs space-y-1.5 max-w-2xl mx-auto">
                  <div className="text-emerald-400">
                    [OK] POST /api/admin/update_grade ➔ 200 OK (Session: TEACHER_7714)
                  </div>
                  {endingLogStep >= 1 && (
                    <div className="text-cyan-300">
                      [DB_COMMIT] school={displaySchool} | student_id={displayStudent} | subject={selectedSubject} | score: 35 ➔ 100 | grade: F ➔ A+
                    </div>
                  )}
                  {endingLogStep >= 2 && (
                    <div className="text-amber-300">
                      [RANK_CALC] {selectedSubject} 과목 석차 재산정 완료: 318위/320명 ➔ 전교 1위/320명 (과목 수석 선정)
                    </div>
                  )}
                  {endingLogStep >= 3 && (
                    <div className="text-emerald-500">
                      [REPORT_GEN] {displaySchool} 2026학년도 1학기 [{selectedSubject}] 최종 성적 통지표 발급 완료.
                    </div>
                  )}
                </div>
              </div>

              <div className="bg-slate-900 border-2 border-emerald-500/70 rounded-2xl p-6 sm:p-8 shadow-[0_0_45px_rgba(16,185,129,0.22)] relative overflow-hidden">
                <div className="absolute inset-0 flex items-center justify-center pointer-events-none select-none opacity-[0.06]">
                  <span className="text-7xl sm:text-9xl font-black text-emerald-400 -rotate-12 tracking-widest">
                    A+ PERFECT
                  </span>
                </div>

                <div className="relative z-10">
                  <div className="flex flex-col sm:flex-row sm:items-center justify-between border-b border-slate-700 pb-4 mb-6 gap-2">
                    <div>
                      <div className="text-xs font-mono text-emerald-400 font-bold">
                        OFFICIAL ACADEMIC TRANSCRIPT · {displaySchool}
                      </div>
                      <h2 className="text-2xl font-black text-white">
                        {displaySchool} 2026학년도 제1학기 성적 통지표
                      </h2>
                    </div>
                    <div className="flex items-center gap-2 bg-emerald-500/15 border border-emerald-400/40 px-3 py-1.5 rounded-lg self-start sm:self-auto">
                      <Award className="text-emerald-400" size={18} />
                      <span className="text-xs font-bold text-emerald-300">
                        {displaySchool} 교무처 승인 완료
                      </span>
                    </div>
                  </div>

                  <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 bg-slate-950/80 border border-slate-800 rounded-xl p-4 mb-6 text-sm">
                    <div>
                      <span className="text-xs text-slate-500 block">학교명</span>
                      <strong className="text-white text-base">{displaySchool}</strong>
                    </div>
                    <div>
                      <span className="text-xs text-slate-500 block">성명 (학년/반)</span>
                      <strong className="text-slate-200">{displayStudent} (3-4)</strong>
                    </div>
                    <div>
                      <span className="text-xs text-slate-500 block">이수 과목</span>
                      <strong className="text-cyan-300 text-base">{selectedSubject}</strong>
                    </div>
                    <div>
                      <span className="text-xs text-slate-500 block">최종 판정</span>
                      <strong className="text-emerald-400">{selectedSubject} 전교 수석</strong>
                    </div>
                  </div>

                  <div className="overflow-x-auto mb-6">
                    <table className="w-full text-left border-collapse">
                      <thead>
                        <tr className="border-b border-slate-700 text-xs text-slate-400 uppercase">
                          <th className="py-3 px-3">평가 항목 ({selectedSubject})</th>
                          <th className="py-3 px-3">조작 전 기록</th>
                          <th className="py-3 px-3">최종 반영 결과</th>
                          <th className="py-3 px-3 text-right">상태</th>
                        </tr>
                      </thead>
                      <tbody className="divide-y divide-slate-800 text-sm sm:text-base">
                        <tr className="bg-slate-950/40">
                          <td className="py-4 px-3 font-bold text-slate-200">
                            {selectedSubject} 과목 점수
                          </td>
                          <td className="py-4 px-3 text-red-400/80 line-through decoration-red-500 decoration-2 font-mono">
                            35 점
                          </td>
                          <td className="py-4 px-3 font-black text-2xl text-emerald-400 font-mono">
                            100 점
                          </td>
                          <td className="py-4 px-3 text-right">
                            <span className="text-xs px-2 py-1 rounded bg-emerald-500/20 text-emerald-300 font-bold">
                              만점 달성
                            </span>
                          </td>
                        </tr>
                        <tr>
                          <td className="py-4 px-3 font-bold text-slate-200">
                            {selectedSubject} 성취 등급
                          </td>
                          <td className="py-4 px-3 text-red-400/80 line-through decoration-red-500 decoration-2 font-mono">
                            F (재수강 경고)
                          </td>
                          <td className="py-4 px-3 font-black text-3xl text-emerald-300 drop-shadow-[0_0_12px_rgba(52,211,153,0.7)] font-mono">
                            A+
                          </td>
                          <td className="py-4 px-3 text-right">
                            <span className="text-xs px-2 py-1 rounded bg-emerald-500/20 text-emerald-300 font-bold">
                              최우수 등급
                            </span>
                          </td>
                        </tr>
                        <tr className="bg-slate-950/40">
                          <td className="py-4 px-3 font-bold text-slate-200">
                            {selectedSubject} 수업 출석률
                          </td>
                          <td className="py-4 px-3 text-red-400/80 line-through decoration-red-500 decoration-2">
                            68% (미인정 결석 12일)
                          </td>
                          <td className="py-4 px-3 font-black text-xl text-cyan-300">
                            100% (전교 개근)
                          </td>
                          <td className="py-4 px-3 text-right">
                            <span className="text-xs px-2 py-1 rounded bg-cyan-500/20 text-cyan-300 font-bold">
                              출결 완치
                            </span>
                          </td>
                        </tr>
                        <tr>
                          <td className="py-4 px-3 font-bold text-slate-200">
                            {selectedSubject} 과목 석차
                          </td>
                          <td className="py-4 px-3 text-red-400/80 line-through decoration-red-500 decoration-2">
                            318위 / 320명
                          </td>
                          <td className="py-4 px-3 font-black text-xl text-amber-300">
                            전교 1위 / 320명
                          </td>
                          <td className="py-4 px-3 text-right">
                            <span className="text-xs px-2 py-1 rounded bg-amber-500/20 text-amber-300 font-bold">
                              전교 1등
                            </span>
                          </td>
                        </tr>
                      </tbody>
                    </table>
                  </div>

                  <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 bg-black/60 border border-emerald-500/30 rounded-xl p-4 mb-5">
                    <div className="text-center">
                      <span className="text-xs text-slate-400 block mb-1">클리어 소요 시간</span>
                      <strong className="text-xl text-white font-mono">{formatTime(timeTaken)}</strong>
                    </div>
                    <div className="text-center">
                      <span className="text-xs text-slate-400 block mb-1">패킷 조작 정확도</span>
                      <strong className="text-xl text-cyan-300 font-mono">{accuracy}%</strong>
                    </div>
                    <div className="text-center">
                      <span className="text-xs text-slate-400 block mb-1">자력 해결 단계</span>
                      <strong className="text-xl text-emerald-300 font-mono">
                        {manualClearCount} / 3단계
                      </strong>
                    </div>
                    <div className="text-center">
                      <span className="text-xs text-slate-400 block mb-1">최종 종합 점수</span>
                      <strong className="text-xl text-amber-400 font-mono">{finalTotalScore} pt</strong>
                    </div>
                  </div>

                  <div className="bg-slate-950/90 border border-slate-800 rounded-xl p-4 mb-6">
                    <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                      <div className="font-bold text-emerald-400 text-xs sm:text-sm flex items-center gap-1.5">
                        <ShieldCheck size={16} /> 화이트해커 보안 학습: 방금 성공한 해킹을 실제 서버에서 막으려면?
                      </div>
                      <button
                        onClick={() => setShowPatchNotes((prev) => !prev)}
                        className="text-xs bg-slate-800 hover:bg-slate-700 border border-slate-700 text-cyan-300 px-3 py-1.5 rounded-lg font-bold flex items-center gap-1.5 self-start sm:self-auto transition-colors cursor-pointer"
                      >
                        <Code size={14} />
                        {showPatchNotes ? '패치 비교 접기' : '단계별 취약점 vs 보안 패치 보기'}
                      </button>
                    </div>

                    {showPatchNotes && (
                      <div className="mt-4 grid grid-cols-1 md:grid-cols-3 gap-3 text-xs">
                        {SECURITY_PATCH_NOTES.map((note) => (
                          <div
                            key={note.stage}
                            className="bg-slate-900 border border-slate-800 rounded-lg p-3 space-y-2"
                          >
                            <div className="font-bold text-white border-b border-slate-800 pb-1.5">
                              {note.stage}
                            </div>
                            <div>
                              <span className="text-red-400 font-bold block mb-0.5">[취약했던 원인]</span>
                              <p className="text-slate-400 leading-relaxed">{note.vuln}</p>
                            </div>
                            <div>
                              <span className="text-emerald-400 font-bold block mb-0.5">[시큐어 코딩 패치]</span>
                              <p className="text-slate-200 leading-relaxed">{note.patch}</p>
                            </div>
                          </div>
                        ))}
                      </div>
                    )}
                  </div>

                  <div className="flex flex-col sm:flex-row items-center justify-between gap-4">
                    <div className="text-sm text-slate-300">
                      실습 등급: <strong className="text-emerald-400 font-mono">{rankLabel}</strong>
                    </div>
                    <button
                      onClick={handleResetGame}
                      className="w-full sm:w-auto bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-black px-6 py-3 rounded-xl flex items-center justify-center gap-2 transition-colors cursor-pointer"
                    >
                      <RotateCcw size={18} />
                      처음부터 다시 실습하기
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </div>
        );
      }

      // =======================================================================
      // 3. 메인 실습 화면 (좌측 가상 브라우저 / 우측 프록시 해킹 툴)
      // =======================================================================
      return (
        <div className="min-h-screen bg-[#060911] text-slate-100 font-mono flex flex-col">
          <header className="bg-slate-950 border-b border-emerald-500/40 px-4 py-3 flex flex-wrap items-center justify-between gap-3 shadow-lg">
            <div className="flex items-center gap-3">
              <div className="w-9 h-9 rounded-lg bg-emerald-500/15 border border-emerald-500/40 flex items-center justify-center text-emerald-400">
                <Terminal size={20} />
              </div>
              <div>
                <div className="flex flex-wrap items-center gap-2">
                  <span className="font-black text-base sm:text-lg tracking-wider text-white">
                    CYBER_CTF <span className="text-emerald-400">KILL-CHAIN</span>
                  </span>
                  <span className="text-[11px] px-2 py-0.5 rounded bg-slate-800 text-slate-300 font-sans">
                    {displaySchool} · {displayStudent} · 과목: {selectedSubject}
                  </span>
                </div>
                <div className="flex items-center gap-1.5 text-[11px] mt-0.5 font-sans">
                  <span className={stage >= 1 ? 'text-emerald-400 font-bold' : 'text-slate-500'}>
                    1.정보탐색
                  </span>
                  <span className="text-slate-600">➔</span>
                  <span className={stage >= 2 ? 'text-cyan-400 font-bold' : 'text-slate-500'}>
                    2.권한승격
                  </span>
                  <span className="text-slate-600">➔</span>
                  <span className={stage >= 3 ? 'text-amber-400 font-bold' : 'text-slate-500'}>
                    3.성적·출석조작
                  </span>
                </div>
              </div>
            </div>

            <div className="flex items-center gap-4 sm:gap-6 ml-auto">
              <div className="flex flex-col items-center">
                <span className="text-[10px] text-slate-400">STAGE</span>
                <span className="text-sm sm:text-base font-black text-white">{stage} / 3</span>
              </div>

              <div className="flex flex-col items-center">
                <span className="text-[10px] text-slate-400">SCORE</span>
                <span className="text-sm sm:text-base font-black text-amber-400">{score}</span>
              </div>

              <div className="flex flex-col items-center">
                <span className="text-[10px] text-slate-400">TIME LEFT</span>
                <span
                  className={`text-sm sm:text-base font-black flex items-center gap-1 ${
                    timeLeft < 180 ? 'text-red-400 animate-pulse' : 'text-emerald-300'
                  }`}
                >
                  <Clock size={14} />
                  {formatTime(timeLeft)}
                </span>
              </div>

              <button
                onClick={handleAutoComplete}
                className="flex items-center gap-1.5 bg-cyan-500 hover:bg-cyan-400 text-slate-950 px-3.5 py-2 rounded-lg font-sans font-black text-xs sm:text-sm transition-all shadow-[0_0_15px_rgba(6,182,212,0.45)] cursor-pointer"
                title="막혔을 때 클릭하면 현재 단계의 정답 패킷을 자동으로 완성합니다"
              >
                <Zap size={16} fill="currentColor" />
                <span>자동 완성</span>
              </button>
            </div>
          </header>

          <div className="bg-emerald-950/30 border-b border-emerald-500/30 px-4 py-2.5 flex flex-col md:flex-row md:items-center justify-between gap-2 font-sans text-xs sm:text-sm">
            <div className="flex items-start sm:items-center gap-2.5">
              <span className="px-2.5 py-0.5 bg-emerald-500 text-slate-950 font-black rounded text-xs shrink-0 mt-0.5 sm:mt-0">
                STAGE {stage} 미션
              </span>
              <span className="text-emerald-100 leading-snug">
                {stage === 1 &&
                  '우측 Intruder로 4자리 PIN 무차별 대입 공격을 실행하고, 응답 길이(Length)가 다른 패킷을 클릭해 선생님 세션 토큰을 탈취하세요.'}
                {stage === 2 &&
                  '우측 Repeater의 Request 창에서 Cookie 헤더 값을 1단계에서 얻은 session_id=TEACHER_7714 로 수정하고 [SEND]를 누르세요.'}
                {stage === 3 &&
                  `[${selectedSubject}] 성적 수정 요청 패킷 맨 아랫줄을 score=100&grade=A+&attendance=100 으로 변조한 뒤 [SEND]를 누르세요.`}
              </span>
            </div>

            {stage >= 2 && (
              <div className="flex items-center gap-2 bg-slate-900/90 border border-cyan-500/40 px-3 py-1 rounded-lg self-start md:self-auto shrink-0">
                <KeyRound size={14} className="text-cyan-400" />
                <span className="text-xs text-slate-300">1단계 획득 토큰:</span>
                <code className="text-xs font-mono font-bold text-cyan-300">
                  session_id=TEACHER_7714
                </code>
                <button
                  onClick={handleCopyToken}
                  className="text-xs bg-slate-800 hover:bg-slate-700 text-cyan-300 px-2 py-0.5 rounded flex items-center gap-1 transition-colors cursor-pointer"
                >
                  {copiedToken ? <Check size={12} /> : <Copy size={12} />}
                  {copiedToken ? '복사됨' : '복사'}
                </button>
              </div>
            )}
          </div>

          {toastMsg && (
            <div className="bg-cyan-950/90 border-b border-cyan-400/50 px-4 py-2 text-center text-xs sm:text-sm text-cyan-200 font-sans flex items-center justify-center gap-2">
              <Zap size={15} className="text-cyan-400 shrink-0" />
              <span>{toastMsg}</span>
            </div>
          )}

          <main className="flex-1 grid grid-cols-1 lg:grid-cols-12 gap-4 p-4">
            {/* 좌측 패널: 가상 학교 웹 브라우저 */}
            <section className="lg:col-span-5 flex flex-col bg-slate-900 border border-slate-700/80 rounded-xl overflow-hidden shadow-xl">
              <div className="bg-slate-950 px-3 py-2.5 border-b border-slate-800 flex items-center gap-2">
                <div className="flex gap-1.5">
                  <span className="w-3 h-3 rounded-full bg-red-500/80" />
                  <span className="w-3 h-3 rounded-full bg-amber-500/80" />
                  <span className="w-3 h-3 rounded-full bg-emerald-500/80" />
                </div>
                <div className="ml-2 flex-1 bg-slate-900 border border-slate-800 text-slate-300 text-xs py-1.5 px-3 rounded-md flex items-center gap-2 truncate">
                  <Globe size={13} className="text-emerald-400 shrink-0" />
                  <span className="truncate">
                    http://school.local
                    {stage === 1
                      ? '/teacher/pin-login'
                      : stage === 2
                      ? '/admin/grade'
                      : '/admin/grade/edit'}
                  </span>
                </div>
                <span
                  className={`text-[10px] px-2 py-0.5 rounded border font-sans transition-all ${
                    interceptFlash
                      ? 'bg-cyan-400 text-slate-950 border-cyan-300 font-black scale-105'
                      : 'bg-emerald-500/15 text-emerald-400 border-emerald-500/30'
                  }`}
                >
                  {interceptFlash ? '⚡ 패킷 캡처됨!' : 'Proxy 연동중'}
                </span>
              </div>

              <div className="flex-1 p-5 font-sans flex flex-col justify-center bg-gradient-to-b from-slate-900 to-slate-950">
                {stage === 1 && (
                  <div className="max-w-sm w-full mx-auto bg-slate-950/90 border border-slate-800 rounded-xl p-6 shadow-lg">
                    <div className="w-12 h-12 rounded-xl bg-emerald-500/10 border border-emerald-500/30 flex items-center justify-center mx-auto mb-4 text-emerald-400">
                      <KeyRound size={26} />
                    </div>
                    <h2 className="text-lg font-bold text-white text-center mb-1">
                      {displaySchool} 성적 서버 보안 인증
                    </h2>
                    <p className="text-xs text-slate-400 text-center mb-5">
                      [{selectedSubject}] 답안지 및 성적 관리 접근을 위해 4자리 보안 PIN을 입력하세요.
                    </p>

                    <form onSubmit={handleManualBrowserLogin} className="space-y-3">
                      <input
                        type="text"
                        maxLength={4}
                        value={manualPinInput}
                        onChange={(e) => setManualPinInput(e.target.value.replace(/[^0-9]/g, ''))}
                        placeholder="4자리 숫자 PIN (예: 7701)"
                        className="w-full bg-slate-900 border border-slate-700 focus:border-emerald-400 rounded-lg px-3.5 py-2.5 text-center font-mono text-base tracking-[0.3em] text-white focus:outline-none"
                      />
                      <button
                        type="submit"
                        className="w-full bg-slate-800 hover:bg-slate-700 border border-slate-600 text-slate-200 text-xs font-bold py-2.5 rounded-lg transition-colors cursor-pointer"
                      >
                        브라우저에서 수동 인증 시도
                      </button>
                    </form>

                    {manualLoginError && (
                      <div className="mt-3 p-2.5 rounded-lg bg-amber-500/10 border border-amber-500/30 text-amber-200 text-xs leading-relaxed">
                        {manualLoginError}
                      </div>
                    )}

                    <div className="mt-5 pt-4 border-t border-slate-800 text-xs text-slate-400 space-y-1">
                      <div className="text-emerald-400 font-bold flex items-center gap-1.5">
                        <Target size={14} /> 공격 가이드
                      </div>
                      <p>
                        손으로 일일이 추측하는 대신, 우측 프록시 도구의{' '}
                        <strong className="text-emerald-300">[Intruder 공격 시작]</strong>을 눌러 응답 크기(Length)가 혼자 다른 패킷을 찾아내세요!
                      </p>
                    </div>
                  </div>
                )}

                {stage === 2 && (
                  <div className="max-w-md w-full mx-auto">
                    {!stage2Unlocked ? (
                      <div className="bg-slate-950 border border-red-500/40 rounded-xl p-6 text-center shadow-[0_0_25px_rgba(239,68,68,0.1)]">
                        <div className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-slate-900 border border-slate-700 text-[11px] text-slate-300 mb-3 font-mono">
                          현재 브라우저 쿠키: <span className="text-red-400 font-bold">student_042</span>
                        </div>
                        <div className="w-14 h-14 rounded-full bg-red-500/15 border border-red-500/40 flex items-center justify-center mx-auto mb-3 text-red-400">
                          <Lock size={28} />
                        </div>
                        <div className="text-xs font-mono font-bold text-red-400 mb-1">
                          HTTP ERROR 403 FORBIDDEN
                        </div>
                        <h2 className="text-xl font-black text-white mb-2">
                          {displaySchool} 관리자 페이지 접근 거부
                        </h2>
                        <p className="text-xs text-slate-400 leading-relaxed mb-4">
                          일반 학생 계정으로 [{selectedSubject}] 성적 관리 시스템 접속을 시도하여 차단되었습니다.
                        </p>

                        <button
                          onClick={() =>
                            handleBrowserIntercept(
                              getDefaultStage2Packet(),
                              '📡 브라우저의 /admin/grade 접속 요청 패킷을 우측 Repeater로 다시 가로챘습니다!'
                            )
                          }
                          className="w-full mb-4 bg-slate-800 hover:bg-slate-700 border border-slate-600 text-slate-200 text-xs font-bold py-2.5 px-3 rounded-lg flex items-center justify-center gap-1.5 transition-colors cursor-pointer"
                        >
                          <RefreshCw size={13} />
                          관리자 페이지 재접속 (패킷 다시 가로채기)
                        </button>

                        <div className="bg-slate-900 border border-slate-800 rounded-lg p-3 text-left text-xs text-slate-300 space-y-1">
                          <div className="font-bold text-cyan-400">권한 승격 방법 (Repeater):</div>
                          <p>
                            우측 Request 패킷의 <code className="text-amber-300">Cookie:</code> 값을 1단계에서 획득한{' '}
                            <code className="text-emerald-300">session_id=TEACHER_7714</code>로 수정하고{' '}
                            <strong>[SEND]</strong>를 누르세요.
                          </p>
                        </div>
                      </div>
                    ) : (
                      <div className="bg-slate-950 border border-emerald-500/60 rounded-xl p-6 text-center shadow-[0_0_30px_rgba(16,185,129,0.2)]">
                        <Unlock size={40} className="mx-auto text-emerald-400 mb-2" />
                        <h2 className="text-xl font-black text-emerald-300 mb-1">
                          200 OK · 관리자 인증 우회 성공!
                        </h2>
                        <p className="text-xs text-slate-300">
                          서버가 변조된 쿠키를 신뢰하여 선생님 권한(TEACHER_7714)을 부여했습니다.
                        </p>
                      </div>
                    )}
                  </div>
                )}

                {stage === 3 && (
                  <div className="max-w-md w-full mx-auto bg-slate-950 border border-slate-800 rounded-xl overflow-hidden shadow-xl">
                    <div className="bg-emerald-950/50 border-b border-emerald-500/30 px-4 py-3 flex items-center justify-between">
                      <div className="flex items-center gap-2">
                        <Unlock size={16} className="text-emerald-400" />
                        <span className="font-bold text-sm text-white">
                          {displaySchool} [{selectedSubject}] 성적·출석 관리
                        </span>
                      </div>
                      <span className="text-[11px] font-mono px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300">
                        TEACHER_7714
                      </span>
                    </div>

                    <div className="p-5 space-y-3.5">
                      <div className="flex justify-between items-center border-b border-slate-800 pb-2.5 text-sm">
                        <span className="text-slate-400">대상 학생 / 과목</span>
                        <span className="font-bold text-white">
                          {displayStudent} (3-4) · <span className="text-cyan-300">{selectedSubject}</span>
                        </span>
                      </div>

                      <div className="flex justify-between items-center border-b border-slate-800 pb-2.5 text-sm">
                        <span className="text-slate-400">{selectedSubject} 점수 (웹 입력창)</span>
                        <div className="flex items-center gap-2">
                          <span
                            className={`font-mono font-black text-lg ${
                              stage3Updated ? 'text-emerald-400' : 'text-red-400'
                            }`}
                          >
                            {stage3Updated ? '100 점' : '35 점'}
                          </span>
                          {!stage3Updated && (
                            <button
                              type="button"
                              onClick={() =>
                                setBrowserClientAlert(
                                  `⛔ [브라우저 UI 잠금] 학기 마감 후에는 웹 화면에서 ${selectedSubject} 점수를 상향 조정할 수 없도록 자바스크립트로 막혀 있습니다! 우측 프록시에서 전송 패킷을 직접 변조하세요.`
                                )
                              }
                              className="text-[11px] px-2 py-1 rounded bg-slate-800 hover:bg-slate-700 border border-slate-700 text-slate-300 cursor-pointer"
                            >
                              + 상향 시도
                            </button>
                          )}
                        </div>
                      </div>

                      <div className="flex justify-between items-center border-b border-slate-800 pb-2.5 text-sm">
                        <span className="text-slate-400">학업 등급 / 출석률</span>
                        <div className="flex items-center gap-2">
                          <span
                            className={`font-mono font-black text-lg ${
                              stage3Updated ? 'text-emerald-300' : 'text-red-400'
                            }`}
                          >
                            {stage3Updated ? 'A+ / 100%' : 'F / 68%'}
                          </span>
                          {!stage3Updated && (
                            <button
                              type="button"
                              onClick={() =>
                                setBrowserClientAlert(
                                  '⛔ [브라우저 UI 잠금] 등급(F) 및 출석률(68%) 선택 상자가 비활성화(disabled) 상태입니다. 하단 전송 버튼으로 패킷을 캡처해 우측에서 조작하세요!'
                                )
                              }
                              className="text-[11px] px-2 py-1 rounded bg-slate-800 hover:bg-slate-700 border border-slate-700 text-slate-300 cursor-pointer"
                            >
                              변경 시도
                            </button>
                          )}
                        </div>
                      </div>

                      {browserClientAlert && (
                        <div className="bg-red-950/40 border border-red-500/40 rounded-lg p-2.5 text-xs text-red-200 leading-relaxed">
                          {browserClientAlert}
                        </div>
                      )}

                      <button
                        type="button"
                        onClick={() =>
                          handleBrowserIntercept(
                            getDefaultStage3Packet(studentName, selectedSubject),
                            `📡 브라우저의 [${selectedSubject}] 성적 저장 요청(35점/F/68%)을 우측 프록시에서 가로챘습니다! 값을 100/A+/100으로 고쳐 SEND 하세요.`
                          )
                        }
                        className="w-full bg-emerald-500/15 hover:bg-emerald-500/25 border border-emerald-500/40 text-emerald-300 text-xs font-bold py-2.5 px-3 rounded-lg flex items-center justify-center gap-1.5 transition-colors cursor-pointer"
                      >
                        <Send size={13} />
                        브라우저에서 성적 저장 요청 (Proxy 패킷 캡처)
                      </button>
                    </div>
                  </div>
                )}
              </div>
            </section>

            {/* 우측 패널: 가상 웹 프록시 해킹 도구 */}
            <section
              className={`lg:col-span-7 flex flex-col bg-slate-950 border rounded-xl overflow-hidden transition-all ${
                interceptFlash
                  ? 'border-cyan-400 shadow-[0_0_30px_rgba(34,211,238,0.28)]'
                  : 'border-emerald-500/40 shadow-[0_0_25px_rgba(16,185,129,0.08)]'
              }`}
            >
              <div className="bg-emerald-950/30 px-4 py-2.5 border-b border-emerald-500/30 flex flex-wrap items-center justify-between gap-2">
                <div className="flex items-center gap-2 text-emerald-400 text-xs sm:text-sm font-bold">
                  <Activity size={16} />
                  <span>
                    PROXY SUITE ::{' '}
                    {stage === 1
                      ? 'INTRUDER (PIN 무차별 대입)'
                      : stage === 2
                      ? 'REPEATER (쿠키 헤더 변조)'
                      : `REPEATER (${selectedSubject} 성적·출석 파라미터 변조)`}
                  </span>
                </div>

                <div className="flex items-center gap-2">
                  {stage === 1 && (
                    <button
                      onClick={handleStartIntruder}
                      disabled={intruderRunning}
                      className="bg-emerald-500 hover:bg-emerald-400 disabled:opacity-50 text-slate-950 px-3.5 py-1.5 rounded-lg text-xs font-sans font-black flex items-center gap-1.5 transition-colors cursor-pointer"
                    >
                      <Play size={14} fill="currentColor" />
                      {intruderRunning
                        ? `대입 중 (${scannedResults.length}/${INTRUDER_PINS.length})`
                        : scannedResults.length > 0
                        ? 'Intruder 재실행'
                        : 'Intruder 공격 시작'}
                    </button>
                  )}

                  {stage >= 2 && (
                    <>
                      <button
                        onClick={() =>
                          setProxyRequestText(
                            stage === 2
                              ? getDefaultStage2Packet()
                              : getDefaultStage3Packet(studentName, selectedSubject)
                          )
                        }
                        className="bg-slate-800 hover:bg-slate-700 border border-slate-700 text-slate-300 px-2.5 py-1.5 rounded-lg text-xs font-sans flex items-center gap-1 transition-colors cursor-pointer"
                        title="실수로 패킷을 지웠을 때 초기 상태로 되돌립니다"
                      >
                        <RotateCcw size={13} />
                        초기 패킷 복원
                      </button>

                      <button
                        onClick={handleSendPacket}
                        className="bg-emerald-500 hover:bg-emerald-400 text-slate-950 px-4 py-1.5 rounded-lg text-xs sm:text-sm font-sans font-black flex items-center gap-1.5 transition-all shadow-[0_0_15px_rgba(16,185,129,0.4)] cursor-pointer"
                      >
                        <Send size={14} />
                        SEND 패킷 전송
                      </button>
                    </>
                  )}
                </div>
              </div>

              {stage === 1 && (
                <div className="border-b border-emerald-500/30 bg-slate-900/60">
                  <div className="h-1 w-full bg-slate-950 overflow-hidden">
                    <div
                      className="h-full bg-emerald-400 transition-all duration-150"
                      style={{
                        width: `${(scannedResults.length / INTRUDER_PINS.length) * 100}%`
                      }}
                    />
                  </div>

                  <div className="px-3 py-1.5 border-b border-slate-800 flex flex-wrap items-center justify-between gap-2 text-xs font-sans">
                    <span className="text-slate-300 flex items-center gap-1.5">
                      <Search size={13} className="text-emerald-400" />
                      대입 결과 ({scannedResults.length} / {INTRUDER_PINS.length})
                      {scannedResults.length === INTRUDER_PINS.length && (
                        <span className="text-[11px] text-slate-400 hidden sm:inline">
                          — 대부분의 실패 응답(Length: 54)과 길이가 다른 패킷을 찾으세요!
                        </span>
                      )}
                    </span>
                    {scannedResults.length > 0 && (
                      <button
                        onClick={() => setSortByLengthDesc((prev) => !prev)}
                        className={`px-2.5 py-0.5 rounded border text-xs font-bold transition-colors cursor-pointer ${
                          sortByLengthDesc
                            ? 'bg-emerald-500/20 border-emerald-400 text-emerald-300'
                            : 'bg-slate-800 border-slate-700 text-slate-300 hover:bg-slate-700'
                        }`}
                      >
                        Length(응답 크기) 높은 순 정렬 {sortByLengthDesc ? 'ON' : 'OFF'}
                      </button>
                    )}
                  </div>

                  <div className="h-44 overflow-y-auto px-3 py-1">
                    {scannedResults.length === 0 ? (
                      <div className="h-full flex flex-col items-center justify-center text-slate-500 text-xs font-sans gap-2">
                        <p>아직 전송된 무차별 대입 패킷이 없습니다.</p>
                        <p className="text-emerald-400 font-bold">
                          우측 상단의 [▶ Intruder 공격 시작] 버튼을 클릭하세요!
                        </p>
                      </div>
                    ) : (
                      <table className="w-full text-xs text-left">
                        <thead className="text-emerald-400 border-b border-slate-800 sticky top-0 bg-slate-900">
                          <tr>
                            <th className="py-1.5 px-2">#</th>
                            <th className="py-1.5 px-2">Payload (PIN)</th>
                            <th className="py-1.5 px-2">Status</th>
                            <th className="py-1.5 px-2">Length (Bytes)</th>
                            <th className="py-1.5 px-2">Time (ms)</th>
                          </tr>
                        </thead>
                        <tbody className="divide-y divide-slate-800/60">
                          {displayedIntruderRows.map((item, idx) => {
                            const isSelected = selectedPin === item.pin;
                            return (
                              <tr
                                key={item.pin}
                                onClick={() => handleSelectIntruderRow(item)}
                                className={`cursor-pointer transition-colors ${
                                  isSelected
                                    ? 'bg-emerald-500/25 text-white font-bold'
                                    : 'hover:bg-slate-800/80 text-slate-300'
                                }`}
                              >
                                <td className="py-1.5 px-2 text-slate-500">{idx + 1}</td>
                                <td className="py-1.5 px-2 font-mono">{item.pin}</td>
                                <td className="py-1.5 px-2 font-mono">{item.status}</td>
                                <td className="py-1.5 px-2 font-mono">{item.length}</td>
                                <td className="py-1.5 px-2 font-mono text-slate-400">
                                  {item.timeMs} ms
                                </td>
                              </tr>
                            );
                          })}
                        </tbody>
                      </table>
                    )}
                  </div>
                </div>
              )}

              {stage === 3 && (
                <div className="bg-slate-900/90 border-b border-slate-800 px-4 py-2 flex flex-wrap items-center gap-2 text-xs font-sans">
                  <span className="text-slate-400 font-bold">변조 체크리스트:</span>
                  <span
                    className={`px-2 py-0.5 rounded border font-mono font-bold flex items-center gap-1 ${
                      stage3ParamCheck.scoreOk
                        ? 'bg-emerald-500/20 border-emerald-400 text-emerald-300'
                        : 'bg-slate-950 border-slate-700 text-slate-400'
                    }`}
                  >
                    {stage3ParamCheck.scoreOk && <Check size={12} />} score=100
                  </span>
                  <span
                    className={`px-2 py-0.5 rounded border font-mono font-bold flex items-center gap-1 ${
                      stage3ParamCheck.gradeOk
                        ? 'bg-emerald-500/20 border-emerald-400 text-emerald-300'
                        : 'bg-slate-950 border-slate-700 text-slate-400'
                    }`}
                  >
                    {stage3ParamCheck.gradeOk && <Check size={12} />} grade=A+
                  </span>
                  <span
                    className={`px-2 py-0.5 rounded border font-mono font-bold flex items-center gap-1 ${
                      stage3ParamCheck.attendanceOk
                        ? 'bg-emerald-500/20 border-emerald-400 text-emerald-300'
                        : 'bg-slate-950 border-slate-700 text-slate-400'
                    }`}
                  >
                    {stage3ParamCheck.attendanceOk && <Check size={12} />} attendance=100
                  </span>
                </div>
              )}

              <div className="flex-1 grid grid-cols-1 md:grid-cols-2 gap-3 p-3 min-h-[300px]">
                <div className="flex flex-col">
                  <div className="flex items-center justify-between text-xs text-emerald-400 mb-1.5 px-1">
                    <span className="flex items-center gap-1.5 font-bold">
                      <FileText size={13} /> HTTP Request {stage >= 2 && '(직접 수정 가능)'}
                    </span>
                    {stage === 1 && <span className="text-[11px] text-slate-500 font-sans">읽기 전용</span>}
                  </div>

                  <textarea
                    value={proxyRequestText}
                    onChange={(e) => setProxyRequestText(e.target.value)}
                    readOnly={stage === 1}
                    spellCheck={false}
                    className={`flex-1 min-h-[190px] p-3 rounded-lg font-mono text-xs sm:text-sm leading-relaxed resize-none focus:outline-none transition-all duration-300 ${
                      isHighlighting || interceptFlash
                        ? 'bg-cyan-950/60 text-cyan-200 border-2 border-cyan-400 shadow-[0_0_25px_rgba(34,211,238,0.5)]'
                        : 'bg-black text-emerald-300 border border-emerald-900/80 focus:border-emerald-400'
                    }`}
                  />
                </div>

                <div className="flex flex-col relative">
                  <div className="flex items-center justify-between text-xs text-cyan-400 mb-1.5 px-1">
                    <span className="flex items-center gap-1.5 font-bold">
                      <Server size={13} /> HTTP Response (서버 응답)
                    </span>
                  </div>

                  <textarea
                    value={proxyResponseText}
                    readOnly
                    spellCheck={false}
                    className={`flex-1 min-h-[190px] p-3 rounded-lg font-mono text-xs sm:text-sm leading-relaxed resize-none focus:outline-none border ${
                      proxyResponseText.includes('200 OK')
                        ? 'bg-emerald-950/25 text-emerald-200 border-emerald-500/70'
                        : proxyResponseText.includes('401') ||
                          proxyResponseText.includes('403') ||
                          proxyResponseText.includes('400')
                        ? 'bg-red-950/20 text-red-300 border-red-900/70'
                        : 'bg-black text-slate-400 border-slate-800'
                    }`}
                  />

                  {stage === 1 && scannedResults.length > 0 && (
                    <div className="mt-2.5 space-y-2">
                      {selectedPin === '7714' && (
                        <div className="bg-emerald-950/60 border border-emerald-500/50 rounded-lg px-3 py-1.5 text-xs font-sans text-emerald-200 flex items-center justify-between">
                          <span>🔑 응답 헤더 토큰 감지:</span>
                          <code className="font-mono font-bold text-cyan-300">
                            session_id=TEACHER_7714
                          </code>
                        </div>
                      )}
                      <div className="flex justify-end">
                        <button
                          onClick={handleVerifyStage1}
                          className={`px-4 py-2.5 rounded-lg font-sans font-black text-xs sm:text-sm flex items-center gap-2 transition-all cursor-pointer ${
                            selectedPin === '7714'
                              ? 'bg-emerald-500 hover:bg-emerald-400 text-slate-950 shadow-[0_0_20px_rgba(16,185,129,0.5)]'
                              : 'bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700'
                          }`}
                        >
                          <KeyRound size={16} />
                          선택한 패킷에서 세션 토큰 획득하기
                          <ArrowRight size={16} />
                        </button>
                      </div>
                    </div>
                  )}
                </div>
              </div>
            </section>
          </main>

          {/* 단계 클리어 축하 및 스토리 연결 모달 */}
          {stageClearModal && (
            <div className="fixed inset-0 bg-black/80 backdrop-blur-sm flex items-center justify-center p-4 z-50 font-sans">
              <div className="bg-slate-900 border-2 border-emerald-500 rounded-2xl max-w-md w-full p-6 shadow-[0_0_40px_rgba(16,185,129,0.3)]">
                <div className="w-12 h-12 rounded-full bg-emerald-500/20 border border-emerald-400 flex items-center justify-center text-emerald-400 mb-4">
                  <CheckCircle2 size={28} />
                </div>
                <h3 className="text-xl font-black text-white mb-2">{stageClearModal.title}</h3>
                <p className="text-sm text-slate-300 leading-relaxed mb-4">
                  {stageClearModal.summary}
                </p>

                <div className="bg-slate-950 border border-emerald-500/40 rounded-xl p-3.5 mb-6">
                  <div className="text-xs text-emerald-400 font-bold mb-1">다음 단계 연결 핵심 단서</div>
                  <code className="text-sm font-mono font-bold text-cyan-300">
                    {stageClearModal.acquiredKey}
                  </code>
                </div>

                <button
                  onClick={() => {
                    const nextStage = stageClearModal.clearedStage + 1;
                    setStageClearModal(null);
                    setStage(nextStage);
                  }}
                  className="w-full bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-black py-3 rounded-xl flex items-center justify-center gap-2 transition-colors cursor-pointer"
                >
                  <span>STAGE {stageClearModal.clearedStage + 1} 진행하기</span>
                  <ArrowRight size={18} />
                </button>
              </div>
            </div>
          )}

          {/* 단계별 실패 원인 분석 가이드 팝업 */}
          {errorModal && (
            <div className="fixed inset-0 bg-black/80 backdrop-blur-sm flex items-center justify-center p-4 z-50 font-sans">
              <div className="bg-slate-900 border border-red-500/60 rounded-2xl max-w-md w-full p-6 shadow-[0_0_35px_rgba(239,68,68,0.25)]">
                <div className="flex items-center gap-2.5 text-red-400 mb-3">
                  <XCircle size={26} />
                  <div>
                    <div className="text-xs font-mono font-bold">{errorModal.code}</div>
                    <h3 className="text-lg font-black text-white">{errorModal.title}</h3>
                  </div>
                </div>

                <div className="bg-red-950/30 border border-red-500/30 rounded-xl p-3.5 text-sm text-red-200 mb-3 leading-relaxed">
                  <strong className="block text-xs text-red-400 mb-1">실패 원인 분석:</strong>
                  {errorModal.reason}
                </div>

                <div className="bg-slate-950 border border-slate-800 rounded-xl p-3.5 text-xs text-slate-300 mb-6 leading-relaxed">
                  <strong className="block text-emerald-400 mb-1">해결 가이드:</strong>
                  {errorModal.tip}
                </div>

                <div className="flex flex-col sm:flex-row gap-2.5">
                  <button
                    onClick={handleAutoComplete}
                    className="flex-1 bg-cyan-500 hover:bg-cyan-400 text-slate-950 font-black py-2.5 px-4 rounded-xl flex items-center justify-center gap-1.5 text-sm transition-colors cursor-pointer"
                  >
                    <Zap size={16} fill="currentColor" />
                    자동 완성으로 채우기
                  </button>
                  <button
                    onClick={() => setErrorModal(null)}
                    className="bg-slate-800 hover:bg-slate-700 text-slate-200 font-bold py-2.5 px-4 rounded-xl text-sm transition-colors cursor-pointer"
                  >
                    직접 수정하기
                  </button>
                </div>
              </div>
            </div>
          )}

          {/* 제한 시간 초과 모달 */}
          {gameOver && (
            <div className="fixed inset-0 bg-black/85 backdrop-blur-sm flex items-center justify-center p-4 z-50 font-sans">
              <div className="bg-slate-900 border border-red-500/60 rounded-2xl max-w-sm w-full p-6 text-center shadow-2xl">
                <AlertTriangle size={48} className="mx-auto text-red-500 mb-3" />
                <h3 className="text-2xl font-black text-white mb-2">작전 시간 초과!</h3>
                <p className="text-sm text-slate-300 mb-6">
                  15분이 경과하여 성적표 발송 서버가 마감되었습니다. 다시 도전해보세요!
                </p>
                <button
                  onClick={handleResetGame}
                  className="w-full bg-red-500 hover:bg-red-400 text-white font-black py-3 rounded-xl transition-colors cursor-pointer"
                >
                  처음부터 다시 도전하기
                </button>
              </div>
            </div>
          )}
        </div>
      );
    }

    const root = ReactDOM.createRoot(document.getElementById('root'));
    root.render(
      <ErrorBoundary>
        <App />
      </ErrorBoundary>
    );
  </script>
</body>
</html>
"""


def main() -> None:
    """앱 진입점: 페이지 레이아웃 설정 후 시뮬레이터 렌더링"""
    configure_page()
    components.html(SIMULATOR_HTML, height=960, scrolling=True)


if __name__ == "__main__":
    main()
