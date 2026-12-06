"""Generate index.html (ko) and en/index.html from one template. Run: python build.py"""
from pathlib import Path

REL = "https://github.com/ChoiGyber/onemouse.dev/releases"
WIN = f"{REL}/latest/download/OneMouse-windows-x64.zip"
MAC = f"{REL}/latest/download/OneMouse-macos-arm64.zip"
APK = f"{REL}/latest/download/OneMouse-android.apk"
DL = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M6 11l6 6 6-6M4 21h16"/></svg>'

ICONS = {
    "edge": '<rect x="2" y="4" width="8" height="12" rx="1.5"/><rect x="14" y="4" width="8" height="12" rx="1.5"/><path d="M8 10h8M13 7l3 3-3 3"/>',
    "layout": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/><path d="M10 6.5h4M17.5 10v4"/>',
    "copy": '<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/>',
    "folder": '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M12 10v6M9 13l3 3 3-3"/>',
    "lock": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
    "kbd": '<rect x="2" y="6" width="20" height="12" rx="2"/><path d="M6 10h.01M10 10h.01M14 10h.01M18 10h.01M7 14h10"/>',
    "noacct": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0M3 3l18 18"/>',
    "direct": '<rect x="2" y="7" width="7" height="10" rx="1.5"/><rect x="15" y="7" width="7" height="10" rx="1.5"/><path d="M9 12h6M11.5 9.5 9 12l2.5 2.5M12.5 9.5 15 12l-2.5 2.5"/>',
    "devices": '<rect x="2" y="4" width="13" height="10" rx="1.5"/><path d="M6 18h5M8.5 14v4"/><rect x="17" y="8" width="5" height="12" rx="1.5"/>',
}

KO = dict(
    lang="ko", path="/", other_path="/en/", other_label="English",
    chat_open="1:1 문의", chat_title="OneMouse 고객 지원", chat_close="닫기",
    chat_hint="궁금한 점을 남겨 주세요. 같은 브라우저에서 답변을 확인할 수 있습니다.",
    chat_input="문의 내용", chat_send="보내기",
    title="OneMouse: 마우스 하나로 여러 컴퓨터를",
    desc="같은 네트워크의 Windows·Mac·Linux 컴퓨터와 Android 기기를 하나의 마우스와 키보드로 조작하는 앱. 화면 끝으로 커서를 밀면 옆 기기로 넘어갑니다. 회원가입과 중계 서버 없이 기기끼리 직접 연결합니다.",
    og_desc="마우스와 키보드 하나로 Windows·Mac·Linux·Android를 넘나드세요. 계정도 서버도 없습니다.",
    nav=("기능", "사용법", "지원 환경", "다운로드"),
    badge="Windows · macOS · Linux · Android · 계정·서버 없는 로컬 연결",
    h1='마우스 하나로<br><em>모든 컴퓨터를</em> 넘나드세요',
    lead="같은 네트워크에 있는 여러 컴퓨터와 Android 기기를 하나의 마우스와 키보드로 조작합니다. 커서를 화면 끝으로 밀면 옆에 놓인 기기로 입력이 그대로 넘어갑니다.",
    win_btn="Windows용 다운로드", mac_btn="Mac용 다운로드", how_btn="사용법 보기",
    hero_note="Windows 0.1.4 (64비트) · macOS 0.1.4 (Apple Silicon) · Android 앱 0.1.0",
    demo_aria="커서가 컴퓨터 세 대와 Android 태블릿 화면을 차례로 넘나드는 그림",
    demo_labels=("Windows · 메인 컴퓨터", "macOS · (1, 0)", "Linux · (2, 0)", "Android · (3, 0)"),
    why_h="계정도 서버도 없습니다",
    why_sub="onemouse.dev의 OneMouse는 책상 위 기기끼리만 직접 연결합니다.",
    why=[
        ("noacct", "계정이 없습니다", "회원가입도 로그인도 없습니다. 이메일이나 Google 계정을 연결하지 않고, 받아서 바로 씁니다."),
        ("direct", "서버를 거치지 않습니다", "마우스·키보드 입력과 클립보드, 파일이 같은 네트워크의 기기 사이를 직접 오갑니다. 중계 서버가 없어 인터넷 없이도 쓸 수 있고, 대신 다른 네트워크에 있는 기기와는 연결하지 않습니다."),
        ("devices", "Linux와 Android까지", "Windows·Mac에 더해 Linux(X11)도 메인·서브로 씁니다. Android는 기기에 앱을 설치하지 않고 조작하며, 컴퓨터 없이 Android 기기끼리 쓰는 앱도 있습니다."),
    ],
    why_note="onemouse.net과 Microsoft Store의 ‘OneMouse’는 이름만 같은, 관계없는 다른 프로그램입니다. 이 프로그램은 onemouse.dev에서만 배포합니다.",
    feat_h="책상 위 컴퓨터를 한 대처럼",
    feat_sub="KVM 스위치나 별도 계정 없이, 같은 Wi-Fi나 유선 LAN만 있으면 됩니다.",
    features=[
        ("edge", "화면 끝으로 넘어가기", "커서를 화면 가장자리로 밀면 배치해 둔 옆 컴퓨터로 마우스와 키보드 입력이 이동합니다."),
        ("layout", "끌어서 놓는 화면 배치", "‘책상 위 화면 배치’ 그림에서 기기를 끌어 놓으면 바로 적용됩니다. 여러 대를 가로·세로로 이어 붙일 수 있습니다."),
        ("copy", "복사해서 다른 컴퓨터에 붙여넣기", "한쪽에서 <kbd>Ctrl</kbd>+<kbd>C</kbd>로 파일을 복사하고 커서를 넘겨 <kbd>Ctrl</kbd>+<kbd>V</kbd>하면 그 파일이 붙습니다(합계 100MB까지)."),
        ("folder", "큰 파일과 폴더 전송", "창에 끌어다 놓거나 화면 끝의 띠에 놓으면 상대 컴퓨터로 보냅니다. 진행률·속도·남은 시간을 보여 주고 언제든 취소할 수 있습니다."),
        ("lock", "허용한 기기만 연결", "한 번 쓰면 폐기되는 연결 코드나 6자리 숫자 확인으로 짝을 맺고, 메인 컴퓨터에서 직접 허용해야 연결됩니다. 재접속 자격은 OS 자격 저장소에 보관합니다."),
        ("kbd", "Windows 키보드로 Mac 쓰기", "왼쪽 Ctrl·Alt는 Command로, 한/영 키는 Mac의 입력 소스 전환으로 바꿔 보냅니다. 익숙한 단축키를 그대로 쓰세요."),
    ],
    how_h="두 대 연결, 1분이면 끝",
    how_sub="두 컴퓨터를 같은 네트워크에 연결하고 양쪽에서 OneMouse를 실행하세요.",
    steps=[
        ("메인 컴퓨터에서 공유 시작", "마우스와 키보드가 연결된 컴퓨터에서 맨 위의 <b>메인 컴퓨터</b>를 고르고 <b>공유 시작</b>을 누릅니다. Windows에서 방화벽 안내가 뜨면 개인 네트워크를 허용하세요."),
        ("서브 컴퓨터에서 찾기", "다른 컴퓨터에서 <b>서브 컴퓨터</b>를 고르고 <b>주변에서 메인 컴퓨터 찾기</b>로 메인을 선택합니다. 찾지 못하는 네트워크라면 메인의 <b>연결 코드 만들기</b>로 만든 코드를 붙여 넣어도 됩니다."),
        ("숫자 확인 후 허용", "두 화면에 같은 6자리 숫자가 보이면 서브 컴퓨터에서 확인하고 메인 컴퓨터에서 <b>이 기기 허용</b>을 누릅니다. 한 번 연결한 기기는 다음부터 목록에서 바로 고를 수 있습니다."),
        ("화면 배치하고 넘어가기", "연결한 서브 컴퓨터는 메인 옆에 자동으로 놓입니다. 실제 자리와 다르면 배치 그림에서 끌어 옮긴 뒤, 그 방향 화면 끝으로 커서를 밀어 보세요."),
    ],
    keys=[
        ("<kbd>Ctrl</kbd> + <kbd>Alt</kbd> + <kbd>Esc</kbd>", "어디에 있든 메인 컴퓨터로 긴급 복귀합니다."),
        ("<b>화면 확인</b>", "각 모니터에 번호를 3초 동안 띄워 어느 화면인지 알려 줍니다."),
        ("<b>트레이로 최소화</b>", "창을 닫지 않고 공유를 유지한 채 숨깁니다."),
    ],
    plat_h="지원 환경", plat_sub="검증한 범위를 그대로 공개합니다.",
    plat_head=("환경", "역할", "상태"),
    platforms=[
        ("Windows 10 1809 이상 (64비트)", "메인 · 서브", "ok", "지원", "Windows 11에서 기동·자동 검사 완료"),
        ("macOS 12 이상 (Apple Silicon)", "메인 · 서브", "ok", "지원", "Developer ID 서명 · Apple 공증 완료. Intel Mac은 소스로 실행"),
        ("Linux (X11)", "메인 · 서브", "wip", "미리보기", "격리 환경에서 캡처·입력·긴급 복귀 확인, 소스로 실행"),
        ("Linux (Wayland)", "–", "no", "미지원", "감지되면 시작을 막습니다"),
        ("Android 8 이상", "서브 · 파일 주고받기", "ok", "지원", "기기에 앱 설치 없음. USB 디버깅으로 연결하고 이후 Wi-Fi로 전환 가능. 메인 컴퓨터에 adb 필요"),
        ("Android 앱 (Android 기기끼리)", "메인", "ok", "지원", "컴퓨터 없이 Android 기기에서 다른 Android 기기를 조작. 자동 검사·빌드 확인, 실제 기기 검증 전"),
    ],
    plat_note="Windows 로그인·잠금·UAC 화면과 관리자 권한 앱은 조작할 수 없습니다. Mac은 시스템 설정의 ‘손쉬운 사용’과 ‘입력 모니터링’ 권한이 필요합니다.",
    dl_h="지금 받아 보세요",
    dl_sub="설치 프로그램 없이 압축만 풀면 바로 실행됩니다. Python 등 따로 설치할 것이 없습니다.",
    dl_win="Windows (ZIP)", dl_mac="macOS · Apple Silicon (ZIP)", dl_android="Android 앱 (APK)",
    dl_notes=[
        "<b>0.1.4에서 바뀐 점:</b> 서브 컴퓨터가 메인에 보내는 포인터 위치 보고를 줄여, 빠른 마우스에서 가끔 늦게 따라오던 움직임을 줄였습니다. 두 컴퓨터를 모두 0.1.4로 올리면 적용되며, 0.1.3과도 그대로 연결됩니다. 새 버전이 나오면 알림 창이 뜨고, <b>설정 → 문의 보내기</b>로 지원팀에 바로 물어볼 수 있습니다. 복사한 그림은 공유 중에만 임시 파일로 만들며, 작은 노트북 화면에서도 설정 창의 닫기 단추가 보입니다. 0.1.3은 새 버전을 알려 주고, 0.1.2 이하는 직접 받아 주세요.",
        "<b>Windows:</b> 압축을 풀고 폴더 전체를 유지한 채 <b>OneMouse.exe</b>를 실행하세요. 코드 서명이 되어 있지 않아 SmartScreen 경고가 나오면 ‘추가 정보 → 실행’을 누르세요. 방화벽 허용은 실행 파일 경로마다 따로 적용되므로, 다른 폴더에 풀었다면 처음 공유할 때 개인 네트워크를 다시 허용하세요. 다른 컴퓨터에서 메인을 찾지 못하면 메인의 <b>설정 → 공유 진단</b>을 열어 보세요.",
        "<b>Mac:</b> 압축을 풀고 <b>OneMouse.app</b>을 응용 프로그램 폴더로 옮겨 실행하세요. 처음 실행한 뒤 ‘손쉬운 사용’과 ‘입력 모니터링’을 허용해야 합니다.",
        "<b>Android 기기를 컴퓨터에서 조작:</b> 기기에 앱을 설치하지 않습니다. USB 디버깅을 켠 기기(Android 8 이상)를 메인 컴퓨터에 케이블로 연결하고 <b>Android 기기 연결</b>을 누르세요. 메인 컴퓨터에 adb(Android Platform-Tools)가 있어야 하며, 한 번 연결한 뒤에는 같은 Wi-Fi에서 무선으로 바꿀 수 있습니다.",
        "<b>Android 앱(APK):</b> 컴퓨터 없이, Android 기기(메인, Android 8 이상)에 연결한 마우스·키보드로 다른 Android 기기(서브)를 조작하는 별도 앱입니다. Play 스토어에 없으므로 메인 기기에서 APK를 받아 열고, 처음이면 ‘출처를 알 수 없는 앱 설치’를 허용해 설치하세요. 서브에는 설치하지 않습니다. 서브(Android 11 이상)에서 <b>설정 → 개발자 옵션 → 무선 디버깅</b>을 켜고, 메인 앱의 <b>서브 추가</b>에 나온 QR 코드를 서브의 ‘QR 코드로 기기 페어링’으로 스캔한 뒤 <b>조작 시작</b>을 누르세요. 믿을 수 있는 같은 Wi-Fi에서만 쓰세요.",
    ],
    all_versions="모든 버전과 SHA-256 보기",
    footer="같은 네트워크 안의 기기끼리 직접 연결합니다.",
)

EN = dict(
    lang="en", path="/en/", other_path="/", other_label="한국어",
    chat_open="Chat with us", chat_title="OneMouse Support", chat_close="Close",
    chat_hint="Leave a message and come back in this browser to see our reply.",
    chat_input="Your message", chat_send="Send",
    title="OneMouse: One mouse for all your computers",
    desc="Control Windows, Mac and Linux computers and Android devices on the same network with a single mouse and keyboard. Push the cursor off the edge of the screen and it moves to the next device. No account and no relay server: devices connect directly.",
    og_desc="One mouse and keyboard across Windows, Mac, Linux and Android. No account, no server.",
    nav=("Features", "How it works", "Platforms", "Download"),
    badge="Windows · macOS · Linux · Android · No account, no server",
    h1='One mouse.<br><em>Every computer</em> on your desk.',
    lead="Control several computers and Android devices on the same network with a single mouse and keyboard. Push the cursor past the edge of the screen and your input moves straight to the device next to it.",
    win_btn="Download for Windows", mac_btn="Download for Mac", how_btn="How it works",
    hero_note="Windows 0.1.4 (64-bit) · macOS 0.1.4 (Apple Silicon) · Android app 0.1.0",
    demo_aria="A cursor moving across three computer screens and an Android tablet in turn",
    demo_labels=("Windows · Main", "macOS · (1, 0)", "Linux · (2, 0)", "Android · (3, 0)"),
    why_h="No account. No server.",
    why_sub="OneMouse from onemouse.dev connects the devices on your desk directly to each other.",
    why=[
        ("noacct", "No account", "No sign-up and no sign-in. You never link an email or a Google account. Download it and start."),
        ("direct", "Nothing goes through a server", "Mouse and keyboard input, clipboard and files travel directly between devices on the same network. There is no relay server, so it works without internet access. In return, it does not connect devices on different networks."),
        ("devices", "Linux and Android too", "Besides Windows and Mac, Linux (X11) works as main or secondary. Android devices are controlled without installing anything on them, and there is an app for Android-to-Android use with no computer."),
    ],
    why_note="onemouse.net and the ‘OneMouse’ app in the Microsoft Store are unrelated programs that share the name. This one is distributed only at onemouse.dev.",
    feat_h="All your computers, working as one",
    feat_sub="No KVM switch and no account. All you need is the same Wi-Fi or wired LAN.",
    features=[
        ("edge", "Cross screen edges", "Push the cursor to the edge of the screen and your mouse and keyboard move to the neighbouring computer you placed there."),
        ("layout", "Drag-and-drop layout", "Drag devices around the desk layout map and the change applies instantly. Chain several computers horizontally or vertically."),
        ("copy", "Copy here, paste there", "Copy a file with <kbd>Ctrl</kbd>+<kbd>C</kbd>, move the cursor over and press <kbd>Ctrl</kbd>+<kbd>V</kbd> to paste it on the other computer (up to 100 MB in total)."),
        ("folder", "Send large files and folders", "Drop files on the window or on the strip at the screen edge to send them. A progress bar shows speed and time left, and you can cancel at any time."),
        ("lock", "Only devices you approve", "Pair with a single-use pairing code or a 6-digit confirmation, then approve on the main computer. Reconnect credentials live in the OS credential store."),
        ("kbd", "Use a Mac from a Windows keyboard", "Left Ctrl and Alt become Command, and the Korean/English key switches the Mac's input source. Keep using the shortcuts you know."),
    ],
    how_h="Connect two computers in a minute",
    how_sub="Put both computers on the same network and run OneMouse on each.",
    steps=[
        ("Start sharing on the main computer", "On the computer with the mouse and keyboard, choose <b>Main</b> at the top and press <b>Start sharing</b>. If Windows asks about the firewall, allow private networks."),
        ("Find it from the secondary", "On the other computer choose <b>Secondary</b> and pick the main computer with <b>Find main computers nearby</b>. If discovery doesn't work on your network, paste a code made with <b>Create pairing code</b> on the main computer instead."),
        ("Confirm the code and approve", "When both screens show the same 6-digit number, confirm on the secondary and press <b>Allow this device</b> on the main computer. Paired devices reconnect straight from the list next time."),
        ("Arrange screens and move across", "A connected secondary is placed next to the main computer automatically. If that is not where it sits, drag it on the layout map, then push the cursor off that edge of the screen."),
    ],
    keys=[
        ("<kbd>Ctrl</kbd> + <kbd>Alt</kbd> + <kbd>Esc</kbd>", "Jump back to the main computer from anywhere."),
        ("<b>Identify screens</b>", "Shows a number on every monitor for 3 seconds so you can tell them apart."),
        ("<b>Minimize to tray</b>", "Hide the window while sharing keeps running."),
    ],
    plat_h="Platforms", plat_sub="Exactly what we have verified, nothing more.",
    plat_head=("Platform", "Role", "Status"),
    platforms=[
        ("Windows 10 1809 or later (64-bit)", "Main · Secondary", "ok", "Supported", "Launch and automated checks done on Windows 11"),
        ("macOS 12 or later (Apple Silicon)", "Main · Secondary", "ok", "Supported", "Developer ID signed and notarized by Apple. Intel Macs: run from source"),
        ("Linux (X11)", "Main · Secondary", "wip", "Preview", "Capture, injection and emergency return checked in an isolated session; run from source"),
        ("Linux (Wayland)", "–", "no", "Not supported", "Startup is blocked when detected"),
        ("Android 8 or later", "Secondary · File transfer", "ok", "Supported", "Nothing is installed on the device. Connect with USB debugging, then switch to Wi-Fi if you like. The main computer needs adb"),
        ("Android app (Android to Android)", "Main", "ok", "Supported", "Control another Android device from an Android device, no computer needed. Automated checks and build done; not yet verified on real devices"),
    ],
    plat_note="Windows sign-in, lock and UAC screens and apps running as administrator cannot be controlled. On a Mac, allow Accessibility and Input Monitoring in System Settings.",
    dl_h="Get OneMouse",
    dl_sub="No installer. Unzip and run. Nothing else to install, not even Python.",
    dl_win="Windows (ZIP)", dl_mac="macOS · Apple Silicon (ZIP)", dl_android="Android app (APK)",
    dl_notes=[
        "<b>What's new in 0.1.4:</b> the secondary sends fewer pointer position reports to the main computer, so the pointer lags behind a fast mouse less often. Update both computers to 0.1.4 to get it; 0.1.4 still connects to 0.1.3. A window now tells you when a new version is out, and <b>Settings → Contact support</b> sends a question straight to us. A copied picture is turned into a temporary file only while sharing, and the Close button of Settings stays visible on small laptop screens. 0.1.3 tells you about this update; for 0.1.2 and earlier, download it yourself.",
        "<b>Windows:</b> Unzip, keep the whole folder together and run <b>OneMouse.exe</b>. The build isn't code-signed yet, so if SmartScreen appears choose ‘More info → Run anyway’. Firewall permission applies to each executable path, so if you unzipped to a different folder, allow private networks again the first time you share. If other computers can't find the main computer, open <b>Settings → Sharing check</b> on it.",
        "<b>Mac:</b> Unzip, move <b>OneMouse.app</b> to Applications and open it. After the first launch, allow Accessibility and Input Monitoring.",
        "<b>Controlling an Android device from a computer:</b> Nothing is installed on the device. Plug a device with USB debugging on (Android 8 or later) into the main computer and press <b>Connect Android</b>. The main computer needs adb (Android Platform-Tools). After the first connection you can switch to wireless on the same Wi-Fi.",
        "<b>Android app (APK):</b> A separate app that controls another Android device (the secondary) with a mouse and keyboard plugged into an Android device (the main, Android 8 or later), no computer needed. It is not on the Play Store: download the APK on the main device, open it and, the first time, allow installing unknown apps. Nothing is installed on the secondary. On the secondary (Android 11 or later) turn on <b>Settings → Developer options → Wireless debugging</b>, scan the QR code shown by <b>Add Secondary</b> in the app using ‘Pair device with QR code’, then press <b>Start control</b>. Use it only on a Wi-Fi network you trust.",
    ],
    all_versions="All versions and SHA-256 checksums",
    footer="Devices connect directly to each other on your local network.",
)


def page(t):
    feats = "\n".join(
        f'''        <div class="card">
          <div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[i]}</svg></div>
          <h3>{h}</h3>
          <p>{p}</p>
        </div>''' for i, h, p in t["features"])
    why = "\n".join(
        f'''        <div class="card">
          <div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[i]}</svg></div>
          <h3>{h}</h3>
          <p>{p}</p>
        </div>''' for i, h, p in t["why"])
    steps = "\n".join(f'        <li><div><b>{h}</b><span>{p}</span></div></li>' for h, p in t["steps"])
    keys = "\n".join(f'        <div>{k}<br><span>{v}</span></div>' for k, v in t["keys"])
    rows = "\n".join(f'            <tr><td>{a}</td><td>{b}</td><td><span class="{c}">{d}</span> · {e}</td></tr>' for a, b, c, d, e in t["platforms"])
    notes = "\n".join(f'        <p class="note">{n}</p>' for n in t["dl_notes"])
    labels = t["demo_labels"]
    monitors = [f"""        <g>
          <rect class="screen" x="{x}" y="40" width="200" height="132" rx="10"/>
          <rect class="screen-in" x="{x+11}" y="51" width="178" height="110" rx="5"/>
          <rect class="stand" x="{x+84}" y="174" width="32" height="20"/><rect class="stand" x="{x+62}" y="192" width="76" height="6" rx="3"/>
          <text class="label" x="{x+100}" y="232">{labels[n]}</text>
        </g>""" for n, x in enumerate((20, 269, 518))]
    tablet = f"""        <g>
          <rect class="screen" x="767" y="24" width="112" height="164" rx="14"/>
          <rect class="screen-in" x="776" y="38" width="94" height="136" rx="5"/>
          <circle class="stand" cx="823" cy="31" r="2.5"/>
          <text class="label" x="823" y="232">{labels[3]}</text>
        </g>"""
    screens = "\n".join(monitors + [tablet])
    n = t["nav"]
    return f'''<!doctype html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<link rel="canonical" href="https://onemouse.dev{t["path"]}">
<link rel="alternate" hreflang="ko" href="https://onemouse.dev/">
<link rel="alternate" hreflang="en" href="https://onemouse.dev/en/">
<link rel="alternate" hreflang="x-default" href="https://onemouse.dev/en/">
<meta property="og:title" content="OneMouse">
<meta property="og:description" content="{t["og_desc"]}">
<meta property="og:url" content="https://onemouse.dev{t["path"]}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://onemouse.dev/icon.png">
<meta name="theme-color" content="#d9361b">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="/icon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://cdn.jsdelivr.net">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="/style.css?v=3">
<link rel="stylesheet" href="/support.css">
<script src="/support.js" defer></script>
<script>
  // First visit only: send non-Korean browsers on "/" to English. An explicit language choice is remembered.
  (function () {{
    try {{
      var saved = localStorage.getItem("om-lang");
      var here = "{t["lang"]}";
      if (saved && saved !== here) {{ location.replace(saved === "en" ? "/en/" : "/"); return; }}
      if (!saved && here === "ko" && !/^ko\\b/i.test(navigator.language || "")) location.replace("/en/");
    }} catch (e) {{}}
  }})();
</script>
</head>
<body>

<header>
  <div class="wrap">
    <a class="logo" href="{t["path"]}"><img src="/icon.png" width="30" height="30" alt="" style="border-radius:7px">OneMouse</a>
    <nav>
      <a href="#features">{n[0]}</a>
      <a href="#how">{n[1]}</a>
      <a href="#platforms">{n[2]}</a>
      <a href="#download">{n[3]}</a>
      <a class="lang" href="{t["other_path"]}" hreflang="{"en" if t["lang"] == "ko" else "ko"}" onclick="try{{localStorage.setItem('om-lang','{"en" if t["lang"] == "ko" else "ko"}')}}catch(e){{}}">{t["other_label"]}</a>
    </nav>
  </div>
</header>

<main>
  <div class="wrap hero">
    <span class="badge">{t["badge"]}</span>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <div class="cta">
      <a class="btn primary" id="dl-win" href="{WIN}">{DL} {t["win_btn"]}</a>
      <a class="btn" id="dl-mac" href="{MAC}">{DL} {t["mac_btn"]}</a>
      <a class="btn" href="#how">{t["how_btn"]}</a>
    </div>
    <p class="note">{t["hero_note"]}</p>

    <div class="demo" aria-label="{t["demo_aria"]}">
      <svg viewBox="0 0 900 250" role="img">
{screens}
        <path class="cursor" d="M0 0 L0 22 L6 16 L10 26 L14 24 L10 14 L18 14 Z"/>
      </svg>
    </div>
  </div>

  <section id="why" class="alt">
    <div class="wrap">
      <h2>{t["why_h"]}</h2>
      <p class="sub">{t["why_sub"]}</p>
      <div class="grid">
{why}
      </div>
      <p class="note" style="text-align:left">{t["why_note"]}</p>
    </div>
  </section>

  <section id="features">
    <div class="wrap">
      <h2>{t["feat_h"]}</h2>
      <p class="sub">{t["feat_sub"]}</p>
      <div class="grid">
{feats}
      </div>
    </div>
  </section>

  <section id="how" class="alt">
    <div class="wrap">
      <h2>{t["how_h"]}</h2>
      <p class="sub">{t["how_sub"]}</p>
      <ol class="steps">
{steps}
      </ol>
      <div class="keys">
{keys}
      </div>
    </div>
  </section>

  <section id="platforms">
    <div class="wrap">
      <h2>{t["plat_h"]}</h2>
      <p class="sub">{t["plat_sub"]}</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>{t["plat_head"][0]}</th><th>{t["plat_head"][1]}</th><th>{t["plat_head"][2]}</th></tr></thead>
          <tbody>
{rows}
          </tbody>
        </table>
      </div>
      <p class="note" style="text-align:left">{t["plat_note"]}</p>
    </div>
  </section>

  <section id="download" class="alt">
    <div class="wrap" style="text-align:center">
      <h2>{t["dl_h"]}</h2>
      <p class="sub">{t["dl_sub"]}</p>
      <div class="cta">
        <a class="btn primary" href="{WIN}">{DL} {t["dl_win"]}</a>
        <a class="btn primary" href="{MAC}">{DL} {t["dl_mac"]}</a>
        <a class="btn" href="{APK}">{DL} {t["dl_android"]}</a>
      </div>
      <div style="max-width:720px;margin:24px auto 0;text-align:left">
{notes}
        <p class="note"><a href="{REL}">{t["all_versions"]}</a></p>
      </div>
    </div>
  </section>
</main>

<footer>
  <div class="wrap">
    <span>© 2026 OneMouse</span>
    <span>{t["footer"]}</span>
  </div>
</footer>

<aside class="support" aria-label="{t["chat_title"]}">
  <button id="support-open" type="button" aria-expanded="false" aria-controls="support-panel" hidden>
    <svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H8l-5 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>
    {t["chat_open"]}
  </button>
  <div id="support-panel" role="dialog" aria-labelledby="support-title" hidden>
    <div class="support-heading">
      <strong id="support-title">{t["chat_title"]}</strong>
      <button type="button" id="support-close" aria-label="{t["chat_close"]}">×</button>
    </div>
    <p class="support-hint">{t["chat_hint"]}</p>
    <div id="support-log" role="log" aria-label="{t["chat_title"]}" tabindex="0"></div>
    <p id="support-status" role="status"></p>
    <form id="support-form">
      <input id="support-input" type="text" maxlength="1000" autocomplete="off" aria-label="{t["chat_input"]}" placeholder="{t["chat_input"]}" required>
      <button id="support-send" type="submit" disabled>{t["chat_send"]}</button>
    </form>
  </div>
</aside>

<script>
  // Highlight the download button for the visitor's OS.
  if (/Mac/i.test(navigator.platform || navigator.userAgent) && !/iPhone|iPad/i.test(navigator.userAgent)) {{
    document.getElementById("dl-mac").classList.add("primary");
    document.getElementById("dl-win").classList.remove("primary");
  }}
</script>
</body>
</html>
'''


root = Path(__file__).parent
(root / "index.html").write_text(page(KO), encoding="utf-8")
(root / "en").mkdir(exist_ok=True)
(root / "en" / "index.html").write_text(page(EN), encoding="utf-8")
print("built")
