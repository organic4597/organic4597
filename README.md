<!-- FETCH:START -->
```text
$ profile-fetch

          ⢠⣤⣴⣦⢀⣠⣤⣀⡀         organic4597@github
      ⢀⣤⠤⢤⣄⣀⡬⣭⠾⠷⠶⣬⣙⢿⣷⣄      -----------------------------
    ⢀⡴⣫⡤⢤⠠⣽⣿⣿⣯⣤   ⠙⠈⠷⠙⣧     focus     AI security
    ⣼⡷⢋⣤⣬⣤⠉⠟⢿⣿⣿       ⠘⣧              Local inference
    ⣿⢡⡏       ⢸        ⢸              Network systems
    ⢉⣸        ⢸⡆⣇ ⣀    ⠛
   ⣰⣿⡟⠓⢶⡀  ⣀⣀⣀⠈⠳⠿⣦⣿⣦⠇⢰⣤⣩    lang      Rust, Python, C/C++
   ⣿⢸⡷⠛⢻⣇⡀⡾⠿⣤⡉⠻⡄⢀⣤⣹⣧⣄⡼⣿⠓              Swift, TypeScript
   ⠈⣿⣧⣴⠟⠉⠉⣧ ⠈⢷⢠⡟⢻⣿⡋⠻⣿⢗⡿     systems   Linux, Docker, K8s
    ⣷  ⣀⣀⡀⠈⠳⢶⠷⠛ ⠈⢣⣇⣠⡿⠛⠁     security  DLP, Falco, OPA
    ⠘⢧⡈⠋⠉⢻  ⠈⠁ ⣀⡀⣌⠋⠁
      ⠙⠷⣄⣀⣀⣠⡴⠶⠛⠉⢹⡇          [ selected work ]
      ⢀⣤⣬⣭⣽⠁   ⢀⣼⣧⡀         privacy   AI DLP Proxy
   ⢀⣤⠾⣻⠏ ⢾⡙⢦⣤⣤⣾⣿⢟⣫⡉⠳⣄       stream    StrokeSpan
 ⢀⡴⠋⠁⣰⠇   ⠻⠶⠶⠾⠋⠁⠈⠙⢿⣶⣌⣛⣦     voice     Local Meeting
⣴⣶⣧⣀⢠⡏             ⢈⠻⣿⣿     collab    SynaLogue
⠙⠳⠿⢿⣿ ⣴  ⢀⡀ ⣀ ⣤⡀  ⢠⡏ ⢸⣿
    ⡿ ⣿⣰⢏⡾⠁⣼⣽⣦⡏⣻⠄ ⣼  ⢸⣿⡆    [ public git ]
      ⠘⠋⠘⠓⠶⣿⠘⠙⣷⠋  ⢿⣠⡄ ⢸⣧⡀   repos 12  /  stars 6  /  forks 2
                   ⠿⣿⣿⣿⡾⠇
```
<!-- FETCH:END -->

[Obsecurity · 기술 블로그](https://blog.pyochang.online/)  /  [전체 저장소](https://github.com/organic4597?tab=repositories)

LLM에 보내기 전 민감정보를 가리고, Mac에서 회의 음성을 문자로 바꿉니다. iPad와 PC를 직접 연결하는 스트리밍 도구와 사람·AI 에이전트 협업 플랫폼도 만듭니다.

## Projects

**01 / [AI DLP Proxy](https://github.com/organic4597/ai-dlp-proxy)** · `Python`<br>
LLM API 요청의 민감정보를 탐지하고 가립니다. 규칙 기반 탐지와 선택형 로컬 언어 모델을 함께 사용합니다. [탐지 구조 ↗](https://github.com/organic4597/ai-dlp-proxy#아키텍처)

**02 / [StrokeSpan](https://github.com/organic4597/strokespan)** · `Rust` `Swift`<br>
PC 화면을 iPad로 보고 Apple Pencil로 그립니다. USB 또는 로컬 네트워크로 영상·입력·오디오를 주고받습니다. [프로토콜 ↗](https://github.com/organic4597/strokespan/blob/main/docs/wiki/Architecture-and-Protocol.md) · [다운로드 ↗](https://strokespan.pyochang.online/)

**03 / [Local Meeting](https://github.com/organic4597/obsidian-local-meeting)** · `Obsidian`<br>
Mac에서 한국어 회의를 녹음·전사하고 화자를 구분합니다. 회의록은 Obsidian에서 읽고 수정합니다. [10초 시연 ↗](https://organic4597.github.io/obsidian-local-meeting/?lang=ko#demo) · [다운로드 ↗](https://github.com/organic4597/obsidian-local-meeting/releases/latest)

**04 / [SynaLogue](https://github.com/organic4597/SynaLogue)** · `Rust` `PostgreSQL`<br>
사람과 AI 에이전트가 대화에서 작업을 만들고 Markdown 문서를 함께 검토하는 셀프호스팅 협업 플랫폼입니다. [설계 문서 ↗](https://github.com/organic4597/SynaLogue/blob/main/docs/architecture.md)

## Blog

<!-- BLOG:START -->
- [&#91;StrokeSpan 개발기 5&#93; '딱 봐도 AI가 만든 UI 같아요': 전 플랫폼 대수술과 SSO 탈출기](https://blog.pyochang.online/projects/strokespan/05-design-sso)
- [&#91;StrokeSpan 개발기 4&#93; '이거 프로토타입 수준인데요?' — 방화벽, 실종된 업데이트 버튼, 그리고 8배짜리 단위 버그](https://blog.pyochang.online/projects/strokespan/04-perf-firewall-vbv)
- [&#91;StrokeSpan 개발기 6&#93; 500ms의 함정과 진짜 UDP의 탄생 — 그리고 v0.7.5 정식 릴리스](https://blog.pyochang.online/projects/strokespan/06-udp-v075-release)
- [&#91;StrokeSpan 개발기 3&#93; JPEG야 고마웠다, 이제 헤어지자: 하드웨어 H.264/HEVC와 드라이버 지옥](https://blog.pyochang.online/projects/strokespan/03-hw-video-drivers)
- [&#91;StrokeSpan 개발기 1&#93; 첫날부터 커서가 깜빡였다: 2시간 만에 로그인 서버까지 붙인 광기](https://blog.pyochang.online/projects/strokespan/01-genesis-auth-usb)

[All posts ↗](https://blog.pyochang.online/)
<!-- BLOG:END -->

<sub>터미널 통계는 직접 관리하는 공개 저장소의 합계입니다. 포크·보관 처리한 저장소와 이 프로필 저장소는 제외하며, 블로그 RSS와 함께 매일 갱신합니다.</sub>
