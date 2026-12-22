<!-- FETCH:START -->
<table>
<tr>
<td width="45%" align="center" valign="middle">
<img src="https://raw.githubusercontent.com/organic4597/organic4597/main/assets/portrait.svg" width="350" alt="안경과 청색 눈물 한 방울을 고정폭 문자로 표현한 인광 초상화">
</td>
<td width="55%" valign="middle">
<pre>organic4597@obsecurity:~$ whoami
pyochangwoo / Information Security
defensive security engineering

$ cat lab/focus
runtime    Linux / eBPF / Falco
policy     Kubernetes / OPA
boundary   network / Zero Trust
privacy    DLP / on-device AI

$ ls lab/projects
ai-dlp-proxy    LLM data protection
strokespan      iPad-PC streaming
local-meeting   on-device speech
synalogue       self-hosted workspace

$ cat public.stats
projects   12
stars      6
forks      2</pre>
</td>
</tr>
</table>
<!-- FETCH:END -->

[기술 블로그](https://blog.pyochang.online/) · [공개 저장소](https://github.com/organic4597?tab=repositories) · [초상화 문자 원본](assets/portrait.txt)

정보보안학을 전공하며 **데이터가 어디로 나가고, 시스템 안에 어떤 흔적이 남는지** 살펴봅니다. LLM에 요청을 보내기 직전 개인정보를 가리는 프록시를 만들었고, 회의 음성은 기기 안에서 전사해 외부로 보내지 않아도 되도록 했습니다. 클라우드 환경에서는 Linux 런타임 이벤트를 보는 Falco와 접근 정책을 다루는 OPA를 실험합니다.

## Projects

**01 / [AI DLP Proxy](https://github.com/organic4597/ai-dlp-proxy)** · `Python` `mitmproxy`<br>
LLM 요청이 외부 서비스에 도달하기 전에 민감정보를 찾고 마스킹합니다. 요청을 해석하는 프록시와 탐지 엔진은 Unix 소켓으로 분리했습니다. 정형 식별자는 규칙으로 찾고, 문맥이 필요한 경우에는 로컬 소형 언어 모델을 선택해 사용합니다. [탐지 구조 ↗](https://github.com/organic4597/ai-dlp-proxy#아키텍처)

**02 / [StrokeSpan](https://github.com/organic4597/strokespan)** · `Rust` `Swift`<br>
PC 화면을 iPad로 보내고 Apple Pencil 입력을 PC로 돌려보냅니다. USB 또는 로컬 네트워크를 사용하며, 하드웨어 영상 인코딩과 혼잡 시 전송률 조절로 필기 중 화면이 밀리는 문제를 다룹니다. [전송 구조 ↗](https://github.com/organic4597/strokespan/blob/main/docs/wiki/Architecture-and-Protocol.md) · [다운로드 ↗](https://strokespan.pyochang.online/)

**03 / [Local Meeting](https://github.com/organic4597/obsidian-local-meeting)** · `Obsidian` `Local AI`<br>
한국어 회의를 Mac에서 녹음·전사하고, 화자와 발언 시점을 Obsidian 회의록에 연결합니다. 외부 AI 요약은 선택 사항이라 음성을 전사하는 과정에 외부 서비스가 필요하지 않습니다. [10초 시연 ↗](https://organic4597.github.io/obsidian-local-meeting/?lang=ko#demo) · [다운로드 ↗](https://github.com/organic4597/obsidian-local-meeting/releases/latest)

**04 / [SynaLogue](https://github.com/organic4597/SynaLogue)** · `Rust` `PostgreSQL`<br>
사람과 AI 에이전트가 같은 작업 공간에서 대화를 작업으로 바꾸고 Markdown 문서를 함께 검토합니다. 문서 수정은 버전과 편집 임대로 관리하고, 에이전트에는 MCP로 작업을 인계하는 셀프호스팅 플랫폼입니다. [설계 문서 ↗](https://github.com/organic4597/SynaLogue/blob/main/docs/architecture.md)

## Lab notes

<!-- BLOG:START -->
- [&#91;StrokeSpan 개발기 5&#93; '딱 봐도 AI가 만든 UI 같아요': 전 플랫폼 대수술과 SSO 탈출기](https://blog.pyochang.online/projects/strokespan/05-design-sso)
- [&#91;StrokeSpan 개발기 4&#93; '이거 프로토타입 수준인데요?' — 방화벽, 실종된 업데이트 버튼, 그리고 8배짜리 단위 버그](https://blog.pyochang.online/projects/strokespan/04-perf-firewall-vbv)
- [&#91;StrokeSpan 개발기 6&#93; 500ms의 함정과 진짜 UDP의 탄생 — 그리고 v0.7.5 정식 릴리스](https://blog.pyochang.online/projects/strokespan/06-udp-v075-release)
- [&#91;StrokeSpan 개발기 3&#93; JPEG야 고마웠다, 이제 헤어지자: 하드웨어 H.264/HEVC와 드라이버 지옥](https://blog.pyochang.online/projects/strokespan/03-hw-video-drivers)
- [&#91;StrokeSpan 개발기 1&#93; 첫날부터 커서가 깜빡였다: 2시간 만에 로그인 서버까지 붙인 광기](https://blog.pyochang.online/projects/strokespan/01-genesis-auth-usb)

[All posts ↗](https://blog.pyochang.online/)
<!-- BLOG:END -->

<sub>터미널 통계는 직접 관리하는 공개 저장소의 합계입니다. 포크·보관 처리한 저장소와 이 프로필 저장소는 제외하며, 블로그 RSS와 함께 매일 갱신합니다.</sub>
