# ASJ 웨이크보드 웹게임

## 개인 프로젝트 운영

- ASJ 메인세션에서 이어가는 개인용 3D 웨이크보드 게임입니다. 기본 Mac의 게임 전용 폴더는
  `~/Repository/wake-ride`입니다. 코드는 [개인 GitHub 비공개 저장소](https://github.com/jongsunP/wake-ride) `main`에서 보고
  상용과 V2 개발판은 개인 ChatGPT Sites에서 독립적으로 배포합니다. 최신 사용자 지시로 앞으로 모델과 자세 디테일은 개발 V2의 인체 모델 기준으로 조정하고, 마네킹도 일시정지 → 내 설정 → 성별에서 남성·여성과 함께 고르는 정식 캐릭터로 유지합니다. 상용 기준은 v63 · MPFB이고 개발 V2는 v64 · MPFB입니다. 남성·여성·마네킹이 같은 자세와 핸들 경로를 공유합니다. 외형·체격에 따른 표면과 크기 보정 및 마네킹 배경만 구별합니다. 사용자가 명시적으로 상용 전환을 요청할 때만 올립니다.
  기본판은 `appgprj_6b2cd2df79fc8191b0b1c82b131e18e5`, V2는 `appgprj_6b2d26f0cf7481918311bfcdce778b81`입니다.
- **배포마다 ASJ 기록**. 개발 또는 공개 게임을 배포할 때마다, 별도 요청이 없어도 아래 관찰 기준과 해당 버전 기록에 ASJ가 활용할 동작 단서, 예외, 검증 범위와 실제 영상에서 확인할 점을 남깁니다. 새 분석 단서가 없으면 그 사실과 변경의 성격만 간단히 적습니다. 게임용 수치와 합성 검증은 실사 검증과 분리합니다.
- 계정명은 유지합니다. 공개 주소에 포함되는 계정명은 사용자가 허용했습니다.
- [공개 게임](https://wake-ride.parkjongsunfrankie.chatgpt.site)에는 게임만 배포합니다.
  ASJ 원본, 분석 기능, 계정, 영상, 회사 자료는 제외합니다. 게임은 로그인 없이 실행되고
  새로고침 시 기록을 초기화합니다. 내부 프로젝트명 ASJ는 v26부터 게임, 도크, 탭, 사이트 제목에서 숨깁니다.
  닉네임 SUWONJSPARK88과 개발자 이름·문구는 일시정지 메뉴에서만 표시합니다.
- v26부터 배경은 멜버른 야라강의 대회 수변을 참고합니다. 한국 프로 선수 분위기와 실제 대회용 인보트, 수면과 선수 동작을 살립니다.
  장비는 차분한 색으로 유지하고 물안경, 유원지 장식, 중계진은 넣지 않습니다.
  스탠스와 선수 장비는 게임에서 설정하며, 추후 장소 설정과 앱 출시를 검토합니다. 영상 분석은 별도 과제입니다.

## ASJ 영상 분석용 웨이크보드 관찰 기준

사용자가 설명한 실전 동작을 다음 분석 설계와 영상 라벨 검토에 재사용합니다. v41의 텐트럼 정렬 설명은 아래 내용이 대체합니다. 게임의 각도, 시간, 거리, 입력 보조는 연출과 조작성에 맞춘 값입니다. 실측 판정 임계값으로 옮기지 않습니다.

1. **좌표와 순서**. 배의 선미를 12시, 선수를 6시로 둡니다. 먼저 촬영 시점·좌우 반전·현재 앞발(레귤러/구피와 스위치 구분), 복귀 방향과 HS/TS를 기록합니다. 배 방향, 사선 웨이크의 접선, 실제 이동 궤적, 데크의 노즈·테일과 발끝·뒤꿈치 쪽, 라이더의 어깨·골반·가슴 정면을 따로 봅니다. 접근 → 엣지 전환과 팝 → 신체 회전 → 추가 스핀·그랩·핸들 패스 → 착수와 주행 복귀를 연속 프레임으로 봅니다.
2. **기본 주행(BBP)**. 덕 스탠스에서 앞무릎은 노즈 쪽으로 조금 더 펴고 뒷무릎을 부드럽게 굽혀 뒷발에 체중을 싣습니다. 양발 간격은 그대로 두고 무릎은 조금 모읍니다. 테일이 더 잠기고 노즈는 살짝 들립니다. 다운과 착지에서 무릎을 양옆으로 벌리지 않고 하중이 걸리는 엣지 쪽으로 함께 굽힙니다. 공중 기술에는 이 기본 자세를 강제하지 않습니다.
   - 슬라럼과 복귀 어프로치는 구분합니다. 진행하는 엣지는 현재 앞발과 실제 이동 방향으로 확인합니다. ‘준비!’ 때 바뀌는 기술표는 복귀 예정 엣지입니다. 슬라럼은 원스키처럼 수면에서 배보다 앞으로 가속하며 나가는 동작입니다. 데크가 먼저 움직이고, 골반과 어깨는 같은 쪽을 향해 줄에 맞서 버팁니다. 토사이드로 나갈 때는 상체를 닫고 진행 방향을 봅니다. 힐사이드로 나갈 때만 배와 진행 방향 사이를 봅니다.
   - ‘준비!’ 시점에는 진행 방향, 이후 방향 전환 때는 배 쪽을 확인합니다. 복귀는 견인에 맞춰 웨이크를 보는 보드 어프로치입니다. 토사이드 **복귀 다운**에서만 골반을 테일 쪽으로 더 돌리고 뒷어깨를 살짝 열어 가슴과 허리에 비틀림이 남습니다. 보트에서 등이 약간 보입니다. 핸들은 허리 가까이, 굽은 팔꿈치는 옆구리 근처에 둡니다. 핸들 패스와 그랩 등 기술 고유 자세는 따로 봅니다. 위 설명은 사용자가 제시한 관찰 기준으로, 실제 영상에서 속도를 일정한 수치로 판정하지 않습니다.
3. **HS Tantrum과 TS Back Roll**. 사용자가 든 트릭킹·아크로바틱 제자리 백플립은 초반의 상향 도약을, 높이뛰기 배면뛰기는 공중 중반의 모양을 뜻합니다. 이륙 직전부터 머리·가슴을 먼저 뒤로 던지거나 허리를 과신전하는 모습은 사용자가 지적한 초보자 오류입니다. 회전은 이륙에서 이어지며, 위로 솟아 무릎과 데크가 함께 올라온 뒤 가슴과 골반이 열리고 두 발이 함께 넘어갑니다. 일반 백플립처럼 완전히 접거나 노즈부터 넘기지 않습니다.
   - 힐사이드 텐트럼은 팝 직전 엣지 전환과 뒷손 해제, 데크가 배의 길이 방향으로 정렬되는 흐름을 봅니다. 노즈가 선수 6시, 테일이 선미 12시를 향하는 느낌입니다. HS Front Flip은 노즈 쪽 앞어깨를 낮추고 테일이 노즈를 넘어갑니다.
   - 토사이드 백롤은 토 엣지로 웨이크 끝까지 올라가며 몸을 위로 폅니다. 게임에서는 양손을 유지하다 이륙 후 뒷손을 엽니다. 실제 선수는 양손을 유지할 수도 있어 이 단서 하나로 기술을 확정하지 않습니다.
   - 분석 시 진입 엣지와 스탠스부터 확인하고 립, 초기 상승, 공중 중반, 착수의 연속 프레임에서 머리·흉곽·골반과 양발의 순서를 봅니다. 단일 프레임의 배면 모양만으로 자세의 질을 판정하지 않습니다. 추가 그랩과 스핀은 구분합니다. [Loopkicks의 백턱 오류](https://www.loopkickstricking.com/blog/2-common-back-tuck-mistakes)와 [국내 뒤공중돌기 연구](https://kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART001621900)는 팝의 참고 자료입니다. 웨이크보드별 차이는 [Tantrum](https://www.wakeboardingmag.com/blog/how-to/higher-learning-wakeboarding/2000/04/02/problem-solvertantrum/)과 [Toeside Inverts](https://www.wakeboardingmag.com/blog/how-to/higher-learning-wakeboarding/2015/10/02/how-to-toeside-inverts/)를 참고합니다. 게임 각도와 시간은 분석의 실측 임계값으로 쓰지 않습니다.
4. **TS Front Roll**. 사람 기준 정면 앞구르기. 턱과 가슴이 먼저 말리고 골반과 무릎, 데크가 뒤따릅니다. 사선 웨이크와 몸이 열린 각도 때문에 관찰 시점에 따라 약간 노즈 쪽으로 넘어가는 듯 보여도 데크 궤적만으로 Front Flip이라 판정하지 않습니다. Scarecrow는 같은 바탕에 FS 180°, Crow Mobe는 FS 360°가 겹칩니다. 공통 몸동작과 추가 회전을 따로 관찰합니다.
   - v56에서 사용자가 지정한 기본형은 TS Front Roll과 Scarecrow 모두 공중에서 양손으로 그립을 유지합니다. 무릎을 접을 때 가로 그립도 가슴 쪽으로 당겨집니다. ASJ 관찰 후보는 팝·말아 들어가는 구간·정점·착수 직전 각각의 좌우 손과 핸들 접촉, 그립의 가슴 대비 높이, 회전량과 착지 스탠스입니다.
   - 기술명은 손 모양 하나로 확정하지 않습니다. 그랩은 한 손이 데크로 이동하는지, 패스는 지지하는 손이 바뀌는지, 랩은 이륙 전부터 줄이 몸 뒤로 가는지 구분합니다. Crow Mobe는 중간까지 Scarecrow와 비슷해도 추가 회전과 핸들 이동을 끝까지 확인합니다. 손·삼각부가 몸에 가리면 미확인으로 둡니다. 게임의 손 간격, 팔 길이, 근육 표현, 웨이크 점선과 준비 색은 분석 판정값에서 제외합니다.
5. **활강과 착지**. Raley, Batwing, Hoochie Glide, Blind Judge, Hoochie to Blind는 강한 진입, 몸이 길게 펴지는 시기, 정점 이후 활강, 다리 회수와 착지 위치를 함께 봅니다. 비거리만으로 판정하지 않습니다. 착수는 착지 스탠스와 수면 경사, 뒷발에서 앞발로 넘어가는 하중, 기본 자세로의 복귀를 봅니다.
6. **로프와 핸들**. 메인 로프, 삼각 연결부(브라이들) 양쪽, 손에 쥐는 가로 그립을 구분합니다. 그립에 닿는 손과 떨어지는 손, 패스 전후와 가림 여부를 기록합니다. 게임 장비의 색상은 실제 영상 분류의 조건이 아닙니다.
7. **다음 검증**. [세계 대회](https://www.youtube.com/watch?v=YXXwGZxmmFk)·[한국 대회](https://www.youtube.com/watch?v=Z37jTTPVIJ8)는 전체 경기의 동작 참고용입니다. ASJ 재개 시 여러 실제 영상에서 좌우 스탠스, 카메라별로 위 단서가 관찰되는지 먼저 대조합니다. 가리거나 이륙이 안 보이는 경우 불확실성을 남깁니다. 이번에는 교범 초안을 저장했고 앱 분석 엔진에는 아직 적용하지 않았습니다.
8. **체형과 의상에 따른 가림**. v57에서 같은 스탠스·성별·시점·프레임의 v56 인체와 MPFB를 비교하면 관절 좌표가 같아도 조끼 끝, 팔꿈치 안쪽, 무릎 및 부츠 입구 윤곽이 달라집니다. 실제 영상에서는 어깨–팔꿈치–손목과 골반–무릎–발목의 중심을 앞뒤 프레임에서 추적합니다. 핸들·부츠·데크 접촉과 옷자락을 구분하고 가려진 쪽은 미확인으로 둡니다. 마네킹·인체 비교는 관절 추정의 외형 민감도를 점검할 합성 사례입니다. 실사 정확도는 별도로 검증합니다.
   - 보트 시점에서는 상박·하박이 보이는 길이가 어깨 회전과 카메라 원근에 따라 달라집니다. 토사이드 복귀 시 앞어깨가 열리는 정도, 앞팔꿈치와 허리 간격, 양손과 핸들의 상대 위치를 함께 봅니다. 힐사이드 복귀는 하체의 엣지 기울기와 골반에서 어깨 중심으로 향하는 축을 분리합니다. 어깨가 안으로 먼저 쏠리는지, 팝 직전 수직에 가까워지는지 연속으로 확인합니다. 슬라럼·이륙 후 기술은 따로 봅니다.
   - v59에서 인체와 마네킹의 TS 그립 위치가 달라졌습니다. 보트 시점에서 하박이 길어 보일 때는 어깨·팔꿈치·손목뿐 아니라 핸들 중심이 앞골반에서 얼마나 떨어지는지와 바의 방향을 함께 봅니다. 같은 팔 길이도 깊이와 겹침에 따라 투영 길이가 변합니다. 반바지 사이 틈으로 양쪽 무릎의 거리를 추정하지 않습니다. 의복·체형과 장비 가림을 별도 주석으로 남깁니다.
9. **도크 출발과 Tail Bone**. 도크 출발은 수면 위 발판에서 견인을 받아 가볍게 뜨는 장면으로 분리합니다. 웨이크 팝의 다운 깊이를 적용하지 말고 발판 이탈 전후의 골반 높이, 무릎 압축, 상체 숙임, 착수 흡수를 함께 봅니다.
   - Tail은 실제 진행 기준 뒷손이 테일을 잡고 반대 손이 핸들을 유지하는지부터 봅니다. Tail Bone에서는 뒷팔꿈치가 데크의 테일 끝 쪽으로 접히고 앞다리가 펴지는 구간과 잡은 시간을 함께 관찰합니다. 양 스탠스와 스핀 중에는 화면 좌우가 아닌 데크 축을 추적합니다. 손이나 허벅지가 조끼·슈트에 가려지면 인접 프레임으로 확인하고 불명확하면 판정을 보류합니다. 실제 영상으로 검증할 관찰 가설입니다.
   - v61 사용자 보완. 도크에서는 서서 줄을 잡고 양어깨와 핸들을 맞춘 뒤, 상체는 세운 채 무릎을 가볍게 눌렀다 폅니다. 보드가 발판을 벗어나 앞으로 나갈 때부터 당기는 힘에 맞서 몸을 뒤로 기대는 순서가 중요합니다. 팝 직전 엉덩이를 먼저 접거나 팔 한쪽을 당긴 자세와 구분합니다.
   - Tail Bone은 뒷팔꿈치뿐 아니라 골반에서 가슴으로 가는 축, 가슴 정면과 시선까지 테일로 향하는지를 봅니다. 배꼽 쪽 전굴과 테일 방향 측굴은 구별하고 스핀·글라이드·블라인드 전환은 구간별로 분리합니다. 촬영 화면에서 라이더와 배의 간격은 줌과 구도 영향을 받습니다. 게임의 측면 연출과 화면상 거리로 실사 견인줄 길이·장력·속도를 추정하지 않습니다.
   - v62 사용자 기준. 도크 기립부터 발판을 떠나 견인에 버틸 때까지 핸들이 양 팔꿈치보다 살짝 낮은지 양쪽 손목과 함께 추적합니다. Tail Bone은 어깨·팔꿈치·손목의 굽힘 방향을 데크의 테일 축 및 중력 방향과 각각 비교합니다. 같은 자세의 카메라 투영, 체격 및 외형에 따른 차이를 기술 판정과 분리합니다. 측면 줌과 구도 변경으로 보이는 선미 간격은 실제 물리량이 아닙니다. 게임의 높이 차이를 실사 판정 임계값으로 사용하지 않습니다.
10. **어프로치의 상체 위치**. HS·TS 복귀에서는 데크의 노즈–테일 축에 어깨 중앙과 머리 중심이 골반에 비해 어디 있는지 봅니다. 중력 기준 척추 기울기와 구분합니다. 힐사이드에서 상체를 세우면서 테일 쪽에 남을 수 있고, 토사이드에서 어깨가 돌아가도 머리와 골반의 이동 방향은 다를 수 있습니다. 슬라럼, 복귀, 팝, 공중을 나눠 보고 한 장면의 실루엣으로 전경을 단정하지 않습니다.
   - 보트 뒤 시점의 원근, 측면 촬영의 줌과 화면비, 긴 머리와 소매·조끼에 의한 가림을 함께 기록합니다. 머리카락 끝과 소매 끝은 머리 중심이나 팔꿈치를 대신하지 않습니다. 관절이 가리면 미확인으로 둡니다. 실제 영상의 축·카메라 보정 전에는 보트와 사람의 화면상 간격으로 로프 길이나 힘을 추정하지 않습니다. 게임 조정값을 실사 분석의 합격 기준으로 쓰지 않습니다.
   - v64의 **동일 동작과 다른 외형**을 영상 분석 검토에 이용할 수 있습니다. 같은 HS·TS 구간을 같은 배율로 비교해 조끼·피부·수면 반사와 거품이 바뀌어도 앞팔, 핸들 패스, 데크의 이수·접수 판단이 유지되는지 확인합니다. 반짝이는 소매와 팔꿈치의 음영은 관절 위치를, 눈 깜빡임은 시선 전환을, 지난 항적의 흰 거품은 데크 접촉을 확정하는 단서로 쓰지 않습니다. 가린 순간은 미확인으로 두고 앞뒤 프레임의 상대 이동과 접촉을 확인합니다. 새 기술이나 실사 판정 기준은 추가하지 않았습니다.

참고한 글과 장비 자료는 [Bec Gange의 텐트럼](https://alliancewake.com/wake/june-2019-come-correct-indy-tantrum-to-blind-w-bec-gange/), [Gordy Bubolz의 토백롤](https://wakeboardingcamp.com/2015/01/09/toeside-backroll-ts-roll-to-revert/), [Wakeboarding의 토백롤 핸들 설명](https://www.wakeboardingmag.com/blog/how-to/higher-learning-wakeboarding/2000/04/02/the-toeside-back-roll/), [Hyperlite 핸들 구조](https://www.hyperlite.com/products/pro-t-handle)입니다.

## v63 이후 3D 표현 조사

2026-12-26 · [v63 소스](https://github.com/jongsunP/wake-ride/tree/4d87a5e00f428b5529b096c6c2307ab2ef096284)와 기존 보트·측면·얼굴 캡처를 공개 제작 자료와 대조했습니다. 아래는 조사 당시의 후보입니다. 개발판에 적용한 범위와 로컬 비교 결과는 v64 기록에서 확인합니다. 휴대폰 실기기 성능은 미측정입니다. [ASJ 실전 영상 검토표](action-sports-journal-app.md#asj-실전-영상-검토표)는 따로 정리했습니다.

**판단 기준**. 스포츠 중계 거리에서도 선수의 시선, 앞팔, 핸들, 데크가 읽히고 확대했을 때 스튜디오에서 정돈한 헤어와 얼굴의 깊이가 보이는 것이 목표입니다. v63 측면 844×390 기본 배율에서 선수 높이는 화면의 약 32.3%로, 표시 높이는 약 126 CSS 픽셀입니다. 이는 측면 구도 측정값입니다. 보트 시점과 확대 화면에서는 별도로 비교해야 합니다.

| 우선순위 | 현재 관찰 | 다음 비교 후보 |
|---|---|---|
| 1. 보트 시점의 입체감 | 팔이 검정 조끼를 가로지를 때 상박·소매·몸통이 한 덩어리처럼 보이는 각도가 있습니다. | 턱 밑, 조끼의 겨드랑이 쪽, 소매 끝은 조금 어둡게 하고, 물에서 올라오는 빛은 앞팔과 턱의 아랫면에만 약하게 남깁니다. 지퍼·패드·네오프렌의 반사 폭을 달리합니다. 흰 조끼에서도 손과 핸들이 묻히지 않는지 봅니다. |
| 2. 남녀 헤어와 옆얼굴 | 머릿결과 눈가 색, 홍채 반사점은 이미 있습니다. 확대하면 남성 앞머리의 반복된 골과 여성 귀 뒤의 연결선이 보입니다. | 먼저 검은 실루엣만 정면·45도·측면·후면에서 비교합니다. 앞머리와 옆머리가 만나는 높이, 가르마 양옆의 양감, 귀 뒤와 목선을 조각한 뒤 모발 방향을 따라 넓고 끊기는 윤기를 줍니다. 눈 크기를 더 키우기 전 눈썹뼈·윗눈꺼풀의 그늘과 코·볼의 밝은 면을 조절합니다. |
| 3. 움직일 때의 관절과 표정 | 세 모델은 같은 관절을 쓰며 MPFB에 관절 주변 완화 처리가 있습니다. | 마네킹과 인체의 뼈 위치가 같은데 토 진입의 앞어깨나 핸들 패스에서 소매가 꺾여 보일 경우, 해당 각도에서만 겨드랑이와 팔꿈치 안쪽 표면을 보정합니다. 도크 근접 화면에서만 짧은 눈 깜빡임과 미세한 눈꺼풀 변화의 효과를 비교합니다. |
| 4. 물과 배경의 깊이 | 반사, 파봉의 투과색, 시간에 따라 퍼지는 거품, 그림자와 비말이 이미 구현돼 있습니다. 측면에서는 흰 파봉이 길게 이어져 손잡이와 겹칩니다. | 새 물보라, 립 거품과 지난 항적이 서로 다른 밝기·입자 크기로 사라지게 조절합니다. 먼 강변의 명암을 한 단계 낮추고, 데크가 닿는 지점과 팝 직후 남는 흔적을 비교합니다. 실제 웨이크 판정·높이·로프 물리는 유지합니다. |

**참고한 제작 방법**

- [Valve의 캐릭터 가독성 가이드](https://help.steampowered.com/en/faqs/view/0688-7692-4D5A-1935)는 작은 화면에서 실루엣과 밝기 차이로 방향을 읽게 합니다. [명조 제작진 인터뷰](https://www.unrealengine.com/developer-interviews/exploring-the-post-apocalyptic-charm-of-asg-open-worlds-in-wuthering-waves?lang=en-au)는 환경과 인물의 빛을 조율하고 얼굴에 별도 그림자를 주는 방법을 다룹니다.
- [Donghyun Lee 작가의 얼굴과 헤어 제작 과정](https://80.lv/articles/breakdown-3d-fantasy-priestess-character-with-east-asian-aesthetics), [Disney의 Tonic](https://disneyanimation.com/technology/tonic/), [Jasper Ritsema의 조형과 모발 반사](https://80.lv/articles/stylized-character-from-2d-to-3d)를 참고했습니다. 큰 볼륨에서 잔머리로 진행하는 순서와 여러 각도의 검토 방식을 활용할 수 있습니다. 영화·포트폴리오의 렌더링 비용을 모바일 성능으로 해석하지 않습니다.
- [Autodesk의 자세별 표면 보정](https://help.autodesk.com/view/MAYAUL/2026/ENU/?guid=GUID-45D389D6-B8E4-4225-B27B-9927BB61C28D)과 [Three.js 표정·관절 애니메이션 예제](https://threejs.org/examples/webgl_animation_skinning_morph)는 공통 자세를 유지하면서 표면만 보정할 때 참고할 수 있습니다.
- [Rare의 SIGGRAPH 수면 발표](https://history.siggraph.org/wp-content/uploads/2022/09/2018-Talks-Ang_The-Technical-Art-of-Sea-of-Thieves.pdf)는 파봉과 물체 접촉 지점의 거품, 소멸 표현을 설명합니다. [Windland의 Three.js 제작기](https://tympanus.net/codrops/2022/04/25/case-study-windland-an-immersive-three-js-experience/)는 고정된 배경의 명암을 미리 계산하는 사례입니다.

**모바일 웹 검증 순서**

1. v63과 같은 장면에서 보트 기본 배율로 기본·HS·TS·핸들 패스를 보고, 근접·측면·후면에서 헤어 경계와 표정도 봅니다. 같은 조끼와 같은 조명으로 한 요소씩 바꾸며 흑백 축소 화면에서도 팔·핸들·데크가 구분되는지 비교합니다.
2. 우선 기존 정점색과 재질을 조정합니다. [Three.js 물리 재질 문서](https://threejs.org/docs/pages/MeshPhysicalMaterial.html)와 [Android 게임 텍스처 가이드](https://developer.android.com/games/optimize/textures)를 고려해 모든 재질을 일괄 전환하거나 전면 고해상도화하는 접근은 보류합니다. 확대해도 납작한 외곽선이 남으면 머리와 헤어만 별도 제작해 기존 머리 관절에 장착하는 방안을 검토합니다.
3. 실제 휴대폰에서 같은 기술 반복 구간의 프레임 시간 중앙값·95백분위, 내부 렌더 해상도, 그리기 호출 횟수, 초기 다운로드 용량을 비교합니다. 현재 게임은 부하가 높으면 해상도를 낮추므로 FPS만 유지돼도 화질이 나빠질 수 있습니다. 화면에서 로프의 깜빡임, 소매·긴 머리 관통, 피부색과 흰 거품의 밝은 부분이 날아가는지도 점검합니다.

## 2026-12-26 00:33 KST · v64 개발판 선수와 수면의 입체감, 모바일 렌더링 검증

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/?v=64)에만 Sites 42 (9210357) 배포. 루트와 /external/·/human/·/mannequin/·/lite/·/compare/ 모두 HTTP 200, 호스팅 플랫폼 삽입 스크립트를 제외하고 로컬 결과와 일치. 원격 첫 화면과 일시정지의 v64 · MPFB 확인. 상용은 v63 Sites 50 (cf5a393) 그대로이며 배포 전후 사이트 버전과 수정 시각이 같습니다. [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/92a6d94e1a48365bbbb38aed89e9e9124c450b16) 92a6d94와 로컬 wake-ride main 86909b2는 같은 트리입니다. 상용 전환은 요청이 있을 때만 진행합니다.
- 머리카락 방향을 따라 움직이는 윤기와 헤어라인, 눈가·콧대·볼의 음영, 도크에서 한 번 깜빡이는 눈꺼풀을 적용했습니다. 팔꿈치·어깨·턱 아래 반사광과 조끼·소매·지퍼 재질, 웨이크와 새 거품·오래된 항적의 차이, 강변의 원근감을 조절했습니다. 관절 위치는 유지하고 표면 음영을 다듬었습니다. 새 고해상도 이미지나 화면 후처리는 추가하지 않았습니다. 모발 방향은 축마다 한 바이트로 저장하고, 인체 변형의 법선과 경계 계산을 합쳤습니다.
- v63 대비 자동기술 64개 × 두 스탠스의 상태 102,756개와 수동 12개 시나리오 6,588틱을 대조했습니다. 남녀·마네킹의 관절과 그립 등 총 5,406쌍이 일치했습니다. 자동 테스트 580개 및 로프 검사 5개 통과. 머리·핸들·로프 등 6,276개, Tail 조합 9,820개 표본에서 교차 0건. 로컬 WebGL로 보트 시점의 기본·HS·TS와 검정·네이비·흰 조끼, 도크, 얼굴과 측면을 보고 Crow Mobe를 실행해 주행 복귀를 확인했습니다.
- Mac 내장 브라우저에서 844×390, 터치 렌더링 설정, DPR 2, 여성 Crow Mobe 보트 1×, 입력 dt 1/60 고정. 최적화 후 v63→64→64→63 순으로 두 번, 버전별 총 432프레임을 측정했습니다. 둘 다 내부 1120×517, 그리기 평균 46.4회, 프레임 간격 중앙값 8.3ms입니다. v63과 v64의 95백분위는 각 회차 9.9→8.4ms, 10.1→9.5ms, CPU draw 중앙값은 2.0→1.8ms, 1.9→1.9ms였습니다. 첫 화면 원본 1,115,281→1,122,205바이트, 로컬 gzip -9 기준 387,377→390,634바이트입니다. 휴대폰 실측값이나 전송량 보장은 아닙니다.
- ASJ 관찰 기준 10에 외형 변화에 대한 확인 방법을 기록했습니다. 합성 비교는 실전 영상 성능을 검증하지 않습니다. 다음은 실제 휴대폰에서 발열·장시간 프레임·자동 해상도와 밝은 수면 위 로프, 특히 확대 시 여성 뒤쪽 머리와 옆머리의 연결을 확인하는 일입니다. 현 단계에서는 기존 체형과 조작을 유지합니다.

## 2026-12-26 00:08 KST · v63 선수 헤어와 슈트, 어프로치와 측면 구도

- 명시적 공개 지시에 따라 [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/4d87a5e00f428b5529b096c6c2307ab2ef096284) 4d87a5e를 반영하고 [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 41 (57194e9), [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) 50 (cf5a393) 순으로 공개했습니다. 두 루트와 개발 /external/·/human/·/mannequin/·/lite/·/compare/가 쿼리 없이 모두 HTTP 200이고 호스팅 삽입 부분을 제외하고 빌드와 일치합니다. 두 루트 게임 스크립트가 동일하고 상용 소스와 GitHub의 트리도 같습니다. 상용에서 로그인 없이 오프닝, 보트와 측면 전환, 남성에서 여성으로 교체, 일시정지 v63 · MPFB를 확인했습니다. 브라우저 오류 로그 없음. ASJ 앱과 회사 소스는 변경하지 않았습니다.
- 남녀 공통으로 조끼 아래에 반팔을 적용했습니다. 소매 끝은 팔꿈치–어깨 축을 따라가며 여성은 허리밴드와 가로 음영을 없애고 옆 패널과 소매·다리 끝의 얇은 배색이 이어지는 반팔·반바지 일체형 웻슈트로 표현합니다. 이마와 턱의 깊이, 뒤통수, 눈두덩과 눈매, 콧대와 광대를 다듬었습니다. 남성은 뒤로 올린 앞머리, 여성은 가르마와 주행에 따라 움직이는 긴 머리입니다. 두 모델 모두 스튜디오에서 세팅한 볼륨을 선호합니다. [SBS 미운 우리 새끼](https://programs.sbs.co.kr/programTemplate/amp/vod/woori/OC456874284)와 [배틀트립 스틸](https://enews.imbc.com/Tpl/View/211188)의 분위기만 참고했습니다. 원본 영상·이미지와 실존 인물 모델은 게임에 포함하지 않았습니다.
- 남녀와 마네킹의 HS·TS 복귀에서 어깨 중심을 약 2.1cm, 머리 중심을 약 2.7cm 테일 쪽으로 더 옮겼습니다. v62 대비 두 스탠스와 64개 기술의 1,664개 표본에서 하체, 시선 방향, 공중 동작과 착지를 유지했습니다. 측면에서 화면 폭과 높이, 배율에 따라 선수 위치와 보이는 선미 간격을 조절합니다. 투영 21개 크기 측정과 같은 브라우저에서 크기 변경을 확인했습니다. 기본 배율에 높이 390px, 너비 844→1210px이면 라이더 위치가 왼쪽 기준 약 64→75%로 이동합니다. 낮고 넓은 창은 오른쪽 버튼 폭을 줄여 가림을 덜었습니다. 조작과 견인 물리는 유지합니다.
- 자동 테스트 578개, 별도 로프 검사 5개 통과. 로컬 얼굴·헤어와 그립·브라이들·로프 교차 검사 6,276개 및 Tail 조합 9,820개 표본에서 교차 0. 실제 게임 WebGL로 남녀·마네킹의 기본, HS·TS, 헤어·옆얼굴, 도크와 측면 구도 캡처를 남겼습니다. 근접 확대에서는 아직 머리카락이 묶음처럼 보이는 구간이 있습니다. 실기기 조작감과 실제 영상 분석 검증은 별도이며 다음은 사용자 시연 피드백입니다. 여기서 작업을 종료합니다.

## 2026-12-25 23:33 KST · v62 공통 자세, 도크 그립, 옆얼굴과 측면 구도

- 명시적 공개 지시로 [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/71d3faa3cf886d004aa889f5c5c787e2370b710f) 71d3faa 반영 후 [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 40 (34beac9), [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) 49 (4837b80) 순으로 배포 완료. 두 루트와 개발판 /external/·/human/·/mannequin/·/lite/·/compare/ 총 7개가 쿼리 없이 HTTP 200, 호스팅 주입 부분을 제외하고 빌드와 일치합니다. 양쪽 기본 게임 스크립트 및 상용과 GitHub 소스 트리 동일. 상용 익명 인앱 탭에서 오프닝, 보트·측면 전환, 일시정지 v62 · MPFB 확인. ASJ 앱, 분석 서비스, 회사 프로젝트 변경 없음.
- v61 인체 전용 분기가 마네킹의 Tail Bone을 아래로 꺾고 있었습니다. 세 웹 캐릭터의 상체·팔꿈치·시선 및 TS 진입과 TS Roll to Blind 그립 계산을 통일했습니다. 성별·외형은 스킨과 스케일에만 반영합니다. 도크 기립·딥·도약·버팀에서 핸들이 팔꿈치 아래 약 4.4~5.0cm. 남녀 콧대·볼·입술·턱 깊이를 나누고, 뒤에서 보이는 턱 밑을 닫고, 옆머리와 뒷머리, 이마선을 조정했습니다. 근접 시 헤어는 여전히 양식화된 모델입니다.
- v61은 렌즈의 진행 여백이 위치 보정을 일부 상쇄하고 확대할 때 거의 사라졌습니다. 이제 화면 폭과 종횡비에 따라 라이더 위치 및 렌더링 선미 간격을 바꿉니다. 줌 초반은 보정을 유지하고 2배부터 중앙을 추적합니다. 1배 가로 기준 568×320, 844×390, 1280×720, 2160×900에서 라이더 중심 약 58%, 65%, 67%, 74%. 라이더 화면 높이 약 32.2%로 동일. 견인·점프 물리와 조작은 유지합니다.
- 전체 테스트 576개와 로프 검사 5개 통과. 양 스탠스 64개 기술 1,792개 샘플, 도크 그립 및 추가 얼굴·헤어 접촉 검사 6,276건과 Tail 조합 9,820건 교차 0. 실제 MPFB를 연결한 21개 화면 크기 투영 검사와 WebGL 보트 기본·HS·TS, 도크, 테일 본, 측면, 얼굴 캡처 확인. 실제 폰 조작감과 실제 선수 영상 검증은 별도입니다. 다음은 사용자 시연 피드백입니다.

## 2026-12-25 23:10 KST · v61 도크 스타트, Tail Bone 상체, 헤어·체형과 반응형 측면 구도

- 최초 요청은 로컬 캡처였습니다. 이후 사용자가 두 환경 배포까지 명시했습니다. [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 38 (c2b4d75)에서 남성 귀 뒤로 작게 드러난 두피를 확인하고 보강한 뒤 개발 39 (fdfe89e) → [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) 48 (7f35057) 순으로 공개했습니다. 두 기본 주소와 V2 /external/·/human/·/mannequin/·/lite/·/compare/가 쿼리 없이 HTTP 200, 호스팅 주입 코드 제외 원본과 동일합니다. 기본 게임 스크립트 동일, 일시정지 v61 · MPFB. [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/e5f6a021a7a595b4f9c8c13aabdf13bc2e42f1d1)과 게임 소스 트리 일치. ASJ 앱과 회사 업무는 변경하지 않았습니다.
- 도크에서 처음부터 어깨가 돌아가 팔 굽힘이 비대칭이었습니다. 약 0.85초 서서 기다림 → 무릎으로 약 7.5cm 눌렀다 펴기 → 이륙 뒤 데크를 먼저 보내고 상체로 줄에 맞서기 → 착수 순으로 변경했습니다. Tail Bone은 뒷팔꿈치에 더해 상체와 시선을 데크 테일로 기울입니다. 짧은 Tail과 마네킹은 기존 유지. 분석 단서는 위 9번에 보강했습니다. 게임용 수치와 실제 영상 기준은 구분합니다.
- 남녀 외형은 마른 머리 기준의 한국 연예인 스타일을 참고합니다. 특정 인물 재현 없이 남성은 볼륨을 준 가르마와 굽은 앞머리, 여성은 [필라테스 더 피지오 강사 프로필](https://www.pilatesthephysio.com/member)과 [한국 필라테스 강사 화보](https://www.newsin.co.kr/news/articleView.html?idxno=106334)를 참고해 옆머리와 묶은 머리, 이마선을 조정했습니다. 양쪽 모두 뒤통수·귀 뒤·목덜미를 채우고 머리·목 비율을 조절했습니다. 남성은 조끼·어깨·광배와 허리의 대비, 보드숏·허벅지·종아리를 조정하고 여성 체형은 대체로 유지했습니다.
- 측면 가로 화면은 폭과 종횡비에 따라 화면 내 라이더 위치와 선미 간격을 바꿉니다. 줌·측면 각도와 실제 견인, 점프 궤적은 동일합니다. 667×375 약 60%, 2160×900 약 65%로 위치 이동. 실제 MPFB 선수의 화면 높이 비중 약 32% 유지.
- 자동 테스트 575개와 로프 검사 5개 통과. 남녀 도크 각 310프레임에서 몸통과 그립·브라이들 교차 없음. 얼굴과 헤어에 대한 줄·핸들 검사 일반 6,276개 및 Tail 조합 9,820개 표본 교차 0. 마네킹 v60 대비 1,792개 자세 변환 일치. 인앱 브라우저에서 도크·보트·측면, 844×390과 667×375, 버전 표시와 확대 모델 캡처 검토. 실제 휴대폰 체감·실사 분석은 별도 검증 대상입니다. 다음은 보트 시점의 체형과 동작에 대한 사용자 피드백입니다.

## 2026-12-25 22:49 KST · v60 도크 출발과 남녀 스포츠모델 체형, 슈트 및 Tail Bone 개선

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 37 (5e4b1e9) 검증 후 [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 47 (5fac3bb)까지 공개했습니다. 일시정지 v60 · MPFB. 기본 게임 스크립트 동일. 두 기본 주소와 개발판 /external/·/human/·/mannequin/·/lite/·[/compare/](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/compare/) 모두 쿼리 없이 HTTP 200, 호스팅 주입 코드 제외 원본 일치. [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/655241c88c2eeae815629609c4d465ef7765e17a)과 게임 소스 트리 일치. ASJ 앱·분석 서버와 회사 업무는 변경하지 않았습니다.
- 남녀 인체만 수정했습니다. 고정 등신 목표를 폐기하고 운동선수의 어깨·허리·골반·허벅지와 종아리 윤곽을 다듬었습니다. 바인딩 간격을 유지하고 하의가 골반에서 양쪽 허벅지로 자연스럽게 이어지도록 했습니다. 목과 머리를 소폭 줄이고 양쪽 눈과 홍채를 키웠습니다. 남성은 이마가 드러나는 올백과 보드쇼츠, 여성은 필라테스 선수 분위기의 부드러운 얼굴·가르마·옆머리와 묶은 머리, 짧은 패널 웻슈트입니다. 여성 묶은 머리의 면 수를 줄여 원거리 MPFB 62,510면으로 기존 예산을 지켰습니다.
- 도크의 골반 하강은 게임 기준 21.8→6.5cm로 줄이고 도약·상체·착수까지 완화했습니다. 기존 주행 점프와 마네킹 유지. Tail Bone에서 그랩하는 팔꿈치가 데크 테일 방향으로 접힙니다. TS 회전 결합에서만 어깨와 손목의 지나친 접근을 줄였습니다. TS Roll to Blind 허리에서 손잡이 인계 시 최대 2cm 바깥으로 보정해 남녀·양 스탠스 772개 표본의 조끼 접촉이 6→0건이었습니다.
- 자동 테스트 571개와 별도 로프 검사 5개 통과. Tail Bone 64조합 3,472프레임과 6종 그랩 96조합 7,968프레임의 양손 접점 확인. 마네킹 v59 대비 64개 기술·양 스탠스 1,792표본 변환 일치. 인앱 브라우저에서 844×390 도크·보트 시점·여성 전환과 확대, 버전 확인. 실제 휴대폰 프레임 및 사용자 체감은 미확인입니다. 다음은 보트 시점의 체형과 TS Tail Bone 회전 연결에 대한 사용자 피드백입니다. ASJ 관찰 기준 9를 실제 영상에서 검증해야 하며 게임 수치를 판정 임계값으로 사용하지 않습니다.

## 2026-12-25 22:29 KST · v59 인체 선수의 비율과 토사이드 그립 개선, 마네킹 유지

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 36 (7adbffc) 검증 후 [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 46 (414716e) 배포. 두 기본판의 게임 스크립트 동일, 일시정지 v59 · MPFB. 상용 캐시에 잠깐 v58이 남았으나 이후 두 기본 주소 및 개발판 /external/·/human/·/mannequin/·/lite/·[/compare/](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/compare/) 모두 쿼리 없이 HTTP 200, 호스팅 주입 코드 제외 원본 일치. [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/424de0ebd7171fe05170e9e792c515be2d031132)과 게임 소스의 트리 일치. ASJ 앱·분석 서버와 회사 업무는 변경하지 않았습니다.
- 사용자는 마네킹 모션에 만족하며, 인체만 자연스러운 스포츠 선수 비율로 보이기를 원합니다. 보트에서 라이더를 보는 시점이 주요 확인 기준입니다. 데크·다리·목을 기준으로 편 키를 추정하면 남녀 각각 약 7.99/8.32 → 6.99/7.06등신. 얼굴과 헤어 전체를 키우고 목 위에서 1.5cm 낮췄습니다. 허벅지를 무릎 중심에 맞추고 안쪽과 반바지 봉제선에 두께를 보강했습니다. 골반에서 다리를 따라 12.5cm 지점의 반바지 간격이 기본 약 10.6→4.0cm, TS 진입 표본 약 8.3→1.7cm입니다. 양발 간격과 관절은 유지합니다.
- 인체 TS 다운에서 양손 그립을 앞골반 쪽으로 보내고 엣지가 실리면서 바가 돌아가게 조정했습니다. 랩과 마네킹은 기존 그립을 유지합니다. 보트 1배 844×390 레귤러 수동 점프 이륙 26틱 전 하박 투영 17.40→15.25px, 팔 길이 57.02cm 유지. ASJ 관찰 기준 8에 그립·원근·허벅지 윤곽과 의복 가림을 추가했습니다. 게임 체형·수치와 영상 분석 판정은 구분합니다.
- 자동 테스트 568개와 로프 검사 5개 통과. 마네킹은 v58과 64개 시연 양 스탠스 1,792표본의 관절·장비·메시 변환이 일치합니다. 인체 남녀 각 102,756프레임에서 팔 길이 목표 초과 1mm 이내. TS 진입 940개 표본에서 바·브라이들과 조끼·인체의 잘못된 교차 미검출. 주행만 할 때는 기존 한손 주행이 포함됩니다. 자동 시연 6,276표본에서 그립·브라이들·견인선과 얼굴 및 머리카락 본체 교차 미검출. 수동 그랩 96조합 7,968표본 접점 통과. 인앱 브라우저에서 보트 기본·확대, 남녀·마네킹 전환, 여성 구피와 모자·Indy 확인. 실물 폰 체감과 모든 프레임은 미검증. 다음에는 보트 TS 진입에서 앞팔의 인상과 허벅지 볼륨에 대한 사용자 피드백을 받습니다.

## 2026-12-25 22:17 KST · v58 양쪽 사이트 MPFB 선수와 진입 자세, 웨이크 판정 동기화

- 사용자의 동시 배포 요청으로 [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 35 (08b8467), [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 45 (bea25d9)를 순서대로 배포했습니다. 일시정지에 v58 · MPFB 표시. 개발판 기본과 /external/이 상용과 같은 게임 스크립트이며 /human/, /mannequin/, /lite/, [/compare/](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/compare/)도 v58입니다. 개발 기본 주소가 직후 캐시에서 v57을 한 번 반환했지만 매개변수 없는 주소 재검증에서 7경로 모두 HTTP 200, 호스팅 주입 스크립트 제외 빌드 원본과 일치. [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/ae39b401b6959890a3283f8299213137e78fd634)과 게임 소스 bea25d9의 트리 일치. ASJ 앱 빌드·분석 코드 및 회사 영역 변경 없음.
- 사용자는 주로 보트에서 라이더를 보는 시점으로 확인합니다. 보트 시점에 맞춰 모든 시점의 관절을 공통 수정했습니다. 상박·하박을 각 3.3% 단축해 총 58.97 → 57.02cm. TS 복귀에서 앞어깨를 한층 열고 HS 복귀는 하체 엣지를 두면서 어깨가 웨이크로 앞서지 않게 바깥쪽에 소폭 남겼다가 립에서 풉니다. 기존 기술별 동작, 핸들·데크 접점과 스탠스 전환 유지. 마네킹과 비교해 MPFB 팔·종아리 볼륨을 보강하고 기본 인체도 맞췄습니다. 키와 장비 기준점은 유지하고 남녀 얼굴 비율·목선과 젖은 가르마, 낮은 묶음머리를 다듬었습니다.
- 좌우 웨이크 한쪽당 인정 폭 1.99 → 2.28m. 능선에서 안쪽 1.04m, 바깥 1.24m로 훈련실 점선과 모든 웹 라이더의 실제 접촉 판정을 함께 수정했습니다. 파형·점프 힘은 그대로입니다. ASJ 관찰 기준 8에 보트 원근과 어깨·골반 축의 구분을 추가했습니다. 게임의 5cm 안팎 융기 지점과 각도·거리는 편의를 위한 값입니다. 실사에서는 수면 경사에 닿는 데크와 이륙 시점, 가려진 구간을 따로 검증합니다.
- 자동 테스트 566개와 로프 보충 검사 5개 통과. 64개 시연 × 양 스탠스 × 남녀 3,840표본에서 기본 인체와 MPFB 관절 정합 확인. 마네킹과 여성 각 102,756프레임의 팔 길이, 수동 그랩 96조합 7,968프레임 접점, 상박·하박·종아리 360개 단면에서 마네킹 대비 평균 지름 확인. 844×390 인앱 브라우저에서 보트 시점 1배·확대, 남성→마네킹 훈련실 점선→여성, 텐트럼과 착지, 일시정지 버전 확인. 다음에는 실제 휴대폰의 프레임과 보트 시점에서 TS 앞팔·HS 상체 인상을 확인합니다. 실사 분석 정확도와 휴대폰 성능은 미검증입니다.

## 2026-12-25 21:54 KST · v57 개발판 MPFB 인체와 기존 인체·마네킹 비교

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/)만 Sites 34 bf8b227c로 배포. 기본과 [/external/](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/external/)은 v57 · MPFB로 시작하고 [/human/](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/human/), /mannequin/, /lite/는 v56 기준입니다. [/compare/](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/compare/)에서 세 모델과 두 모델 조합을 같은 동작·프레임·시점으로 확인할 수 있습니다. [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/c61fb6e7386897904c9f855ca67b3174854f8fb3)과 게임 작업 폴더 114191a의 트리가 일치합니다. 개발판 6경로 HTTP 200, 배포 파일 일치. 상용 Sites 44 v56은 기존 963,484바이트와 일치. ASJ 앱 및 회사 프로젝트 변경 없음.
- [MPFB2 코어](https://github.com/makehumancommunity/mpfb2/tree/30c159e4632ce72a6c0c6ec9650987cf432608cc/src/mpfb/data) 원본 7종 해시와 [CC0 게임 이용 조건](https://static.makehumancommunity.org/mpfb/faq/use_in_closed_source.html) 확인. scripts/pack-mpfb.mjs로 hm08 몸통·팔·다리, 남녀 체형과 게임용 관절 가중치를 변환했습니다. 3,705정점·7,354삼각형으로 연결된 표면을 기존 관절에 맞추고 어깨·팔꿈치·무릎의 구겨짐과 부츠 입구를 보정했습니다. 얼굴·머리·그립 손·조끼·반바지·부츠는 기존 게임 자산입니다. 유료 모델 구매나 외부 모션, 런타임 서버 의존성은 없습니다. 원본 HTML은 v56 인체 대비 약 138KB 증가했습니다.
- npm test 565개, 고급 기술 400착지 통과. 64개 자동 시연 × 양 스탠스 × 남녀, 256조합의 3,840프레임 표본에서 v56 관절 중심·회전 및 그립 위치가 일치했습니다. 인앱 브라우저에서 토 진입, 랠리, Indy, Front Roll, Wrapped Dum Dum 등 확대와 전신 비교, 844×390 보트 시점·일시정지·남성→마네킹→여성 및 흰 조끼, 390×844와 667×375 비교 화면 및 재생을 확인했습니다. 실물 휴대폰 FPS, 모든 프레임의 장비 접촉면, 실제 영상 정확도는 미검증입니다.
- ASJ 관찰 기준 8번에 동일 관절/다른 표면 비교를 추가했습니다. 이 버전에서 기술 동작·물리·판정은 바꾸지 않았습니다. 다음에는 토사이드 진입과 Indy, Raley에서 팔꿈치·어깨·허벅지 실루엣을 v56과 확대 비교하고 휴대폰 실측 후 채택 여부를 결정합니다. 명시적 상용 전환 요청 전에는 v56을 유지합니다.

## 2026-12-25 21:41 KST · v56 마네킹 기반 인체·양손 그립·준비 표시를 개발과 공개판에 동시 반영

- 사용자의 공개 전환 요청으로 [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 33 d5659f44와 [공개판](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 44 5c828a9e 배포 성공. [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/e8093cd61cb30eee479ac9f896059ce1c4e0d6a4)과 로컬 main 5c828a9의 소스 트리 일치. 공개판은 v51~55의 개발판 자세·웨이크 진입 판정·마네킹 훈련실까지 포함합니다. 두 기본 웹 게임은 제목과 검색 노출 설정만 다릅니다. 비교·Lite·마네킹 직행은 V2 전용이며 공개판에서도 일시정지 → 내 설정 → 성별에서 마네킹을 고를 수 있습니다. ASJ 앱·분석 코드·회사 업무 제외.
- 인체와 마네킹이 상박·하박·종아리 단면을 공유합니다. 동작 때 부풀던 근육과 과한 명암을 제거하고 얼굴·팔꿈치 접힘과 조끼·허벅지의 가벼운 두께를 살렸습니다. 상박 29.575cm, 하박 29.393cm로 한쪽 팔은 v55 대비 약 2.59cm 짧아졌습니다. 블라인드 전환 때 손이 닿도록 핸들을 당깁니다. 준비!는 수면과 훈련실에서 구분되는 노란색과 남색 외곽선.
- ASJ 관찰 기준 4번 갱신. Front Roll과 Scarecrow 기본형은 양손으로 잡고 말아 들어갈 때 무릎을 피해 핸들도 함께 올라갑니다. Scarecrow는 FS 180° 추가, Crow Mobe는 FS 360°와 핸들 패스를 구분합니다. 명시적 그랩·랩은 따로 추적합니다. 두 손 접촉과 손 전환, 가림, 스탠스를 실제 영상에서 대조하기 전까지 가설로 사용합니다. 23.4cm 그립 간격과 캐릭터 비율은 게임 연출값입니다.
- 테스트 563개, 고급 기술 400착지, 로프 추가 검사 5개 통과. 양 스탠스와 64개 자동 기술에서 마네킹·여성 각 102,756프레임 팔 길이 검사 통과. 수동 그랩 96조합 7,968프레임에서 양손 접점 확인. TS Front Roll·Scarecrow 수동·시범 경로 16조합에서 공중 양손 접점과 브라이들·데크·조끼·다리 간섭 검사. 단독 Front Roll은 동작 비교용이고 자동 기술 메뉴는 복합기술만 유지합니다. 인앱 브라우저에서 인체 측면과 두 기술을 확인하고 844×390 공개판 빌드로 준비 표시·마네킹 전환 확인. 두 기본 주소와 V2 추가 3경로 비로그인 HTTP 200, 빌드 대조 통과. 실기기 성능과 전 조합 손가락 표면 관통은 미검증. 다음은 v56 기준 개발판 피드백 반영.

## 2026-12-25 21:26 KST · v55 힐 진입 자세·팔 비율과 공통 웨이크 진입 범위 조정

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/)만 Sites 32 82086278 배포. [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/a73ec2564738f384bb0b3700532b203446664d4a)과 로컬 main fcebaef 동일 트리. 로컬은 상용 Sites보다 5커밋 앞서므로 보존. 상용 v50(Sites 43 df8737d3) 파일 동일. ASJ 앱·회사 업무 제외.
- 일반 강변과 훈련실, 남녀·마네킹, 기본·Lite에 동일한 판정 적용. 훈련실 점선은 원래 속도 표식이었고 이번부터 실제 진입선입니다. 각 웨이크 정점 기준 안쪽 0.92m, 바깥쪽 1.07m로 약 1.79→1.99m. 렌더링용 경사 보정과 분리한 코스 좌표로 판정합니다. 점선 안쪽에서 이륙하거나 비행 중·착지 시 닿으면 웨이크로 집계합니다. 점프 높이·관성·준비 위치 유지.
- 준비 첫 프레임에서 진행 방향과 배 사이로 시선 회전량을 절반으로 조정. 지상 무릎 굽힘 소폭 증가. 기본 힐 어프로치는 하체 엣지를 두고 흉곽이 수면에 수직에 가깝도록 조정(기본 점프 진입·팝 표본 약 0.5~2°). 토·특수기술 고유 자세 보존. 상박·하박 각각 5% 단축, 한 팔 64.8→61.56cm. 팔꿈치 굵기와 접힘 유지, 인체 표면과 손 도달 범위 함께 수정. 게임용 튜닝이며 실제 자세 판정 수치로 쓰지 않습니다.
- npm test 561개, 고급 기술 400착지 및 추가 로프 검사 5개 통과. 64 자동 기술 양 스탠스 마네킹·여성 각 102,756프레임에서 팔 길이 초과 없음. 수동 그랩 96개 조합 7,968프레임 손 중심과 데크·핸들 접점 확인. 인앱 브라우저에서 마네킹·인체 힐 진입과 준비 자세, 844×390 훈련실 세 시점 점선 확인. 개발 4경로와 상용 비로그인 HTTP 200 및 파일 대조 통과. 실제 휴대폰 성능과 손가락 표면의 모든 관통은 미검증. 다음은 V2 플레이 피드백 반영.

## 2026-12-25 21:01 KST · v54 마네킹 훈련실과 관절·진입 자세 조정

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/)만 Sites 31 c2b82bcc 배포. 상용 v50(Sites 43 df8737d3)은 원본과 동일. [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/10de8c9f64b784239d4384665338d7186f3941b2)과 로컬 main e3a4a6d 동일 트리. 로컬은 상용 Sites보다 4커밋 앞서므로 보존. ASJ 앱·회사 업무 제외.
- 캐릭터를 마네킹으로 선택하거나 [/mannequin/](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/mannequin/)로 열면 오리지널 격자 훈련실. 회색 벽·바닥에 중심선과 눈금, 웨이크 경사·이동 표시, 접지 그림자와 궤적. 강변 반사 패스와 물보라를 생략합니다. 보트·출발대·로프와 기존 시점·조작·물리는 공유. 남성·여성으로 바꾸면 강변으로 복귀. /compare/는 동작 대조용 단색 배경 유지.
- 마네킹의 관절 위치와 팔 길이는 보존하고 어깨 안쪽만 조끼에 붙이도록 표면을 조정했습니다. 위팔·아래팔의 과도한 근육 볼륨과 접힘 완화. 기본 남성 모델 어깨 단면의 뼈 축 이탈 약 21.5→3.7mm. 무릎은 지상에서 조금 더 굽히고 이전보다 얕은 다운을 유지합니다. 슬라럼 말미에 시선을 돌려 ‘준비!’ 첫 프레임부터 배 방향을 향합니다. 힐 진입은 하체 엣지를 유지하며 흉곽을 세우고 토 진입은 어깨 열림을 유지하면서 상체를 뒷발 쪽으로 약 3cm 더 옮겼습니다. 게임 수치로 실사 분석을 판정하지 않습니다.
- npm test 560개, 고급 기술 400착지, 인체 추가 로프 검사 5개 통과. 64개 기술 양 스탠스와 기본자세의 남녀 High/Lite 양팔 총 4,104개 표본에서 어깨·위팔·아래팔 단면 중심의 축 이탈 최대 3.8mm. 인앱 브라우저 860×412와 812×375에서 훈련실 출발대, 세 시점, 캐릭터 변경과 강변 복귀, Crow Mobe 진입·정점·착지 확인. 개발 4개 공개 경로와 상용 비로그인 HTTP 200 및 파일 대조 통과. 실기기 성능과 모든 프레임의 관통은 미검증. 다음은 개발판 기준 피드백 반영.

## 2026-12-25 20:48 KST · v53 개발판 캐릭터 선택과 어프로치 자세 개선

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/)만 Sites 30 421bcc49로 배포. 상용 v50(Sites 43 df8737d3)은 이전 파일과 일치. [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/889b056d38fcecad694fde36967da11417946567)과 로컬 main c49775f 동일 트리. 로컬은 상용 Sites보다 3커밋 앞서므로 보존. ASJ 앱과 회사 자료는 변경하지 않았습니다.
- V2 기본·경량판은 인체로, /mannequin/은 마네킹으로 시작합니다. 일시정지 → 내 설정 → 성별에서 남성·여성·마네킹으로 바꿔도 같은 라이딩과 장비를 이어갑니다. 마네킹에서만 조끼 항목이 숨겨집니다. [비교 화면](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/compare/)은 v50 선수와 v53 마네킹·인체, 이전 v51과 v53 마네킹을 같은 프레임에서 대조합니다. 힐·토 진입 등 기본 19개, 자동 64개.
- 어깨 표면이 팔 방향으로 늘어나지 않도록 하고 팔꿈치 안팎과 상완 근육을 구분. 관절 길이는 유지. 기본 골반과 토 진입 하체를 노즈 쪽으로 열고 토 진입 양어깨도 살짝 엽니다. 양쪽 진입은 노즈로 쏠리지 않도록 중심을 잡고 엣지 쪽 기울기 유지. 토 바깥 슬라럼은 닫힌 어깨를 보존. 무릎은 랩 포함 진입 하중에 맞춰 접고 팝에 펴며 착지에 탄력적으로 흡수. Indy Tantrum to Blind 핸들 전환 순간의 팔 간섭도 보정. 게임 수치는 실제 영상 판정 기준으로 사용하지 않습니다.
- npm test 557개, 고급 기술 400착지, 새 인체 로프 추가 검사 5개 통과. 양 스탠스 진입·팝·착지와 64개 기술의 표본 프레임 검사. 인앱 브라우저 가로 812×375, 780×360에서 캐릭터 전환, 보트 시점, 경량판 마네킹 Wrapped KGB 진입·정점·착지 확인. 원격 4개 개발 경로와 상용 비로그인 200 및 파일 대조 통과. 실기기 프레임과 발열, 모든 기술의 전 구간 관통 여부는 미확인. 다음은 V2 인체 기준 자세 피드백 반영.

## 2026-12-25 20:24 KST · v52 마네킹 기반 인체 모델과 세 모델 비교

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/)에만 v52를 배포했습니다. Sites 29 b8e77b41. 상용 v50(Sites 43 df8737d3) 무변경, 상용 배포 요청 대기. [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/85d138cede0f93a131846ad7043e644d42569be6)과 로컬 main 3fc8cfd 동일 트리. 로컬은 상용 Sites보다 2커밋 앞서므로 보존합니다. ASJ 원본과 회사 프로젝트 제외.
- v51의 관절 계산을 articulation.js로 분리해 v52가 공유합니다. 양쪽 팔다리에 하나씩 연속 표면을 입혀 팔꿈치·무릎 안쪽 접힘과 바깥 볼륨, 어깨와 조끼의 연결을 처리합니다. 골반·복부·흉곽에 조끼 모양을 맞추고 물과 햇빛에 맞춘 피부 조명을 적용합니다. 기본 외형은 민소매 조끼와 보드쇼츠. 얼굴과 헤어, 손, 데크와 부츠는 기존 자산 기반이고 물리와 조작은 유지합니다.
- [비교](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/compare/)는 v50 선수·v51 마네킹·v52 인체 동시 재생과 2개씩 비교, 17개 기본 동작과 자동 64종, 방향·부위·스탠스·성별·프레임·회전·확대를 지원합니다. 가로 3열, 세로 3행. /mannequin/에서 v51 직접 조작, /lite/에서 v52 경량판 제공.
- npm test 547개, 고급 기술 400착지 통과. 원본 v51 Git 4a18633과 v52를 2,812개 프레임에서 비교한 결과 16개 관절 위치 차이는 0, 회전 최대 오차 5.97e-8 rad 미만. 남성 근접/원거리 84,832/58,584 삼각형, 경량판 33,026. 인앱 브라우저 390×844, 844×390 비교와 812×375 게임에서 수동 Jump→Indy, 여성·흰 조끼, Indy Tantrum to Blind의 팝·정점·착지 확인. 공개 4개 개발 경로와 상용 모두 비로그인 200, 빌드와 일치. 실제 기기의 FPS와 발열 및 전 프레임 외형은 미확인. 다음은 동작 비교 피드백 대기.

## 2026-12-25 20:11 KST · v51 개발 전용 관절형 마네킹

- 사용자 요청으로 상용 v50(Sites 43, df8737d3)은 배포·소스 저장 없이 유지. [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/)만 Sites 28 e7fb05e3으로 배포. [GitHub main](https://github.com/jongsunP/wake-ride/commit/0ab5b304ff73a6847b29c0c06bbd266bc5ce1bf8)과 로컬 wake-ride main 4a186338은 같은 트리이며 로컬은 상용 Sites 소스보다 1커밋 앞섬. 다음 작업 시 이를 보존합니다. ASJ 앱과 회사 프로젝트는 범위 밖입니다.
- 인스타그램 릴의 관절 표현을 참고해 손·부츠·데크·핸들과 기존 자세 계산은 유지하고 무광 몸체와 회전축을 새로 제작했습니다. 골반·복부·흉곽·머리가 따로 움직이고 팔꿈치와 무릎이 굽는 면에 맞춰 관절 축이 따라갑니다. build:v2 및 /lite/에만 마네킹 적용, 조끼 색상 선택 숨김. [비교](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/compare/)는 v50 선수와 마네킹을 같은 프레임에서 보여줍니다. 기본 자세 17개와 자동 64종, 방향·구피·확대·프레임 이동·재생 지원.
- npm test 544개 및 고급 기술 400착지 통과. 자동 기술 양 스탠스의 주요 프레임과 경량판 수동 4종에서 양측 12관절, 데크와 핸들·로프 기준점 대조. 별도 102,756개 프레임에서 상완·전완·허벅지·정강이 길이 일정. 인앱 브라우저 844×390에서 수동 Jump→Indy와 Crow Mobe 보트 정점·측면 착지 확인, 배포본에서 Tantrum to Blind 비교 재생 확인. 기본·경량·비교와 상용 모두 비로그인 HTTP 200, 호스트 삽입 코드 제외 각각 빌드와 일치. 상용 998,881바이트 유지, 개발 기본 738,357바이트. 실기기 성능과 전 프레임 가림은 미확인. 다음은 사용자의 동작 피드백을 기다립니다.

## 2026-12-25 20:00 KST · v50 라이더 모델 개선과 모바일 렌더링

- [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/f7caaf1aad91bdef3af1dd9cd534d4b6cf19c924)와 동일한 소스 트리. 개발 V2 Sites 27 10403ab0, 상용 43 df8737d3. 두 공개 주소 HTTP 200, 호스트 삽입 스크립트 제외 빌드와 일치. 앞서 v49를 별도 배포하고 기준점 저장 후 반영.
- 원본 고급 기술·IK·카메라·게임 물리 유지. 기존 웹 v2 모델 위에서 얼굴과 팔 조명 통일, 턱·귀·목선·눈·헤어·묶은 머리 변형, 둥근 소매·무릎, 허리와 허벅지 연결, 끈과 발목 스트랩·밑창이 있는 부츠를 구현. 외부 GLB 도입이나 전신 스켈레톤 교체는 하지 않음. 조끼는 봉제선에 맞춘 격자와 화면 크기·줌에 따른 두 단계 LOD. 기본 남성 98,800→근접 83,346·원거리 57,126 삼각형, 여성 86,440·60,220개. 별도 드로콜 증가 없음. 상용 단일 HTML 998,881바이트.
- 테스트 542개, 고급 기술 400착지 통과. 인앱 브라우저 812×375, 667×320, 390×844에서 세 시점·줌·선수와 장비 선택·Indy Tantrum to Blind 자동 시범·수동 복귀 등을 나눠 검증. 실기기 FPS·발열 미확인. 근접 시 일부 조끼와 소매·골반의 경계, 랩·고회전 로프 교차가 남는지 추가 확인. 다음 우선순위는 일반 휴대폰 거리의 동작 가독성과 실제 사용자 피드백. ASJ 원본·회사 프로젝트 제외.

## 2026-12-25 19:51 KST · v49 모델링 전 원웨이크 물리 보정 기준점

- [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/29e9a3d0096004c49cf15db700ea93827ede437a) 및 [물리 코드](https://github.com/jongsunP/wake-ride/commit/de31f88a85dc3059dc2b5312211c6c47b9e1fd05). 개발 V2 Sites 26 62fa687b, 상용 42 20cde189. 둘 다 공개 주소 HTTP 200, 호스트 삽입 스크립트 제외 빌드와 일치. 모델 변경 제외.
- 슬라럼을 나갈 때 원웨이크 대기가 즉시 0.20초로 바뀌던 경계만 보간. 오른쪽 최대 조향 x=2.007→2.065m에서 한 틱 차이 착지점 편차 2.426→0.172m. 웨이크에 닿고 넘어가는 차이는 유지. 진자·알리·투웨이크·기본 높이·공중 조작 고정은 유지. npm test 534개, 고급 400착지 통과. 웹 이동·점프 시 방향 잠금과 버전 확인.
- 사용자 지시로 값 보정 배포 후 모델링 개발. 콘텐츠·리워드 보류. 기존 상세판 남성 98,800 삼각형, 조끼 58,016. 실기기 미검증. 이후 모바일 부담·손발 위치와 동작을 유지하면서 모델을 개선.

## 2026-12-25 19:34 KST · v48 랩과 고급 기술

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 25, 배포 appgdep_6b2e4660b99c81918a0481b31b40a92f, 소스 c3b2f204. [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 41, 배포 appgdep_6b2e4691513081919f95de04a4384ffe, 소스 e65ab05f. [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/a312263fffead807e78a2193263abd351fbef413)은 상용 소스와 같은 트리. 일반 주소 HTTP 200과 v48 표시를 확인했고 호스트 삽입 스크립트를 제외하면 각각 최종 산출물과 동일합니다. V2는 검색 차단과 탭 제목만 다릅니다. 직전 [v47](https://github.com/jongsunP/wake-ride/commit/6db309e91024613da2cb8d2446c01f7838982309)도 V2 24 및 상용 40에 배포한 다음 보강했습니다.
- 기존 14개와 신규 50개로 시범 총 64개. 랩 18개에는 일반 스핀으로 보여 주는 Cuffed와 Mummy Wrapped 두 가지 진입 예시 포함. 자동 기술에서 전체·고급·HS·TS·Wrap·Olé로 찾고, 고급 시범에서 직접 타기로 현재 코스에 예약. 수동은 고급(X), Wrap(Z), QWER 또는 터치. 방향과 스탠스별 기술을 골라 화살표 끝에서 놓으면 실제 복귀 후 팝. 준비 시점이나 JUMP를 먼저 누르고 웨이크에 닿기 전에도 선택 가능. 스위치 진입은 FSpin 180° 착지로 준비. 기존 연습과 프리라이딩 기본 판정은 유지.
- v47에서 메인 그립과 짧은 T, 올레, 공중 패스, 재포착, 되감기를 독립적으로 연출하고 두 스탠스의 진입과 착지, 경로와 회전량을 판정. [Zero 실사](https://www.wakeboard.com/tricks/wkb47-3-to-3-or-zero), [Big Worm 실사](https://www.wakeboard.com/tricks/wkb176-big-worm), [Moby Dick](https://www.wakeboard.com/tricks/wkb96-moby-dick), [Dum Dum](https://www.wakeboard.com/tricks/wkb57-dum-dum), [Whirlybird 540](https://www.wakeboard.com/tricks/wkb102-whirlybird-540), [랩 진입](https://www.wakeboard.com/grabs) 사례와 교습을 참고했습니다. 영상·음원은 게임에 포함하지 않았습니다.
- 사용자가 제공한 영상만드는남자VM의 [스핀](https://www.youtube.com/watch?v=CzWjVC5qlAs), [프론롤](https://www.youtube.com/watch?v=AIuo0R9MRMA), [백롤](https://www.youtube.com/watch?v=_k1tJrx85f0), [텐트럼](https://www.youtube.com/watch?v=tH6BeRq88CA)을 ASJ와 게임의 한국어 도메인 참고로 남깁니다. 한국어 자동 자막의 표기와 숫자에는 오인식이 있어 실사 일부 및 영문 기술표와 교차 검토했습니다. v48에 Elephant, Moby Dick 540·720, Back Mobe 540, KGB 540, Double Back Roll, Double Half Cab Roll, TS Roll to Revert·Blind 추가. Whirlybird 720의 머리 위 그립과 Whirlydick의 후반 패스, Moby Dick 720의 두 차례 패스 경로를 구분합니다.
- ASJ에서 볼 점. 이륙 전 등 뒤 사전 그립, 작은 T를 놓는 시점, 주 핸들의 허리 뒤 교체 횟수와 머리 위 통과, 재포착, 착지 때 그립과 리드 발을 따로 관찰합니다. 블라인드 착지와 가려진 실제 패스를 구분합니다. 프론롤 FS 540은 공중 패스 유무로 Crow Mobe 540·Big Worm을 구분합니다. 순회전이 0인 Elephant는 Scarecrow의 180° 뒤 되감기, Zero는 360° 뒤 되감기입니다. 진입·착지 두 장으로 판단하지 않습니다. 노출되지 않은 손은 추정으로 남깁니다. ASJ 앱·서버·분석·네이티브 빌드는 변경하지 않았습니다.
- v48에서 테스트 533개 통과. 50개 추가 항목을 양 스탠스와 4개 입력 시점으로 검증한 400회 착지 확인. 브라우저 667×320, 740×360, 812×375, 390×844에서 v47~48 UI와 주요 시범, Mummy Wrapped 실제 수동 착지·도감 반영, Elephant 리와인드와 두 패스 표시 확인. 휴대폰 실기기와 모든 기술의 실사 1:1 대조는 미검증입니다. 다음에는 보트와 측면에서 고속 전환 시 일부 파생기의 로프·브라이들과 팔·조끼·데크의 짧은 교차를 더 줄이고 실기기 피드백을 확인합니다. 아래 고유명 조사 기록의 미구현 표기는 v46 당시 시점입니다.

## Zero, Mobes and Olé

2026-12-25 고유 기술명 후속 조사. 이름을 먼저 확인하는 단계이며 게임과 사이트는 v46 그대로입니다. 동작 설명은 보트 웨이크보드 기술표와 교습 자료 기준입니다. 대회 클립은 수록 정보만 확인했습니다. 한국어 통용 표기와 사용자가 기억하는 명칭은 미확정입니다.

- **제로 후보**. [Zero 또는 3 to 3](https://www.wakeboard.com/tricks/wkb47-3-to-3-or-zero)은 HS FS 360을 한 뒤 공중에서 BS 360을 되감습니다. [Massi Piffaretti 인터뷰](https://alliancewake.com/wake/redbull-name-that-trick/)에서도 순회전 0°라 Zero를 제안합니다. 해당 사전의 대회 예시는 Wrapped 진입입니다. [Switch Zero](https://www.wakeboard.com/tricks/wkb216-switch-3-to-3-or-zero)도 있습니다. [3 to 1](https://www.wakeboard.com/tricks/wkb46-3-to-1)은 돌아오는 회전이 180°입니다. 별개 기술 [009](https://www.wakeboard.com/tricks/wkb172-009)는 TS FS Osmosis 540에서 Olé 360을 이어 갑니다.
- **HS Back Roll**. [Back Mobe 또는 Mobius](https://www.wakeboard.com/tricks/wkb86-back-mobe)는 FS 360 패스입니다. KGB는 BS 360입니다.
- **HS Front Flip**. [Front Mobe 또는 Slim Chance](https://www.wakeboard.com/tricks/wkb111-slim-chance)는 FS 360이고 [Front Blind Mobe](https://www.wakeboard.com/tricks/wkb117-front-blind-mobe)는 BS 360입니다.
- **TS Front Roll**. [Scarecrow](https://www.wakeboard.com/tricks/wkb48-scarecrow)는 FS 180, [Crow Mobe](https://www.wakeboard.com/tricks/wkb50-crow-mobe)는 FS 360, [Dum Dum](https://www.wakeboard.com/tricks/wkb57-dum-dum)은 BS 360입니다. [Wrapped Dum Dum](https://www.wakeboardingmag.com/blog/how-to/higher-learning-wakeboarding/2000/04/02/the-wrapped-dum-dum/)과 [Skeezer](https://www.wakeboard.com/tricks/wkb51-skeezer)도 구별합니다. Skeezer는 스위치로 들어가는 Crow Mobe입니다.
- **머리 위로 핸들을 돌리는 고유 기술**. [Whirlybird](https://www.wakeboard.com/tricks/wkb101-whirlybird)는 HS Tantrum에 앞손 Olé BS 360입니다. 같은 회전의 [Moby Dick](https://www.wakeboard.com/tricks/wkb96-moby-dick)은 공중 패스입니다. [Big Worm](https://www.wakeboard.com/tricks/wkb176-big-worm)은 TS Front Roll에 Olé FS 540입니다. [옛 심판 자료](https://jugewake.wordpress.com/wp-content/uploads/2013/03/b-trick-list-wakejudge1.pdf#page=3)의 Big Wurm도 같은 기술입니다. [Crow Mobe 540](https://www.wakeboard.com/tricks/wkb52-crow-mobe-540)과 구별하고, [Big Johnson](https://www.wakeboard.com/tricks/wkb61-big-johnson)은 FS 720입니다.
- **다른 모브 후보**. [X-Mobe](https://www.wakeboard.com/tricks/wkb66-x-mobe)는 스위치 Pete Rose입니다. [S-Mobe](https://www.wakeboard.com/tricks/wkb148-s-mobe)는 HS Raley 계열에서 머리 위 360 뒤 핸들 패스 360을 잇습니다.
- **게임과 분석에서 볼 점**. Scarecrow, Crow Mobe, Back Mobe는 v46의 시범·판정에 이미 있습니다. 추가 후보는 단순 각도 합산만으로 판정하기 어렵습니다. Zero의 방향 반전, Whirlybird와 Big Worm의 Olé, 랩 진입과 착지를 별도로 보고 고유 이름 하나로 표시하는 방안을 검토합니다. 동작 제작 시에는 각 기술의 실제 타이밍과 축을 다시 영상으로 대조합니다.

## Wrapped

2026-12-25 보트 웨이크보드 명칭 조사. 게임은 [v46](https://github.com/jongsunP/wake-ride/commit/7ebbdd2e7e8653a25eba48e64b785c73d95f8300) 그대로입니다. 자동 시범은 14개이고 KGB·Crow Mobe·Tantrum to Blind 등을 구분합니다. 등 뒤에 미리 감고 진입하는 동작과 머리 위로 넘기는 경로는 아직 별도로 구현하지 않았습니다. 아래는 [기술 사전](https://www.wakeboard.com/)과 [보트 심판 교육용 기술표](https://jugewake.wordpress.com/wp-content/uploads/2013/03/b-trick-list-wakejudge1.pdf)에서 대조한 통용명입니다. 공식 점수표로 쓰지 않습니다.

- **진입**. [Wrapped](https://www.wakeboardingmag.com/how-to-wrapping-up/)는 이륙 전부터 감은 상태입니다. 대표적인 BS 랩은 뒷손이 등 뒤로 메인 핸들을 잡고 앞손이 작은 랩 핸들을 잡습니다. 팝 후 보조 핸들을 놓으면서 풀립니다. 회전 방향과 잡는 손을 같이 기록합니다. 두 손이 모두 등 뒤에 있으면 Cuffed, 앞손이 메인 바를 잡고 팔을 교차한 랩은 Mummy Wrapped로 구별합니다. [그립 사진 및 대회 클립](https://www.wakeboard.com/grabs)
- **공중**. Handle Pass는 손 사이에서 바를 넘기고 Olé는 핸들을 머리 위로 돌립니다. 핸들 경로와 손의 교체 시점을 확인합니다. 스핀 방향은 FS·BS로 별도 기록합니다.
- **착지**. Blind는 핸들을 등 뒤에 든 채 착수합니다. 랩 진입과 블라인드 착지는 한 기술에 모두 있을 수 있습니다. 대회 영상에 나온 [3 to 1](https://www.wakeboard.com/tricks/wkb46-3-to-1)은 HS FS 360 뒤에 BS 180을 되돌리는 동작입니다. [실제 예](https://www.wakeboard.com/grabs)에는 랩 진입, Stalefish, 블라인드 착지가 함께 붙습니다. 순회전량만으로 이름을 정하면 구분할 수 없습니다.

| 기본 동작 | 추가 동작과 핸들 경로 | 통용명 |
|---|---|---|
| HS Tantrum | BS 360 패스 / 앞손 Olé / 랩 진입 | [Moby Dick](https://www.wakeboard.com/tricks/wkb96-moby-dick) / [Whirlybird](https://www.wakeboard.com/tricks/wkb101-whirlybird) / [Wrapped Moby Dick](https://www.wakeboardingmag.com/blog/how-to/higher-learning-wakeboarding/2009/05/15/how-to-bring-back-wrap-moves/) |
| HS Tantrum | BS 720 전부 머리 위 / 첫 360만 머리 위, 다음 360은 패스 | Whirlybird 720 / [Whirlydick](https://www.wakeboard.com/tricks/wkb104-whirlydick) |
| HS Back Roll | BS 360 패스 / Olé / 랩 진입 | KGB / [Big Mac](https://www.wakeboard.com/tricks/wkb85-big-mac) / [Wrapped KGB](https://www.wakeboardingmag.com/blog/how-to/higher-learning-wakeboarding/2004/05/19/wrapped-kgb/) |
| HS Back Roll | 랩 진입으로 Back Roll / 랩 진입으로 Back Mobe 540 | Blender / [Discombobulator](https://www.wakeboard.com/tricks/wkb88-discombobulator) |
| HS Front Flip | FS 360 / 랩 진입 FS 360 | Slim Chance / [Remix](https://www.wakeboard.com/tricks/wkb114-remix) |
| TS Back Roll | FS 360 / BS 360 / 랩 BS 180 / 랩 BS 360 | Pete Rose / [Blind Pete](https://www.wakeboard.com/tricks/wkb67-blind-pete) / [Special K](https://www.wakeboard.com/tricks/wkb69-special-k) / [Slurpee](https://www.wakeboard.com/tricks/wkb70-slurpee) |
| TS Front Roll | BS 180 동시 패스 / 뒤늦은 BS 180 / BS 360 | [Tootsie Roll](https://www.wakeboard.com/tricks/wkb56-tootsie-roll) / [Late Tootsie](https://www.wakeboard.com/tricks/wkb388-late-tootsie) / [Dum Dum](https://www.wakeboard.com/tricks/wkb57-dum-dum) |
| TS Front Roll | FS 360 / 스위치 진입 FS 360 | Crow Mobe / Skeezer |
| HS Raley | FS 360 패스 / BS 360 패스 / BS 360 머리 위 | 313 / Backside 313 / [S-Bend](https://www.wakeboard.com/tricks/wkb143-s-bend) |

[Iron Cross](https://www.wakeboard.com/tricks/wkb99-iron-cross)와 [Wrecking Ball](https://www.wakeboard.com/tricks/wkb100-wrecking-ball)은 같은 사전에 HS Wrapped Tantrum + BS 360으로 실려 있습니다. 추가 차이가 확인될 때까지 별도 동작으로 단정하지 않습니다. Wrapped KGB는 선수 교습에서 Mexican Back Roll을 쓰는 사례도 있어 기존 KGB에 랩 핸들만 추가하면 되는지 영상 대조가 필요합니다.

[WWA 2023 세계선수권 기록](https://www.thewwa.com/cory-teunissen-and-zahra-kell-win-the-2023-nautique-wwa-wakeboard-world-championships-presented-by-gm-marine/)에 Wrapped KGB, Tail Grab Wrapped HS 540, Nose Grab Crow Mobe 540, Blind Pete, Whirly 7이 등장합니다. 다음 검토는 [Wrapped TS BS 180과 HS FS 360](https://www.wakeboardingmag.com/how-to-wrapping-up/)으로 진입과 풀림을 먼저 구분하고 기존 KGB와 Wrapped KGB를 나란히 보는 순서를 제안합니다. 사용자 확정 전이며 구현과 배포는 진행하지 않았습니다.

## 2026-12-25 18:13 KST · v46 텐트럼·토백롤 팝과 공중 자세

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 23, 배포 appgdep_6b2e33126b288191932d1918227c5fd5, 소스 7c7c8ef2f2e2cdefde6ba5c4bd93c631e5a3962a. [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 39, 배포 appgdep_6b2e334b72888191bb792c626aa513ef, 소스 b382fc32685b5b474fb7b113b17d159a2e4fa9ec. [GitHub main](https://github.com/jongsunP/wake-ride/commit/7ebbdd2e7e8653a25eba48e64b785c73d95f8300)과 상용 트리 일치. V2 확인 후 상용 배포. 두 곳 모두 비로그인 HTTP 200과 v46 확인. 호스팅 삽입 스크립트 제외 빌드 일치, 두 기본판 간 차이는 V2 제목과 검색 제외 메타입니다.
- 이륙에서 머리와 가슴을 세우고 다리가 상승한 뒤 배면 자세가 형성되도록 수정했습니다. 손잡이를 든 팔과 인디 텐트럼 투 블라인드 그랩 해제 시 간섭도 보정했습니다. 데크 축·입력·비거리·판정과 다른 기술의 회전은 유지했습니다. v45에서 이른 개방을 강제하던 테스트를 순서 검증으로 바꾸고, 이륙 좌표가 반전되지 않던 스위치 테스트를 실제 양쪽 앞발 시뮬레이션으로 교체했습니다.
- 자동 테스트 509개 통과. 고해상도와 Lite, 남녀, 양발의 대상 21,088자세에서 검사한 팔·몸 관통 및 그립 이탈 0건. 현행 로프 형상으로 시점별 48,976개씩 두 설정의 교차 검사 통과. 내장 브라우저 보트 시점에서 Tantrum to Blind의 팝, 상승, 배면과 착지, 수동 복귀 및 일시정지 v46 확인. 휴대폰 실기기 미검증. ASJ 앱과 분석 엔진 변경 없음. 다음은 v46 체감 피드백입니다.

## 2026-12-25 15:30 KST · v45 슬라럼과 어프로치 구분, 팔꿈치 개선

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 22, 배포 appgdep_6b2e0d3bc5fc8191af81fc5dc252f13b, 소스 dc3f4e46be58783672adc9a6164d0eaacd3a2001. [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 38, 배포 appgdep_6b2e0d5f89008191a581a7d33124de60, 소스 3cd15ec90ac5126fa870ebc2b50ff3f4ef149308. 개발 검증 후 상용 배포 성공. 두 주소 비로그인 HTTP 200, v45. 호스팅 삽입 스크립트 제외 각 빌드와 동일, 개발판 제목·검색 제외 메타 외 동일. [GitHub main](https://github.com/jongsunP/wake-ride/commit/08e994f0b3a008d02e99bcf9ed1d1ba1202a5939)과 상용 소스 트리 일치.
- 위 BBP 기준으로 슬라럼과 복귀 자세를 분리했습니다. 기존 로프 원호의 수면 상대 전진분을 데크·시선·몸의 기대기·물보라에 연결했습니다. 이동 속도나 점프 타이밍을 바꾸지 않았습니다. 복귀에는 슬라럼 가속분을 더하지 않으며 횡이동을 포함한 합성속도를 보트 속도로 고정하지 않습니다. 게임 표본에서 토사이드 바깥 구간의 가슴과 골반 방향 차이는 약 42도에서 2도로 줄었습니다.
- 옆구리에 붙은 팔꿈치 위치를 유지하면서 접히는 안쪽 근육의 부피, 바깥쪽의 뼈와 피부 곡면을 수정했습니다. 팔 한쪽당 바깥 접힘 부근에 정점 144개, 삼각형 288개 추가. 백사이드 540에서 두꺼워진 팔과 브라이들이 겹쳐 팔과의 간격 계산을 보정했습니다.
- 자동 테스트 507개 통과. 로컬 브라우저 보트 시점 ‘준비!’와 복귀 조향, 일시정지 v45 확인. 팔 중심선과 조끼 2,408프레임, 패스 15,080자세, 배면 동작 4,560자세, 시점별 기본 남성·Lite 여성 각 11,152자세의 관련 교차 검사 통과. 휴대폰 실기기 성능 및 체감은 미검증. ASJ 앱과 분석 엔진은 유지. 다음 시작점은 v45 사용자 피드백입니다.

## 2026-12-25 15:14 KST · v44 슬라럼과 토사이드 자세, 장비와 기술 버튼

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 21, 배포 appgdep_6b2e094d41e481918395a176c684b3d0, 소스 539f32875ee9d5100d08cd3fb6551d8df6f8e542. [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 37, 배포 appgdep_6b2e0981f2608191acb9ffa7d45f59e3, 소스 5a6fc7d613d683e7d32fb19c7271a85a2cd0360c. 개발 확인 후 상용 배포 성공. 두 공개 주소에서 비로그인 HTTP 200과 v44 확인. 호스팅이 덧붙인 스크립트를 제외하면 각 빌드와 일치합니다. 개발판 제목·검색 제외 메타 외 게임 동일. [GitHub main](https://github.com/jongsunP/wake-ride/commit/b4d17b576c141577bf75871a698313e327614862)과 상용 Git 트리 동일.
- 오늘 피드백을 위 BBP 관찰 기준에 반영했습니다. 평주행·슬라럼에서 앞다리를 펴고 웨이크 진입·다운·착수 시 굽힙니다. 토사이드 다운은 골반과 어깨를 따로 돌리고 핸들을 당깁니다. 굽힌 팔꿈치는 손과 어깨를 고정한 상태에서 옆구리 가까이로 유도합니다. 그랩·패스 등 전용 자세는 유지합니다. 보트 시점에서만 주선의 화면 굵기를 제한하고 차분한 회갈색 로프, 두껍고 끝이 구분되는 삼각 연결부, 와인색 그립을 적용했습니다.
- TS 왼쪽 버튼과 키는 Q TS Back Roll, W Scarecrow, E Front Roll, R Crow Mobe 순입니다. 터치와 연습 경로, README도 동기화했습니다. HS 배열과 점프 물리는 유지했습니다.
- 테스트 504개 통과. 내장 브라우저에서 보트 시점 Q·E 기술명과 일시정지 v44, 콘솔 오류 없음 확인. 팔과 조끼 중심선 검사 2,408프레임 교차 0건, 다리 3,928프레임 부츠 이탈 0건. 패스 15,080자세와 배면 동작 4,560자세에서 손 이탈과 바·주선 간섭 0건. 네 시점 조건의 남성 기본 및 여성 Lite 각 11,152자세에서 줄 접촉 0건. 표본 검사이며 실제 휴대폰 체감은 미검증입니다.
- 사용자가 이번 캡처 전달은 생략하고 당일 요청을 모두 반영·배포한 뒤 대기하도록 했습니다. 현재 추가 개발이나 배포 대기분 없음. 다음 시작점은 v44 실사용 피드백입니다. 원본 ASJ 앱의 미커밋 작업과 분석 엔진, 회사 자료는 그대로입니다.

## 2026-12-25 14:33 KST · v43 배면 회전과 기본 무릎 자세, 핸들 개선

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 20, 배포 appgdep_6b2dffaa2c3c8191bf706c720657a6ab, 소스 dc32ad03efa6b4ce9c0047a6c548188c4bbbdad6. [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 36, 배포 appgdep_6b2dffd418d88191abf078049cbf0477, 소스 c5163897d674a1b2e7fe48f2604635efbca9772e. 두 공개 주소 비로그인 HTTP 200, v43. 게임 본문·CSS·JS 모두 동일하고 검증 파일과 일치합니다. [GitHub main](https://github.com/jongsunP/wake-ride/commit/55355976ac64a395c8351c5c5c6d0297cf128f68)과 상용 소스 트리가 일치합니다.
- 힘을 덜 쓰는 기본 주행에서 무릎 사이를 좁히고 양다리를 조금 폈습니다. 게임 데크 방향의 무릎 간격 49→42cm. 커팅·이륙 준비·착지에서 깊게 굽히고 덕 스탠스와 골반 열림은 유지합니다. 주선은 블루, 삼각 연결부는 민트, 그립은 아이보리와 짙은 끝마개입니다. 줄 굵기 유지.
- 텐트럼과 토백롤이 로프를 따라 회전하면서 한 발이 먼저 올라가던 현상을 줄였습니다. 배의 길이 방향으로 데크와 회전축을 정렬해 가슴 → 골반 → 두 발이 넘어갑니다. 토백롤은 토 엣지 진입과 늦은 뒷손 해제를 유지합니다. 바가 팔을 스치던 초반과 뒤집힌 자세도 보정했습니다. 프론트롤과 조작 및 점프 물리는 유지합니다.
- 같은 레귤러 단독 기술 시범, 회전 20~330°에서 양 바인딩의 최대 수직 차이는 v42→v43 텐트럼 33.34→2.46cm, 토백롤 13.82→2.77cm. 테스트 498개 통과. 양 스탠스·남녀 모델 배면 기술 4,560자세와 기존 복합기 등 15,080자세 검사에서 지지 손 이탈 및 팔·몸통과 줄·바 교차 0건(손 6.5cm 이내 제외, 일부 표본 중복). 측면 등 11,152자세 로프 간섭 0건. 내장 브라우저 844×390, 세 시점 확인. 키보드로 HS Tantrum·TS Back Roll·TS Front Roll 투웨이크 CLEAN, 일시정지 v43, 콘솔 오류 없음. 실제 휴대폰 체감은 별도 미검증.
- 다음에는 두 배면 동작이 실제 영상과 사용자 시점에서도 자연스러운지 확인합니다. 이번에는 아래 코칭 글과 장비 자료, 사용자 설명, 게임 모델 비교로 검토했습니다. 원본 경기 영상을 프레임별 대조하지 않았습니다. ASJ 앱과 분석 엔진은 변경하지 않았습니다.

## 2026-12-25 14:09 KST · v42 기본 주행, 인버트 동작과 글라이드 활강

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 19, 배포 appgdep_6b2df9ff564c8191a3143b9aec44af78, 소스 9c25ba0fa9b7b92f1e1b9c8a5ac4eec0e50b7fc0. 개발 공개판과 Lite 및 비교판 검증 후 [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 35, 배포 appgdep_6b2dfa2a2e208191a82f85d5f9fb1a6f, 소스 95bc00f36a6a71d126d838096471e4fa7d3003ec. 모두 성공. 두 기본 주소에서 비로그인 HTTP 200, v42 본문·CSS·게임 JS 일치. [GitHub main](https://github.com/jongsunP/wake-ride/commit/881dcbf67cc979e9d7976077c523f4f9a3bc6848)과 상용 트리 fd5bbc88c22096b9b7412fe342fa4beb86710171 일치. 사용자 변경 전까지 매번 개발 확인 후 상용에도 함께 반영.
- 게임 조정값. 기본 주행 시 뒷발 아래 데크 바닥은 수면 아래 약 2.4cm, 앞발 아래는 수면 위 약 2cm. 로프는 채도를 낮춘 적갈색(#a66243)으로 바꾸고 주선 반지름을 8→5.5mm, 손잡이 갈래를 5→3.6mm로 줄였습니다. 그립은 차분한 황색입니다. 팝 직전 텐트럼 데크가 선수 방향에 정렬되고, 프론트롤 파생기에서 어깨·골반·팔이 함께 움직입니다. 크로우모브의 손목 급회전과 줄이 팔을 스치는 구간도 보정했습니다.
- 게임의 강한 복귀 투웨이크에서 글라이드는 최고점과 팝 속도를 유지하고 수평 감속과 하강을 완화합니다. 동일 조건 일반 점프 대비 수동 8.264→8.950m, 1.575→1.675초. 자동 복귀 8.117→8.838m, 시범 8.179→8.711m. 이륙 후 늦게 펼치면 효과가 줄어들고 정점 이후 시작, 알리와 바깥으로 나가는 원웨이크에는 추가 비거리가 없습니다. 공중 조향 잠금 유지.
- 테스트 493개 통과. 내장 브라우저 844×390에서 세 시점, 수동 TS Front Roll·HS Tantrum·TS Raley 투웨이크 CLEAN, 일시정지 v42, 콘솔 오류 없음. 자세 15,080건에서 손 이탈 및 팔·몸통과 줄·바의 교차 0건(쥔 손 6.5cm 이내 제외), 측면 등 11,152건 간섭 0건. 데크 경사로 카메라별 투영 길이가 달라져 키 비교 시 선수만 측정하고 잘림 검사는 데크까지 포함. 카메라 설정은 유지. 실제 휴대폰 터치·성능 체감은 미검증. 원본 ASJ 앱과 회사 작업 변경 없음.

## 2026-12-25 13:44 KST · v41 주행 시선, 팔다리, 텐트럼 데크와 로프 개선

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 18, 배포 appgdep_6b2df453d69c8191aa5de61c480f401f, 소스 4288a51545759af6fad07d91ca41fa5f1499e976. [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 34, 배포 appgdep_6b2df48b8e6c819184d2d7923cf38d9e, 소스 12f8b0f74090c9ee0b5d66b94a8cdcdf6a3bc1f1. 모두 성공. [GitHub main](https://github.com/jongsunP/wake-ride/commit/1abcacdda0265b4058eacdb17c310a83b2a453d5)과 상용 트리 8776d67610031ceb34e58bf51c820e6b2f3998d7 일치. 두 공개 주소의 비로그인 HTTP 200, v41 게임 본문·CSS·스크립트 일치 확인. 개발 일반·Lite·비교판도 검증했습니다.
- 사용자 최신 기준은 슬라럼을 포함한 기본 주행 시선이 진행 방향을 따르는 것입니다. 배를 보는 v40 동작을 제거하고 노즈는 직진 기준 약 2.8도 위로 들었습니다. 골반은 데크와 별도로 열고 앞다리를 길게, 뒷다리를 더 굽히며 앞팔은 가깝게 뒷팔은 더 길게 뻗습니다. 반대 스탠스와 스위치에서는 역할을 바꿉니다. 기술별 전용 자세는 유지합니다. HS Tantrum에서 이륙 직전 배 쪽으로 꺾이는 노즈 각도만 수정했습니다. 자동 복귀 이륙 직전 진행 약 39.8도, 데크 25.4도에서 39.7도로 개선. 레일 전환과 가슴을 열어 골반부터 넘기는 배면뛰기 자세 유지. 로프 주황, 직선·처진 주 로프 굵기 20% 축소, 노란 그립에 주황 끝단.
- 테스트 488개 통과. 일반 주행 2,680프레임 시선과 진행 방향의 최대 차이 0.24도, 손 이탈 0건. 시범 등 14,920자세에서 손 이탈·팔·몸통과 줄 및 바 충돌 0건(쥔 손 6.5cm 이내 제외). 내장 브라우저 844×390 세 시점에서 로프와 자세 및 준비 후 HS Tantrum 투웨이크 CLEAN 확인. 점프 물리·키 입력·카메라 설정과 ASJ 앱은 변경하지 않았습니다. 실제 휴대폰 사용감은 별도 미검증. 다음 변경도 개발 확인 후 상용에 반영합니다.

## 2026-12-25 13:20 KST · v40 점프 전환, 텐트럼과 주행 자세, 양쪽 배포

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 17, 배포 appgdep_6b2deeca09b4819193ea7cd1b5d2e4f6, 소스 1492aa8b20fc5200e890e3336059f42291d666b8. [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 33, 배포 appgdep_6b2deefd29f08191955d3e80406f27c1, 소스 1023d8b20c433aec2e91267c084207773e730f5e. 모두 성공. [GitHub main](https://github.com/jongsunP/wake-ride/commit/aca84a28349bb465ebcc6b6a9b022ef302dea079)과 상용 소스의 트리 4e28dd5152dad4d7dc809241387374d00c66267e 일치. 두 기본 주소 비로그인 HTTP 200, v40 본문·CSS·스크립트 일치 확인. 개발 Lite·비교 페이지도 배포 내용 대조 완료. 기존 방침대로 개발 확인 후 상용에도 반영하며 ASJ 분석 앱·회사 프로젝트는 제외합니다.
- 사용자 기준은 높이뛰기 배면뛰기 같은 Tantrum입니다. 엣지를 바꾸고 가슴과 어깨를 먼저 열어 골반부터 높게 지나간 뒤 다리를 회수합니다. HS Back Flip은 무릎을 당기는 자세를 유지합니다. 수동·자동, 양 스탠스에 적용했습니다. 직진할 때 데크 노즈는 앞을 향하고 골반과 어깨, 양 무릎과 팔꿈치는 각각 다르게 회전합니다. 어깨는 줄에 기대고 무게중심은 약간 뒷발로 둡니다. 바깥으로 나갈 때는 배를 보고 어프로치 시선은 유지합니다.
- v39 검토 네 가지를 구현했습니다. 준비 후 정점 안쪽 0.326m와 0.390m에서 수동 점프 시 비거리 4.83m와 4.01m, 상승량 1.36m와 1.11m입니다. 정상 준비 팝은 8.12~8.26m를 유지합니다. 공중 타워~바 중앙 14.89m 상한, 텐트럼 손목·회전 중 데크와 줄 접촉 보정, 기술별 트립과 압력에 따른 초기 회전 차이, 스위치와 경사를 반영한 뒷발·앞발 순차 착수. 타이밍과 수치는 게임 조정값입니다.
- 추가로 시범 14종 비거리 8.05~8.18m에 맞춰 반대편 경사면 착지. 블라인드 직후 새 입력 시 빠른 핸들 회수와 선택한 기술 보존, 진행 방향은 별도 계산. 스탠스 변경 시 다시 시작 안내. 가로 667×375에서 큰 버튼 적용 확인, 극소형 화면은 공간상 확대 제한 유지.
- 테스트 485개 통과. 5,076회 조향·비거리 검사에서 공중 조향 차이 및 낙수 0건. 14,920자세의 바·팔·몸통 교차와 손 이탈 0건(쥔 손 6.5cm 이내 제외). 내장 브라우저 667×375 스탠스·버튼 설정, 구피 HS Tantrum 투웨이크 CLEAN, 390×844 큰 버튼 배치 확인. 실제 기기 터치·발열 미검증. 다음 평가는 실제 휴대폰에서 시선과 텐트럼의 아치, 블라인드 후 연속 입력 체감 중심으로 진행합니다.

## 2026-12-25 11:45 KST · v39 슬라럼 복귀 관성, 운동역학 검토 및 양쪽 배포

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 16, 배포 appgdep_6b2dd87218188191bbb5a6dde6660c4e 확인 후 [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 32, 배포 appgdep_6b2dd8ab04308191a33dc76401325283 성공. 두 기본 주소 비로그인 HTTP 200, v39 게임 본문·CSS·JS 일치. 개발 Lite·비교 화면도 검증한 빌드와 일치.
- [GitHub main](https://github.com/jongsunP/wake-ride/commit/64eaca3e21e3bff3dbf9bc8e290e8a33005a7f70)과 상용 소스 e2af3e112b08b31515712f9ed94c13759bbf5da9의 트리 2bbf3a73cacf6091b049ca79476d5fffd7528bc4 일치. 개발 소스 26fdc27960bc45fce5f424d6f792afe44cdd4c8d. ASJ 앱·분석 및 회사 영역 변경 없음.
- 바깥에서 안쪽으로 커팅하는 동안만 견인 호를 따라 돌아온 전후 거리로 추가 힘을 계산합니다. 사용자 조향으로 폭을 선택하며 준비 전 수동, 준비 후 귀환과 공중 조향 잠금을 유지합니다. 가운데와 바깥으로 나가는 동안은 거리 보너스가 없습니다. 손을 뗀 뒤 점프하는 순간의 속도 복원을 없애고 감속을 연속화했습니다. 평수·정점 제자리 높이는 35cm·72cm를 유지하고 짧은 원웨이크의 수면 이격을 유지하기 위해 오르막 예측 상승분 계수만 1.18에서 1.26으로 조정했습니다. 기술 보조가 빠른 경사면 착수를 고려합니다.
- 게임 내 보트 중심에서 5/7/10m에서 방향을 바꾸고 최대 조향으로 복귀해 4.1m에서 버튼 입력 시 상승량 0.82/0.98/1.24m, 비거리 2.40/2.73/3.26m. 40%·70% 조향도 증가, 준비 수동 횡단 8.26m 유지. 테스트 467개 통과. 공중 조향 5,076회 차이와 낙수 0건. 짧은 점프 9,000조건 중 원웨이크 7,573건 모두 최대 수면 이격 28cm 이상. 내장 브라우저 844×390에서 OUT → IN 및 준비 후 WAKE TO WAKE 착수, 메뉴 v39 확인. 임시 서버 종료. 실폰 체감 미확인. 다음에도 개발 확인 후 상용 동일 반영.

### 웨이크보드 운동역학 검토

- 커팅과 팝. [Darin Shapiro의 코칭 설명](https://www.wakeboardingmag.com/blog/how-to/higher-learning-wakeboarding/2000/04/02/edging-jumps/)에서 바깥 턴부터 웨이크까지의 점진 가속을 진자에 비유합니다. [Oli Derome의 보트 접근 설명](https://www.wakeboardingmag.com/blog/how-to/higher-learning-wakeboarding/2014/01/23/how-to-do-it-all-with-oli-derome/)에서는 엣지와 기술별 진입, 테일까지 램프를 쓰는 과정을 구분합니다. [견인 스포츠 실측 연구](https://doi.org/10.1007/s12283-023-00432-6)도 조작에 따라 선수 속도와 견인력이 달라짐을 보여 줍니다. 진자 비유는 가속 감각에 유용합니다. 실제 가속에는 보트 견인과 보드에 작용하는 물의 힘이 관여합니다. 이번 버전의 폭에 따른 보너스는 쉬운 조작을 위한 게임 규칙이며 실제 운동방정식을 추정한 결과는 아닙니다.
- 다음 1순위는 준비 후 늦은 팝의 급격한 전환입니다. v39 오른쪽 수동 복귀 시 첫 정점 기준 안쪽 0.326m와 0.390m에서 이륙하면 비거리 7.86m와 3.64m, 상승량 2.02m와 0.98m입니다. 약 6cm 차이에 보조가 끊깁니다. 준비 상태와 정상 투웨이크 보장은 유지하고 뒤늦은 팝은 첫 웨이크의 남은 경사에 따라 보조를 점진적으로 줄이는 방안을 검토합니다.
- 다음 2순위는 플립의 줄 길이입니다. v39 수동 풀 커팅에서 타워 고리와 핸들 중앙 사이 직선거리는 기준 14.89m에 대해 Raley 최대 14.90m, Tantrum 15.35m, HS Back Flip 15.51m입니다. 짧아지는 구간은 줄이 느슨해질 수 있지만 길어지는 쪽은 자세와 그립 보정이 필요합니다. 핸들 패스·로프 관통과 함께 확인합니다.
- 기술과 착수. [Tantrum·TS Front Roll 진입 코칭](https://www.wakeboardingmag.com/blog/how-to/higher-learning-wakeboarding/2004/05/06/trippin-out/)은 트립 계열의 엣지 전환을 강조합니다. 현재도 기술에 따라 자세가 다릅니다. 다음 검토는 기술별 엣지 해제와 장력이 실제 회전 시작 시점에 미치는 영향입니다. [센서 인솔을 쓴 웨이크보더 6명 포함 현장 연구](https://pubmed.ncbi.nlm.nih.gov/39566519/)는 착수 시 뒷발·앞발별 하중을 측정했습니다. 게임은 현재 수면 경사와 상대 충돌 속도에 따라 압축을 표현합니다. 스위치 착수에 맞춰 양발이 충격을 나눠 받는 시차를 추가 검토합니다. 소규모 실측값을 보편적인 정답으로 쓰지 않습니다.

## 2026-12-25 11:25 KST · v38 공중 조향 잠금, 원웨이크 비거리·경사면 판정, 개발·상용 반영

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 15, 배포 appgdep_6b2dd3dae52881918f62c13aae2fd23a 확인 후 [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 31, 배포 appgdep_6b2dd40bd60c8191a43d784e4e4cb343 성공. 비로그인 기본 주소 모두 HTTP 200 및 v38, 게임 본문·CSS·JS 동일. 개발 Lite·비교도 검증한 빌드와 일치.
- [GitHub main](https://github.com/jongsunP/wake-ride/commit/6779a568a4e472e94b2d5a285f89cdd261a3282a)과 상용 소스 5078ba79a7cbf3f7ece245173151a580348a49fb의 트리 1cbc2e60e779fb4712fa8629fdfe3da3cf54d6a5 일치. 개발 Sites 소스 27962c4670635264103b963b4c076c986d392da0. ASJ 앱·분석 및 회사 영역 변경 없음.
- 이륙 직전 진행 방향과 속도를 유지하고 자유 주행 공중에서는 조이스틱·A/D·방향키를 잠급니다. 기술 입력은 계속 가능하고 착수 후까지 누른 방향만 첫 수면 단계에서 적용됩니다. 고속 이동은 속도에 따라 감속하고, 준비 후 첫 정점을 이미 넘긴 점프는 횡단 보조를 끕니다. 누적 거리는 통과 시 20%만 남기고 다시 쌓습니다. 늦게 뛰어도 준비된 복합기술 입력은 유지합니다.
- 이륙부터 착수까지 실제 웨이크 높이가 14cm(정점의 약 ¼)에 닿는 순간부터 해당 웨이크를 셉니다. 경사 위 제자리도 ONE WAKE, 방향 화살표는 이동할 때만 표시합니다. 평수면만 지난 점프는 OLLIE입니다.
- 테스트 460개 통과. 1,692개 조건에서 공중 좌·중립·우 총 5,076회 비교, 착지점 등 차이 0건. 중립 기준 수동 복귀 원웨이크 5.55→3.76m, 첫 립을 지난 직후 7.68→3.44m, 정상 수동 투웨이크 8.27→8.26m. 내장 브라우저 844×390에서 점프 잠금·해제, 양방향 ONE WAKE 및 메뉴 v38 확인. 임시 서버 종료. 실제 휴대폰 조작감은 미확인. 별도 지시 전까지 개발 검증 후 같은 게임을 상용에도 반영합니다.

## 2026-12-25 11:07 KST · v37 원웨이크 팝 조정, 개발·상용 반영

- [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 14, 배포 appgdep_6b2dcf7b51888191b5a89e9f013fdd41 검증 후 [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 30, 배포 appgdep_6b2dcfa370cc8191ac256baf64f7b768 성공. 두 기본 주소 비로그인 HTTP 200 및 v37, 게임 본문·CSS·JS 일치. 개발 Lite·비교 페이지도 버전 쿼리로 대조했습니다.
- [GitHub main](https://github.com/jongsunP/wake-ride/commit/ee727b3e6f56ffb2d3dc831de219f0519cc039b1)과 상용 소스 65c1ce5b42b61701471d91522b10079eb2545726의 트리 6a55e312f77ffb4a924a9ae1b31ed698e3a6c0ed 일치. 개발 Sites 소스 5edb671d1417409d372c34bf8e4c8dd686eebc81. ASJ 앱·분석·회사 영역 변경 없음.
- 사용자가 짧은 원웨이크도 웨이크 자체의 힘으로 떠야 한다고 지적했습니다. 이륙 때 실제 수면 높이에 따라 정상에서 최대 37cm 팝을 더하고 오르막에서는 0.3초 앞 수면이 높아질 양을 반영합니다. 정상에서 1.3~1.8m 구간에 걸쳐 보정이 사라집니다. 평수면 제자리 35cm, 정상 제자리 72cm, 준비 투웨이크 약 2.05m. 가로 속도와 조작에는 변화가 없으며 체공이 늘면 비거리도 늘어날 수 있습니다.
- 451개 테스트 통과. 9,000개 동일 입력 중 최대 수면 이격 28cm 미만의 원웨이크가 v36 1,059건에서 0건으로 감소(원웨이크 판정 수 4,111→4,613). 대표 약한 인아웃 9→58cm, 아웃인 16→56cm. 5,208개 진입 조건에서 최대 팝 대기 약 0.217초, 물 아래로 들어간 경우 0건. 내장 브라우저 844×390 키보드로 인아웃·아웃인·알리와 메뉴 v37 확인, 임시 서버 종료. 실제 휴대폰 조작감은 미확인. 다음에도 개발에서 먼저 확인하고 같은 버전을 상용에 반영합니다.

## 2026-12-25 10:53 KST · v36 원웨이크 판정과 조향 해제 후 관성, 개발·상용 동기화 완료

- 별도 요청이 있을 때까지 매번 개발과 상용에 함께 반영하라는 사용자 지시가 기존 v35 이전의 상용 승인 기준을 대체합니다. [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 13, 배포 appgdep_6b2dcc265ce88191bd9f1c9c26f8e3aa 확인 후 [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 29, 배포 appgdep_6b2dcc5484d48191812e931dfa98b10b 성공. 두 기본 주소 비로그인 HTTP 200 및 v36, 게임 본문·CSS·JS 일치. 개발 Lite·비교 페이지의 빌드 일치도 버전 쿼리로 확인했습니다.
- [GitHub main](https://github.com/jongsunP/wake-ride/commit/aa4f4e1be77a89b40ae140cce4516dea0f2a4808)과 상용 소스 73c791ec6fe1220c134300e8f73e9f2ca8aae984의 트리 3789a522363db5ee3003e8540cd11f79d2c4dd10 일치. 개발 Sites 소스 be8e0434973e6851396a641c00972fab86977b9d. ASJ 앱·분석·회사 영역 변경 없음.
- 사용자의 의도는 원웨이크를 더 자연스럽게 잇는 것입니다. 이륙 예측과 착지 판정을 분리하고 점프 중 실제 접한 서로 다른 웨이크를 세어 평수는 Ollie, 하나는 One Wake IN → OUT 또는 OUT → IN, 둘은 Wake to Wake로 구분합니다. 기존 정상부 허용 폭 ±0.34m를 적용하며 정지 중 미세한 흔들림은 제외합니다. 준비 후 첫 웨이크를 이미 물 위로 넘은 늦은 팝은 반대편까지 조작을 도와주되 원웨이크입니다. 회전·그랩 등 기술명은 유지합니다.
- 스틱을 놓고 점프할 때 남은 관성만 소폭 보강했습니다. 0.15초 뒤 바깥쪽 점프의 수평 비거리 약 0.48→0.65m, 정지 후 횡이동 0, 제자리 높이 0.35m. 웨이크 정상까지 기다리며 멈칫하면 경사면에서도 뜨게 하고 낮은 점프에서 보드가 수면 밑으로 파고들지 않도록 보정했습니다. 관성 조정 후 5,208가지 조건에서 경사면 보정 전후 최대 대기 0.483→0.217초, 수면 1cm 이상 침범 31→0건.
- 447개 테스트 통과. 내장 브라우저 844×390 키보드로 인아웃, 아웃인, 제자리 알리, 투웨이크 연속 착지와 메뉴 버전을 확인하고 임시 서버 종료. 실제 휴대폰 양손 조작감은 미확인. 다음에도 두 사이트 동시 반영 기준을 유지합니다.

## 2026-12-25 02:12 KST · v35 커팅 거리와 웨이크 통과 감속, 개발·상용 동기화 완료

- 사용자 요청으로 [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 12, 배포 appgdep_6b2d5210dc0c81918734d4365073bac3 검증 후 [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 28, 배포 appgdep_6b2d5246d4e48191ac2314382585952c 성공. 두 기본 주소에서 로그인 없이 HTTP 200, v35, 게임 본문·CSS·스크립트가 서로 및 각 빌드와 일치했습니다. 개발 전용 Lite와 선수 비교도 확인했습니다. 비교 페이지는 처음에 이전 응답이 한 번 나왔고 재확인 시 기본 주소로 새 코드가 일치했습니다.
- [GitHub main](https://github.com/jongsunP/wake-ride/commit/77bd80a3dd81c92a4258f791eb04fc9e0dadf62b)과 상용 소스 e4e9f23f188f40a35112dfe37cc7d631c543dc22의 트리 322207b6304ebee56426ffcb80fcb4f7ec131be8 일치. 개발 Sites 소스 893891db8fbdf485162904ca629df81439b22393. ASJ 앱·분석·회사 영역은 변경하지 않았습니다.
- 기존에는 바깥쪽에서 멈춘 뒤 재출발해도 이전 위치 때문에 30cm 만에 약 2.03m 떴습니다. 이제 준비 전 점프는 알리 0.35m에 같은 방향으로 계속 조작한 실제 이동 1m당 0.08m를 더합니다. 손을 떼거나 반대로 꺾으면 새로 계산하되 이미 예약한 팝은 유지합니다. 점프 없이 웨이크를 넘으면 감속하고 직전 누적 거리의 20%만 남깁니다. 준비 후 투웨이크와 자동 시범은 기존 높이 유지. 2m 이상 쌓인 커팅에서는 낮아진 점프에서도 Crow Mobe 등 회전 조합을 유지합니다.
- 437개 테스트 통과. 재출발 약 0.3/1/3/5m일 때 0.38/0.44/0.60/0.76m, 준비 후 약 2.05m. 약 4.5m를 조작해 평수면 0.72m, 웨이크 통과 0.47~0.48m. 내장 브라우저 844×390에서 짧은 점프, 끝에서 스틱 잠금, 반대편 착지와 잠금 해제, 일시정지 v35 확인. 임시 서버 종료. 실기기 양손 조작감은 미확인입니다. v34의 나머지 관찰 사항은 유지합니다. 이번 요청까지 정리하고 대기, 다음 작업은 개발판 우선이며 상용은 별도 요청 시에만 반영합니다.

## 2026-12-25 01:51 KST · v34 상용·개발 동기화 완료, 대기

- 사용자가 v33과 검토 우선순위 1·2까지 두 사이트에 반영하고 정리 후 대기를 요청했습니다. [개발 V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) Sites 11, 배포 appgdep_6b2d4d4c23f4819187a29b1468cff2fc 검증 후 [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/) Sites 27, 배포 appgdep_6b2d4d736d6881919b5ba3b9779a0b7a 성공. 게임은 양쪽 모두 v34입니다. 비로그인 기본 주소 HTTP 200 및 본문·스타일·게임 JS 바이트 일치. 탭 제목·검색 제외 메타만 다르며 개발 전용 Lite v34·비교 페이지도 확인했습니다.
- [GitHub main](https://github.com/jongsunP/wake-ride/commit/cb199d7bc2bb50770fa321d3aa6a1e4ca8a1a57b)과 상용 소스 51c883c01dbf39655f1c384e84a581dfb83f6054 트리 b06ba70b9b5fc218cf074a43f3d4df497b4be220 일치. 개발 Sites 소스 99a3c758045a0d5242a78f91a86c2fcc8ceecff5. 소스와 배포 폴더 모두 깨끗하며 임시 검증 서버 종료. ASJ 앱·영상 분석·회사 영역 변경 없음.
- v33 자동 기술 빈 장면·연습 복귀 안내·회전 Bone 얼굴 관통 수정을 상용에도 반영했습니다. v34는 버튼과 이륙이 한 물리 틱에서 같은 진행 방향을 사용합니다. 속도·위치에는 조향이 유지됩니다. 투웨이크 하강 중 그랩 직후 스핀도 원래 그랩 시점부터 동일한 동작 시간을 확보합니다. 자세 접촉 기준과 보조 시간 상한 유지. 자유 팔이 핸들 근처에서 움직이도록 풀리는 폭과 팔꿈치 방향을 자세에 따라 조정했습니다.
- 431개 테스트 통과. 키보드·터치 동시 입력 128조합 불일치 32→0, 알리 대체 16→0. 그랩 먼저 입력한 뒤 스핀한 2,016개 사례 모두 두 동작 인정. Back Mobe·KGB·Crow Mobe 시범과 수동 6,916개 샘플에서 1/120초당 최대 자유 손 이동 42.3→16.3cm, 손 회전 136.1→36.7°, 그립 이탈 및 막대·줄 교차 0. 내장 브라우저에서 기본 KGB 연습 성공, 보트 Back Mobe, 측면 Crow Mobe 시범, 일시정지 버전 확인.
- 남은 관찰. 14개 시범과 주요 수동 기술 총 15,064개 샘플 중 텐트럼 계열에서 손목 근처와 핸들 막대가 겹치는 84개 샘플이 남습니다(같은 계열 v33 137개, 줄·팔 및 머리·몸통 교차는 v34 0). 블라인드 착지 후 잠시 대기 중 실제로 방향을 바꾸는 경우는 별도 검토 대상입니다. 휴대폰 양손 체감·장기 발열 미검증. 우선순위 3 이후 비거리·설정 등은 변경하지 않았습니다. 현 상태로 대기하고 다음 개발은 V2부터, 상용은 별도 요청 시에만 반영합니다.

## 2026-12-25 01:43 KST · 개발 v33 자동 기술 복구 및 추가 검토

- 상용과 개발을 v32로 맞추고 기준점 df2f79f를 저장한 뒤 검토했습니다. 기존 자동 기술과 핸들 관통 방지가 고해상도 웹 모델 일부 경로에서 작동하지 않아 [V2 개발판](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/)에만 v33을 배포했습니다. **상용은 v32 유지.** 상용의 첫 남성 라이더에서 자동 기술이 하늘색 빈 화면으로 보일 수 있습니다. 보트 시점 1.0×에서 다시 보이는 것을 v32 로컬 빌드에서 확인했습니다. 다음 상용 반영은 사용자 요청이 있을 때만 합니다.
- [GitHub v33](https://github.com/jongsunP/wake-ride/commit/44498a363daf825a1ecd288f1803ad268805cee1)과 게임 소스 b519eb5643616a2218cdcc092f5b8a2c78719a93 트리 11486d5d6ee9f7e9eddb8bb1b5f50458d4343ed4 일치. 개발 Sites 버전 10, 소스 6f486faa32863aefe5517138bc5445848a0d99d6, 배포 appgdep_6b2d4b659f3c8191b8d535dd0c54741b 성공. 비로그인 HTTP 200 및 각 빌드 본문·JS·CSS 일치 확인(상용 v32, 개발 일반·Lite v33, 비교 페이지).
- 시범/연습 카메라에서 숨김 및 빈 메시를 제외하고 해당 프레임의 꼭짓점만 계산합니다. 잘못된 무한대 경계를 만들던 초기 남성 포니테일이 원인이었습니다. 연습 후 복귀 시 반대 진입면이 이미 확정됐으면 기존 수동 복귀 경로로 돌아갑니다. TS Scarecrow·Crow Mobe와 Bone 그랩 조합에서 핸들/브라이들이 얼굴을 가로지르지 않게 다리 뻗기를 유지하면서 상체를 열었습니다.
- 검증 424건 통과. 내장 브라우저에서 v32 가로 667×375의 Crow Mobe·Scarecrow 빈 화면과 보트 전환을 재현. 개발판에서 기본 남성 Crow Mobe 시범 → 연습 → TS 착지 성공 → 직접 타기, Scarecrow 보트·측면 1.2× 및 세로 390×844 전환 확인. 시범 14종×스탠스 2×성별 2×상세·경량×뷰포트 2×시점 3×배율 3×8개 구간으로 16,128개 카메라 샘플에서 얼굴과 데크 중심 이탈 0건. Bone 프론트사이드 동작 72조합 6,120틱에서 교차·그립 이탈 0건. 실제 휴대폰 장시간 성능과 양손 터치 별도 미검증.

### v33 이후 새 개선 후보 (검토만 진행)

1. 조작 순서. 정지 중 레귤러 오른쪽·구피 왼쪽 조향과 기술을 한 물리 틱에 입력하면 HS 버튼으로 접수하고 TS로 이륙합니다. Front Flip·Back Flip이 Ollie로, Tantrum이 TS Front Roll로 바뀝니다. src/assist.js의 padEdge와 src/run.js launch 기준을 일치시키고 양방향·입력 순서 확인을 우선합니다. 하강 0.8초에 Mute 후 83ms 뒤 FSpin 입력 시 그랩 접촉이 0.11초로 짧아지는 경우도 확인했습니다.
2. 3D 자세. Back Mobe·KGB의 핸들 패스 때 자유 손이 1/120초에 약 41~42cm 이동하는 구간이 있습니다(좌표 기준). 줄을 잡은 손을 유지하고 반대편 손의 가속·복귀를 점진적으로 만드는 방안을 검토합니다.
3. 게임성과 설정. 14개 시범 중 12개에서 비거리 약 10.7m, 수동 완전 진입은 8.1~8.2m입니다. 시범과 수동의 착지 구역을 어느 정도 맞출지 검토합니다. 667×375에서 크게 선택해도 Tantrum 65×38, 스틱 118px가 그대로인 것을 브라우저로 확인했습니다. 스탠스는 다시 시작할 때 적용되는 기존 규칙을 설정에 알리면 혼선을 줄일 수 있습니다. 새 UI나 규칙은 추가하지 않았습니다.

## 2026-12-25 01:34 KST · v32 상용·개발 동기화 기준점

- 사용자가 보트와 측면 시점 조정을 확인하고 v32를 상용으로 확정했습니다. [상용](https://wake-ride.parkjongsunfrankie.chatgpt.site/)은 Sites 버전 26, 배포 appgdep_6b2d495cd9008191b5f4d642be465357 성공. [V2 개발판](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/)은 Sites 버전 9, 배포 appgdep_6b2d45aefccc819187170d88521e3726 유지. 게임 버전은 둘 다 v32입니다.
- [GitHub 소스 기준점](https://github.com/jongsunP/wake-ride/commit/95df82c573eb59246d192c7aa3dc85b50b3eb75a)과 상용 소스 c068170b5d0046f3bec1a6f3f858d2a0d7490002의 Git 트리 78807de782b124d576d7ab8bdc5aef59090e81e5 일치. 개발 사이트 배포본 0869fcd592724707e1f29231523c17df398480ed. 두 체크아웃 미커밋 변경 및 stash 없음.
- 상용 빌드와 개발판은 탭 제목과 검색 제외 설정 외 바이트 단위 동일. 테스트 418개 통과, 양쪽 기본 공개 URL에서 비로그인 HTTP 200 및 v32 확인. 본문·스타일·게임 스크립트가 서로 및 각 빌드와 일치. Lite와 비교 페이지는 개발판 전용입니다. ASJ 앱·분석과 회사 영역은 변경하지 않았습니다.
- 다음 변경은 개발판에서만 먼저 작업하고 검증합니다. 상용은 사용자가 승인한 v32에 두고 별도 상용 반영 요청이 있을 때만 검증한 소스를 승격합니다. 실제 휴대폰 동시 터치·지속 성능은 별도 확인 대상입니다.

## 2026-12-25 01:18 KST · V2 v32 보트 비율과 측면 선수 배치 및 투웨이크 높이

- [V2 v32](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) 배포 성공. Sites 버전 9, wake-ride-lab 0869fcd592724707e1f29231523c17df398480ed. [GitHub main](https://github.com/jongsunP/wake-ride/commit/95df82c573eb59246d192c7aa3dc85b50b3eb75a)과 소스 main c068170b5d0046f3bec1a6f3f858d2a0d7490002 트리 78807de782b124d576d7ab8bdc5aef59090e81e5 일치. 비로그인 공개 주소에서 V2·Lite v32, 비교 페이지, V1 v25 모두 HTTP 200 및 게임 본문·JS·CSS 일치 확인.
- 보트는 양쪽 웨이크가 항상 다 들어오는 것보다 기본 시점과 선수 크기를 맞추는 것을 우선합니다. HQ 1배 중앙 남성 기준 가로 844×390에서 선수 높이 131→105px(기본 약 105), 세로 390×844에서 225→167px(기본 166). 물결 높이 30% 축소, 양쪽 마루 간격 가로 404→442px, 세로 355→389px. 물보라·발 접점·알리 앞발 동작 동기화.
- 정측면을 유지하고 선수 기준점 X를 844×390 기준 58→60.7%로 이동. 랠리·회전·블라인드 등 동작 중 버튼 여백을 부드럽게 확보. 측면 투웨이크의 마루 대비 정점 상승폭을 v31의 약 73%로 낮춤. 기본 시점·입력·체공 시간·판정은 유지.
- 자동 테스트 418개 통과. 가로 844×390 및 667×375 측면 기본 남성 1배 동작 투영 8,996건에서 화면 잘림 및 표시 버튼 겹침 0건(투명 터치 여백 제외). 케이블·브라이들 중심선 모델 검사 97,968건 관통 0건. 내장 브라우저에서 보트·측면 점프와 측면 랠리 착지 확인. 실제 휴대폰 체감은 미확인. 다음은 피드백 반영, V1 승격은 별도 요청 시에만 진행. ASJ 분석·네이티브 앱과 회사 작업은 변경하지 않았습니다.

## 2026-12-25 01:05 KST · V2 v31 웨이크 곡면과 측면 줄 길이 및 투웨이크 높이

- [V2 v31](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/?v=31) 배포 성공. Sites 버전 8, wake-ride-lab 02f0756af2c74105d4edd3d6b3dbf11546159bbb. [GitHub main](https://github.com/jongsunP/wake-ride/commit/bde80decad51de057b8b70cef5ad7ba347acb1e5)과 소스 main 4973879687bf7a76dc707d51309044153f81134f 트리 b17a399fb7338193af1714e9e55b0a02ebcefd20 일치. V1 v25 유지.
- 보트 웨이크 간격 가로 844×390 중앙 361→404px, 세로 390×844 339→355px. 보트와 측면 모두 뾰족하던 물결 꼭대기와 거품을 부드럽게 조정하고 발 아래 물리 접점은 유지했습니다. 측면은 방향 유지, 844 기준 선수 X 54→58%, 선미와 선수 화면 간격 +17%, 타워부터 그립까지 투영 길이 +10%, 화면 안에서 보이는 부분은 약 +7%. 배 앞부분이 더 잘리고 발판은 유지됩니다.
- 두 시점의 수동·시범 투웨이크 립 대비 정점 상승폭을 렌더링에서만 25% 줄였습니다. 판정·체공 시간·기본 카메라·알리·원웨이크 유지. 417개 테스트, 남녀 케이블과 브라이들 중심선 검사 97,968건 관통 0건, 측면 정지 및 좌우 점프 2,184개 화면 투영에서 선수 잘림·버튼 겹침 0건. 내장 브라우저 가로 844×390, 667×375 및 세로 390×844, 보트 점프·측면 BS 360° 클린 착지·기본 시점 복귀 확인.
- 공개 확인 직후 일반 주소에 v30 캐시가 잠시 남아 ?v=31로 V2·Lite 게임 JS·CSS·본문 일치를 확인했습니다. 이후 기본 주소에서도 V2·Lite v31, 비교판, V1 v25 모두 비로그인 HTTP 200 및 로컬 게임 JS·CSS·본문 일치 확인. 다음은 실제 휴대폰 체감 피드백이며, 기존 공개판 승격은 별도 요청 시 진행합니다. 회사와 ASJ 분석·네이티브 앱은 변경하지 않았습니다.

## 2026-12-25 00:57 KST · V2 v30 측면 구도 복원 및 보트 웨이크 폭 축소

- [V2](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) v30 배포 성공, Sites 버전 7과 wake-ride-lab c8a30f33deb0006b397346d6da1c3e3e74def66e. [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/108414fe6dcf9a0a11c5d4d52bfd16db448c0261)과 소스 main 98bec9f1c095215ecb99cdad0de6f1513cacd655의 트리 2f2f36a353fff4fa82120ea0129e997aa3016e00 일치. V1 v25 유지, 로컬 소스가 V1보다 다섯 커밋 앞섭니다.
- 사용자 정정. 측면은 v29처럼 대각선으로 돌리지 않고 v28 강변에서 옆으로 보던 방향을 유지합니다. 시점별 강조는 화면에 그리는 거리와 물결 폭으로 처리합니다. 선수 크기와 실제 물리·슬라럼·팝·착지·핸들 궤적은 유지. 측면에서 선미와 로프 끝을 당기고 가까운 물결이 데크를 가리는 구간은 높이를 부드럽게 낮췄습니다. 보트 중앙 1× 양쪽 립 간격은 844×390에서 603→361px, 667×375에서 579→348px, 390×844에서 1028→339px입니다. 가로 844×390에서 보트 선수 131px 유지, 측면 약 125px.
- 자동 테스트 416건 통과. 남녀 기본 모델과 14개 시범·수동 백3/백5 양발·양방향 등 물리 원본 및 측면 두 화면 73,476개에서 로프 중심선 관통 0건, 브라이들·피벗·손잡이 유지. 로프 외피 스침은 검사 범위 밖. 내장 브라우저 844×390·667×375·390×844에서 선미·데크·원래 시점 복귀 및 BS 360° 착지 확인. V1·V2·Lite·비교판 비로그인 HTTP 200, 게임 JS·CSS·본문 일치.
- 다음은 실기기에서 측면 거리 및 보트 웨이크 간격 체감 피드백입니다. V1 승격은 별도 요청 시 진행합니다. 회사 업무와 ASJ 앱·분석은 제외했습니다.

## 2026-12-25 00:41 KST · V2 v29 선수 중심 카메라와 BSpin 즉시 반응

- [V2 개발판](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) v29 배포 성공. Sites 버전 6, wake-ride-lab b60c54bef999d3e86d8eba58c464fdaca42cb25e. [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/4b5e8b2a36583b4f586ceb7eddbfd50f8d548a5c)과 소스 main f1e159870dd46164861dfaf3229ddff5e8b9610b의 트리 d56a20b846665d0e6e6ddf0b586f8668b60a42e9 일치. V1 v25 유지. 소스가 V1 Sites보다 네 커밋 앞섭니다.
- 사용자는 기본 시점 외에 선수가 여전히 작아 보여 측면 로프 단축과 보트 웨이크 양옆 일부 잘림을 허용했습니다. 기본 시점·물리 유지. 보트는 선수와 거리에 맞춰 화각을 조절하고 측면은 선미와 선수를 한 화면에 담되 카메라 위치로 로프를 짧게 보이게 했습니다. 가로 844×390 중앙 1× 남성 기본 HQ 모델 높이 보트 89→131px, 측면 81→127px. 390×844 중앙 보트 60→225px, 측면 39→99px. 가로 보트·측면에서 연속 입력과 착지 표시는 아래로 이동, 준비 표시와 첫 힌트 겹침 수정.
- 단독 BSpin(G)은 첫 공중 틱부터 몸을 틀고 두 번째부터 즉시 회전 가속. 같은 틱에 들어온 여러 탭은 회전 목표로 한 번에 합산. 수면에서 돌지 않고 예약한 입력은 팝부터 적용. 한 번의 블라인드 마무리, 그랩 여유, 낮은 점프 제한, 미리 입력한 KGB의 롤과 핸들 패스 순서 및 시범 타이밍 유지.
- 자동 테스트 414건 통과. 모델 투영 120개 정지 구도에서 예상 버튼 겹침·잘림 0건(투명 여백만 2건). 시범과 연타·예약 1~6회 남녀 모델 총 34,180개 자세에서 검사한 로프 중심선 관통 0건. 내장 브라우저 844×390·667×375·390×844, G 2·3회 투웨이크 BS 360°, BS 540° Blind 클린 착지, 준비·입력·착지 안내 직접 확인. 비로그인 V1, V2, Lite, 비교판 HTTP 200 및 게임 본문·JS·CSS 일치. V2 ASJ 표시 없음.
- 다음은 실제 휴대폰에서 보트와 측면 크기, 연타 가속에 대한 체감 피드백입니다. V1 승격은 별도 요청 시 진행합니다. ASJ 앱·분석·회사 영역은 변경하지 않았습니다.

## 2026-12-25 00:28 KST · V2 v28 백사이드 연속 스핀과 보트·측면 구도

- [V2 개발판](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) v28, Sites 버전 5, wake-ride-lab df795df 배포 성공. [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/4ee2da15581d8b2ea95097108b7ab1dce8792691) 4ee2da1, 소스 main bcdbf07, 트리 c0b26c5c4babf99fc4bb48b256602a2de75f607b 일치. V1은 v25 유지. 소스가 V1 Sites보다 세 커밋 앞섭니다.
- 왼쪽 아래 Raley(S)·FSpin(F)·BSpin(G) 고정, 오른쪽 그랩 6개와 점프. H·L 미지정. 준비 이후 같은 스핀 버튼을 탭할 때마다 실제 앞발을 기준으로 180°씩 최대 1080°까지 누적하고 반대 방향 오입력은 무시합니다. BSpin 1·2·3회는 BS 180° Blind, 핸들 패스하는 BS 360°, BS 540° Blind입니다. KGB는 Back Roll과 BSpin 두 번입니다. 낮은 점프 회전 제한은 유지합니다.
- 사용자 체감상 보트는 선수 크기와 높이 전반, 측면은 소폭 조정이 필요했습니다. 가로 844×390 중앙에서 라이더를 보트 약 50%, 측면 약 20% 크게 보이게 했습니다. 기본 보트에서는 웨이크 양 끝, 측면은 선미와 선수까지 유지하고 뱃머리는 잘릴 수 있습니다. 로프 길이는 유지했습니다.
- 높이만 줄이면 후반 입력이 다음 점프로 넘어가므로 모든 시점 공통으로 풀컷 투웨이크 립 대비 상승을 약 2.74→2.05m로 낮추고 수직 가속과 입력 시간을 맞췄습니다. 기본 착지 비거리 약 8.12m, 반대편 다운슬로프 유지. 시범도 높은 점프만 조정. 지연 입력으로 달라진 내부 점수 반올림은 이륙 때 계산한 체공 기준으로 통일했습니다. 관절 회전 범위를 보완해 텐트럼 복귀와 백 5의 팔-브라이들 간섭을 수정했습니다.
- 전체 411건 통과, 두 스탠스와 좌우 진입, 화면 투영 33,000개, 남녀 고해상도 기본 모델 합계 24,572개 자세에서 검사한 로프 중심선 관통 0건입니다. 로컬 브라우저에서 667×375·844×390·390×844·1134×600, G 세 번 TS BS 540° Blind 클린 착지, 시점·키캡·조작법을 확인했습니다. 비로그인 V1·V2 루트와 V2 Lite·비교 HTTP 200, 본문·JS·CSS 빌드 일치, V2 ASJ 표기 0건입니다.
- 다음은 실기기에서 보트 시점 비율과 측면 투웨이크 체감에 대한 피드백입니다. 기존 공개판은 사용자 지시가 있을 때 같은 소스로 업데이트합니다. 앱·영상 분석은 변경하지 않았습니다.

## 2026-12-25 00:15 KST · V2 v27 기본 구도와 슬라럼 방향 안내

- [V2 개발판](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/) v27, Sites 버전 4, wake-ride-lab 7a97001 배포 성공. [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/61706a52b62288484f8c84035df844eb74d05840) 61706a5, 원본 main c30b599, 트리 2a5a28b541b6f142f2b64601c6c9aefd6c3561b4 일치. V1은 v25 유지. 원본 소스가 V1 Sites보다 두 커밋 앞섭니다.
- 사용자는 선미에서 봤을 때 양쪽 웨이크 바깥이 보이고 투웨이크 높이가 과장되지 않기를 원합니다. 측면은 선미와 라이더가 함께 보여야 합니다. 점프 물리와 입력은 유지하고 1.0× 기본 화각과 카메라 추적을 조정했습니다. 세 시점 모두 0.8·0.6·0.5×로 축소 가능하고 확대 시 라이더를 먼저 화면 중앙으로 옮깁니다. 배율 표시를 누르면 해당 시점만 1.0×로 복원됩니다.
- 준비 전 수동으로 웨이크 바깥에 나가다 멈추면 조이스틱 안에 민트색 이중 꺾쇠가 더 나갈 방향으로 깜박입니다. 보트 좌우 반전, 측면 상하, 동작 줄이기 고정 표시. 조향 재개·알리·준비·자동·메뉴 등에서는 숨깁니다.
- 테스트 382건 통과. 844×390 및 390×844 브라우저로 시점과 조작을 확인했습니다. 좌우 준비 점프·양 스탠스 시범 14종의 화면 투영 32,712개에서 1× 웨이크·선미 및 1×·1.2×·1.4× 선수 이탈 0건. 비로그인 HTTP 200으로 V1 루트, V2 루트·경량·비교 페이지 본문·CSS·JS 일치와 V2 ASJ 0건을 확인했습니다. 실기기 체감은 미확인입니다.
- 다음은 V2에서 실제 휴대폰 조작과 보트·측면 체감 피드백을 반영하고, 요청 시 같은 소스로 V1에 반영합니다.

## 2026-12-25 00:06 KST · V2 v26 멜버른 코스와 준비 전 수동 조향

- [V2 개발판](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/)만 v26으로 공개했습니다. 사이트 제목은 웨이크보드 V2입니다. 오프닝·선착장·메뉴·탭·모델 비교에서 ASJ를 뺐고 Sites의 편집 불가능한 관리용 설명에는 기존 이름이 남아 있습니다. 기존 공개판은 서울 배경 v25 그대로입니다.
- 사용자는 ‘준비!’ 전에는 언제든 핸들을 놓아 멈추고, 알리 또는 방향 전환이 가능하기를 원합니다. 신호 후 손을 떼야 자동 진입합니다. 점프 후 관성은 유지합니다. 슬라럼에서 뒷발과 테일 쪽에 체중을 두고 줄다리기하듯 상체를 뒤로 기울입니다. 연속 알리의 자세 전환을 부드럽게 했습니다.
- 세 시점 모두 기존 0.7×의 화각이 기본 1.0×입니다. 남녀 얼굴·옷 윤곽과 소매, 가르마와 포니테일을 구분합니다. 와인색 인보트, 작은 목재 부유식 선착장, 보트하우스·공원·비대칭 도심으로 바꾸고 중간 다리와 서울타워·산을 제거했습니다. 대회 영상 전체는 다시 열 수 없어 멜버른 강변과 뭄바 현장 사진을 참고했습니다.
- 소스 wake-ride main fcc2c42, 비공개 GitHub main 249efd4, 공통 트리 1093d51d5a94cc784c12c763b8d12e32867140f9입니다. V1 Sites는 1b73c45로 유지해 소스가 한 커밋 앞섭니다. V2 전용 wake-ride-lab 5f0c9a6, Sites 버전 3 배포 성공입니다. GitHub와 Sites의 이력을 분리합니다.
- 테스트 372건 통과. 기본 모자 끔 상태로 남녀 각각 6,584개 자세에서 로프 중심선 관통 0건. 브라우저에서 준비 전 정지·알리, 준비 후 복귀, 844×390 오프닝·수변·일시정지와 배율을 확인했습니다. 비로그인 HTTP 200 및 JS·본문·CSS 일치 확인 범위는 V1 루트와 V2 루트·/lite/·/compare/입니다. V2 세 응답 모두 ASJ 0건입니다.
- 다음 확인은 실제 휴대폰 양손 조향, 자세와 장시간 성능입니다. 사용자가 공개판 반영을 지시하면 그때 V1을 같은 소스로 빌드합니다. 네이티브 앱·분석 기능과 회사 작업은 건드리지 않았습니다.

## 2026-12-24 23:41 KST · v25 고해상도 통합과 V2 개발판 전환

- 사용자는 V2가 전혀 느리지 않았다고 확인했습니다. [공개판](https://wake-ride.parkjongsunfrankie.chatgpt.site/)과 [V2 개발판](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/)은 이번에 동일한 고해상도 웹게임 v25로 맞췄습니다. 이후에는 V2에서 먼저 변경하고 검증한 뒤 공개판 반영 지시가 있으면 같은 소스를 올립니다. 둘 다 로그인 없이 공개되며 V2에만 검색 제외 메타 태그와 별도 탭 제목이 있습니다. 기존 /compare/와 /lite/는 V2 전용입니다.
- 화면의 점수와 보트 속도(32.4 km/h), 착지 점수, 일시정지 점수판, 도감 기록 수치, H 그랩 지정, 체형, 버튼 크기 아래 옵션들을 제거했습니다. 점수 계산은 내부에만 남고 성공한 기술은 현재 탭에서 색으로 표시합니다. 카메라 줌과 시범 재생 배속은 유지합니다. Spin S, Raley F로 바꾸고 G·H는 해제했습니다.
- ‘준비!’ 후 수동 투웨이크는 팝 속도를 유지하며 반대편 다운슬로프에 착지하도록 바꿨습니다. 기본 비거리 10.68→8.15m, 최대 조향 11.70→8.36m, 상승 3.05→2.74m입니다. 착지 후 관성, 알리, 원웨이크, 준비를 거치지 않는 자동 시범은 유지합니다.
- 내 설정은 산타 모자 기본 끔, 스탠스(다시 시작 시 적용), 성별, 조끼(검정·네이비·화이트), 데크(검정·화이트·연핑크), 버튼 크기로 정리했습니다. 남성은 올백, 여성은 낮게 묶은 머리와 얼굴·실루엣 차이를 적용했습니다. 작은 세로 화면에서 보트 줌과 조작 안내 위치를 조정했습니다.
- 비공개 [GitHub main bd12201](https://github.com/jongsunP/wake-ride/commit/bd122013752c6f6ea2f5488629c775df4dc3d94b)과 기본 Sites Git 1b73c455b8c65e68e09d06193f7ca6b5dc646d22의 소스 트리는 ae6a8f80b4275a4d03d88a81ea0998cf508ead79로 동일합니다. V2 전용 배포 Git 700d655fbb30933d8038a43a8c55ef5ae3b2725f에는 생성된 HTML 세 개와 자체 호스팅 설정만 있습니다. 기본 Sites 버전 25 appgdep_6b2d2ed5561c8191a6f9d1f8f03ab59f 및 V2 Sites 버전 2 appgdep_6b2d2e7ef5d88191971573f6a70ceb0d 모두 succeeded입니다.
- 자동 테스트 354건과 접근 방향·스탠스·기술 조합 588건 통과. 남녀 각각 6,584개 시범 자세에서 로프 중심선과 검사 대상 메시 교차 0건. 인앱 브라우저에서 가로·세로, 667×375 설정 전체 표시, 320×568 및 390×844 보트 줌, 성별·장비 변경, PC 키캡·입력을 확인했습니다. 아이폰·안드로이드 실기기 동시 터치와 장시간 성능은 미검증입니다. 실제 비로그인 요청으로 두 루트와 V2 비교·경량 페이지 모두 HTTP 200과 빌드의 본문·JS·CSS 일치를 확인했습니다. 게시 직후 캐시에서 직전 버전이 잠시 반환됐습니다.

## 2026-12-24 23:16 KST · 기본판 v24와 고해상도 V2 공개

- 사용자가 원격에서 보고 있어 Mac의 127.0.0.1은 미리보기 전달용으로 쓸 수 없습니다. 테스트 URL을 별도로 만들고 V2도 로그인 없이 공개하라고 승인했습니다. 사용자 본인이 링크를 공유하며 기존 게임에서 V2로 연결하지 않습니다. V2에 검색 제외 메타 태그를 넣었지만 비공개가 아니므로 URL을 아는 사람은 열 수 있습니다.
- [기본판 v24](https://wake-ride.parkjongsunfrankie.chatgpt.site/)는 기존 선수와 자유 라이딩, 접촉 범위를 유지한 작은 조작 배경 및 상단 정리, 연습 강조 대비를 적용했습니다. 90초·5회 대회, 시간·보상 UI, 사용자 리플레이 및 영상 비교·녹화·공유는 제거했습니다. 기술·스타일·계열 점수 및 기록 파일, 자동 기술과 연습은 유지합니다.
- [V2 고해상도](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/)는 같은 게임에서 모든 시점에 새 선수와 그에 맞는 Tantrum 핸들·팔꿈치 보정만 적용합니다. 일시정지 표기는 V2 · v24. [모델 비교](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/compare/)에서 자세와 시점, 표준·경량·고해상도 조합을 고를 수 있습니다. [V2 경량판](https://wake-ride-v2.parkjongsunfrankie.chatgpt.site/lite/)은 별도 URL입니다. 자동 전환은 하지 않습니다.
- **버전 관리**는 개인 GitHub [jongsunP/wake-ride 6adf3d6](https://github.com/jongsunP/wake-ride/commit/6adf3d6ed6fead07b76d1c3beb327ecf7b0412e1) 및 기본 Sites Git bf7a902d5a90633dfe651895b7926d2259370a17로 동일 트리 047dace0d6f26918a47ccf697dc189d8909a229d. 이력 분리 유지. 기본 Sites 버전 24 배포 appgdep_6b2d28db54c0819187712dd6366608ac, V2 Sites 버전 1 배포 appgdep_6b2d28f09e94819192e6c919df1b2f6f 모두 succeeded. ASJ 원본 앱·회사 프로젝트·계정명은 변경 없음.
- **빌드와 재개**는 ~/Repository/wake-ride main 하나에서 진행합니다. 모델과 비교 정본은 src/v2이고 qa/lab은 실험 자료입니다. npm run build → dist/만 기본판에 게시하며 npm run build:v2 → dist-v2/의 최종 파일 3개만 별도 Sites 전용 Git ~/Repository/wake-ride-lab main의 dist/로 반영합니다. V2의 URL slug는 wake-ride-v2이고 해당 Sites 최초 커밋은 59c3cbd12fad3ff9f4ca078db4a6af38a21d7b9e입니다. 두 프로젝트의 .openai/hosting.json과 이력을 섞지 않습니다. 배포 승인 범위에 맞춰 공개 대상은 각각 확인합니다.
- **검증**은 349개 자동 테스트 통과, 14개 시범과 양쪽 스탠스 총 6,584개 V2 고해상도 자세에서 로프 중심선과 검사 삼각형 교차 0회입니다. 인앱 브라우저 667×375에서 두 판 모두 Tantrum 435점, 버전 구분, V2 보트 줌·모자 해제, 비교 화면 세로·가로 확인. 로그인 정보 없는 네 주소의 HTTP 200과 각 배포물의 본문·JS·CSS 일치 확인. 휴대폰 실기기 동시 터치와 장시간 발열·프레임, 빠른 핸들 패스의 연속성은 미확인입니다.

## 2026-12-24 23:04 KST · 리플레이 제거와 실시간 고해상도 선수 검증

- 사용자는 자유 라이딩에 집중하고 리플레이도 제외하기로 했습니다. 로컬 게임에서 개인 주행의 초당 120회 프레임 복사, 다시 보기, 시범과 분할 비교, 영상 녹화·저장·공유를 제거했습니다. 기술별 점수·도감·기록 파일은 유지합니다. 자동 기술과 따라 타기는 별도 시뮬레이션으로 유지합니다. 시범은 진입 정속, 팝부터 절반 속도입니다. 연습 버튼 강조 시 기술명 색상 대비도 수정했습니다.
- 기존 Mac ~/Repository/wake-ride main의 수정본에 직전 모바일 화면 정리와 함께 유지합니다. src/demo-playback.js와 tests/demo-playback.test.mjs는 새 파일이므로 향후 게임 커밋 시 포함합니다. 모델은 여전히 qa/lab 전용이며 공개 v23, 게임 GitHub, 원본 ASJ 앱은 변경하지 않았습니다.
- 웹 빌드와 347개 테스트, git diff --check 통과. 깨끗한 빌드 결과와 실험용 기본·경량·고해상도 HTML에서 리플레이 메뉴와 녹화 코드 제거 확인. 내장 브라우저의 고해상도판 844×390에서 수동 Tantrum 435점 후 일시정지, 390×844 메뉴, 667×375 자동 Crow Mobe 종료 후 연습 성공·직접 타기 복귀 435점 유지, 연습 강조 글자와 배경색 확인.
- 같은 Mac에서 qa/lab/ride-cost.mjs로 844×390, 기본 배율, Tantrum to Blind 자유 주행 슬라럼부터 착지까지 모델·시점별 614프레임 측정. 시뮬레이션과 WebGL 그리기 및 GPU 읽기 대기를 포함하며 HUD와 디스플레이 대기는 제외합니다. 기본·경량·고해상도 선수의 프레임당 평균 ms는 라이더 1.41/1.94/2.50, 보트 1.08/1.84/2.42, 측면 1.10/1.73/2.39입니다. 고해상도 P95는 순서대로 3.00/2.90/2.80ms입니다. 실기기 FPS 수치가 아닙니다.
- **다음 검증 제안**은 모든 시점에 고해상도 선수를 유지한 qa/lab/high.html로 iPhone·Android에서 조작과 지속 발열·프레임을 보고, 필요할 때만 경량 선수를 사용하는 것입니다. 이 제안은 출시 결정 전입니다. 외부 인체 자료를 적용해 검증한 원형은 한 종류이고 경량판과 고해상도판은 같은 선수입니다. 별도 유료 전신 모델 미검증. 이전에 제안한 리플레이용 모델 전환은 폐기합니다.

## 2026-12-24 22:54 KST · v23 이후 로컬 검증과 모바일 화면 정리

- **공개 상태**는 직전 v23 브레이크포인트 그대로입니다. Sites 7252207과 GitHub 439cf97의 Git 트리가 일치합니다. 이후 실험과 UI는 게임 저장소 원격·Sites·ASJ 앱에 올리지 않았습니다. 게임은 기존 Mac ~/Repository/wake-ride main의 수정본을 유지합니다. 개인 기록에만 실험 결과를 남깁니다. 다음 작업에서 checkout/reset/clean으로 작업본을 잃지 않도록 주의합니다.
- **사용자 최신 방향**은 자유 라이딩의 조작·동작·시야 확보가 먼저입니다. 리워드는 보류합니다. 90초 도전·5회 대회, 상위 10회 합산과 종료·경기장 모드, 시간 표시, 콤보 배율 표기를 제거했습니다. 기술·스타일·계열 점수, 기술별 착지 기록, 기존 ASJ-1 파일 호환, 시범·연습·리플레이·다시 시작은 유지했습니다. 실제 동작 시간은 물리 계산에 사용합니다. 구현은 src, tests, README 로컬 변경이며 커밋 전입니다.
- **모바일**은 조작판의 전체 터치 판정을 유지하면서 글자 뒤 배경을 27% 불투명도로 축소했습니다. 점수·속도·자동 기술을 왼쪽에, 줌·시점·전체화면·정지를 오른쪽에 모았습니다. 844×390에서 상단 약 103→45px, 양쪽 기술 배경 약 46→25px. 529px 이하 두 줄. 844·667·568 가로와 세로, 데스크톱에서 하단 좌표 확인. 조작판 테두리 입력, 보트 줌, Tantrum 435점과 재시작, 일시정지, 자동 Crow Mobe 확인. npm test 353개 및 git diff --check 통과.
- **선수 모델은 독립 실험**입니다. qa/lab 하위는 전부 Git 제외 및 이 Mac 전용입니다. [MakeHuman CC0](https://static.makehumancommunity.org/about/license.html) 기본 자료에 얼굴·팔을 적용하고, 머리카락·손가락과 무릎 및 경기 조끼 패드 등을 만들었습니다. 모델 전용 Tantrum 팔꿈치와 바 각도를 조정해 양발 14시범 6,584자세씩 두 버전 모두 로프 중심선과 검사 대상(팔 포함)의 삼각형 교차가 0이었습니다. v23의 머리·조끼·다리·보드 검사에는 없었던 팔뚝 교차가 공개판에서 확인됐습니다. 손잡이 중심은 유지, 손 위치 최대 약 1.9cm 변화. 일부 핸들 전환은 아직 급합니다. 수동 조합 전체, 로프 두께·줄 처짐과 실기기 발열은 별도 검증 대상입니다.
- **로컬 성능**은 UI 정리 전 Mac WebGL 844×390, Indy Tantrum to Blind 각 200장 GPU 읽기 포함. 모자 쓴 라이더 삼각형과 장면 평균은 공개판 5,830개 1.98ms, 경량판 28,950개 2.66ms, 고해상도판 91,686개 3.33ms입니다. 경량판 플레이와 확대 리플레이 고해상도 조합을 제안합니다. 전환은 미구현입니다. 업계 최고나 휴대폰 실측으로 보지 않습니다.
- **확인 경로**는 qa/lab/controls.html (버튼 스타일 비교), mobile.html (기본 모델), compare.html (28개 항목 비교), lite.html·high.html (실험 게임), view-portrait.jpg·view-tantrum.jpg 입니다. 필요할 때 qa/lab에서 node simulator.mjs, node mobile-preview.mjs, node compare.mjs --export 순으로 갱신하고 node compare.mjs로 127.0.0.1:8724 만 사용합니다. 다음은 모바일 실기기 조작과 성능, 빠른 패스 연속성 확인입니다. 공개판 변경은 별도 지시 이후입니다.

## 2026-12-24 22:26 KST · ASJ 공개 v23 브레이크포인트

- 사용자 지시로 이 버전까지 GitHub와 Sites에 공개 후 고정합니다. 다음은 현실감 있는 웹 선수 모델 **로컬 검증만**. 결과를 보기 전 공개판과 GitHub 게임 소스에 새 모델 반영 금지. ASJ 앱, 회사 프로젝트, 계정 변경과 빌드는 제외했습니다.
- v22는 리듬게임식 위치 고정 키와 각 손의 펼쳐진 기술표입니다. 카메라에 맞춘 A/D 조향과 Space 점프 유지. 현재 앞발과 실제 진입에 따라 QWER가 힐 Tantrum · Front Flip · Back Roll · Back Flip, 토 Front Roll · Scarecrow · TS Back Roll · Crow Mobe로 바뀝니다. FG는 Spin · Raley, Esc는 일시정지입니다. [Tantrum](https://www.youtube.com/watch?v=40Pq8hamGYU&t=102s)과 [HS Front Flip](https://www.youtube.com/watch?v=AeLgFq6s5o0&t=61s) 주요 구간을 대조해 뒷손을 놓고 세워 뒤로 넘는 동작과 앞무릎·앞어깨를 쓰는 노즈 방향 회전을 구분했습니다. 별도 Back Flip은 게임에서 무릎을 모아 도는 변형입니다. 테스트 348개 통과. [GitHub v22](https://github.com/jongsunP/wake-ride/commit/9bd50bc888fba07f15d5b94ec470812911a1114f)와 Sites 327e6e280c8ecbe82a2e55f1045fc1511a385e00 동일 트리, 배포 appgdep_6b2d1a2ac7088191856b2173c1859d99 성공.
- v23에서 기술명은 영어, 안내는 한국어입니다. 키캡은 각 버튼 테두리 위에 작게 배치하고 모바일은 숨깁니다. UIOP는 Nose · Tail · Melon · Method, JKL은 Indy · Mute · Blind입니다. 별도 Indy Bone 버튼은 제거하고 K를 앞손 토에지 Mute로 선택했습니다. 여섯 종류 모두 짧게 기본, 약 0.26초 이상 길게 누르면 다리를 뻗는 Bone을 요청합니다. 실제 자세 유지 시간으로 스타일 판정, 도감·반복은 같은 기술. 짧은 알리에서 글라이드와 스핀 후 매우 늦게 그랩하면 체공 한도상 생략 가능합니다.
- Three.js 0.180.0과 WebGL 유지. 어깨·조끼·허리와 팔꿈치·무릎 연결 변형, 소재별 빛 반사와 가로 화면 추적 보정. 14메시 유지, 5,876→5,830 삼각형. 웹 빌드와 355개 테스트 통과. 3체형×2입력×588경로, 695,160스텝에서 로프 중심선과 머리·조끼·다리·보드 관통 0, 핸들/부츠 이탈 0. 브라우저 844×390과 667×375에서 Tantrum + Melon Bone 1,235점, Scarecrow + Mute Bone 1,415점 연속 착지. Mute 일반·Bone 도감 1항목 2회 확인. 실제 휴대폰의 동시 입력, GPU 성능·발열 미확인.
- [개인 GitHub v23](https://github.com/jongsunP/wake-ride/commit/439cf978581481d3cb03588c3b2a73e66237a789)와 Sites 725220716cfa7f620a4b552128a3b82cd73b153c 동일 트리 af396d7cbeb0a622823fd075e8aa1fe89b03ea8c. 공개 배포 appgdep_6b2d1d78b4d0819194ecd3274f15f311 성공. 익명 HTTP 200, CSS·본문·JS 일치와 실제 공개 탭 v23 확인. 테스트 서버 종료.

## 2026-12-24 21:46 KST · ASJ v21 스탠스별 기술과 양손 조작 공개

- 직접 플레이한 사용자의 제안에 따라 왼손은 조향 후 주기술, 오른손은 JUMP와 그 위의 BLIND·GRAB으로 나눴습니다. 스틱을 밀다 다른 버튼 위를 지나도 기술이 나가지 않습니다. ‘준비!’에서 놓고 이름을 누르면 점프까지 연결됩니다. JUMP를 먼저 누른 뒤 첫 기술을 고르거나 기존 버튼을 조합해도 됩니다. 힐사이드는 텐트럼·프런트 플립, 토사이드는 프런트 롤·스케어크로우가 뜹니다. 세로에서는 보드가 보이도록 두 이름을 왼쪽 한 열에 배치했습니다. 인디 텐트럼과 텐트럼 투 페이키를 추가해 복합 시범은 14개입니다.
- 향후 영상 분석에도 쓸 구분입니다. src/approach.js는 카메라와 무관한 보트 기준으로 현재 앞발과 복귀 방향을 계산합니다. 팝 시점의 기본 앞발·실제 앞발·스위치 여부·출발 쪽·진행 방향·에지를 한 번 기록해 착지로 앞발이 바뀌어도 리플레이에서 구분합니다. 실제 분석·서버 저장은 없습니다.
- [국내 슬라럼](https://www.youtube.com/watch?v=Z37jTTPVIJ8&t=4512s), [국내 글라이드와 착지](https://www.youtube.com/watch?v=Z37jTTPVIJ8&t=2275s), [뭄바 결승](https://www.youtube.com/watch?v=YXXwGZxmmFk&t=2779s)의 주요 구간을 눈으로 비교했습니다. 진입 깊이와 양손 그립, 립에서 몸을 펴는 순서, 회전축·핸들 패스, 착지 전 보드 회수와 무릎의 충격 흡수를 수정했습니다. [텐트럼](https://www.wakeboardingmag.com/blog/how-to/higher-learning-wakeboarding/2004/05/06/trippin-out/)과 [힐사이드 프런트 플립](https://www.wakeboardingmag.com/blog/how-to/higher-learning-wakeboarding/2004/05/19/hs-front-flip/)의 동작을 분리했습니다.
- 웹 빌드와 324개 테스트 통과. v20과 동일 입력 104개 경로 73,584스텝에서 이동·체공·점수·착지 일치. 로프 중심선과 머리·조끼·다리·보드 교차 0회, 별도 프런트 플립 3체형 각 10경로도 0회입니다. 로컬 브라우저에서 가로 텐트럼 투 블라인드 1,175점, 세로 동일 방향 스케어크로우 → 앞발 전환 → 텐트럼 연속 착지 확인. 다음은 실제 iPhone·Android에서 스틱을 놓은 뒤 왼쪽 기술까지 엄지 거리, 양손 동시 입력, 장시간 FPS와 발열입니다.
- [개인 GitHub v21](https://github.com/jongsunP/wake-ride/commit/c5018f4570f0a181a2823f550feb7e0816cd75ef)과 Sites Git c943919c581124f0e66d4335a1785919b59539ea 동일 트리 ab899dea18fd8b34b4e57e6fb3650ba874879892. 공개 배포 appgdep_6b2d13e851208191aef47cc20fe5cb5c 성공, 익명 HTTP 200, CSS·본문·JS 일치와 일시정지 v21 확인. ASJ 원본 앱과 회사 자료는 그대로입니다.

## 2026-12-24 21:18 KST · ASJ v19 라이더 모델 개선 및 v20 강변 보정 공개

- 사용자는 모바일 웹의 부담을 억제하면서 한국 프로 선수의 현실감을 최대한 살리길 원했습니다. v19는 오리지널 성인 선수의 얼굴 단면과 표정, 젖은 머리, 목·팔다리, 경기용 조끼의 입체 패널과 KOR 자수, 부츠와 보드 채널, 그립을 다듬었습니다. 손의 방향도 핸들 회전과 그랩에 맞췄습니다. 산타 모자는 기존대로 기본 착용입니다. 일시정지 → 내 설정에서 끄고 보트 1.8배로 비교할 수 있습니다. 조작과 채점은 유지했습니다.
- v19 공개판 점검 시 먼 나무가 떠 보이는 문제를 발견해 v20에서 지면과 수목의 거리별 안개와 출력 색공간을 맞췄습니다. [GitHub v19](https://github.com/jongsunP/wake-ride/commit/183c6b4a7c600a0078a5c381842a4977abae6a51) → [최종 v20](https://github.com/jongsunP/wake-ride/commit/a51d2fabebe1848494daf7b33098b98612db83c1). Sites Git은 09ae7c5 → f6291a7750199b1264efca61b9d610c1f83951ca, 최종 양쪽 트리 9d2896f5d27d881d9c0d6c0498ea40b21df34101 일치. 공개 배포 appgdep_6b2d0d7674bc81919f6147ef472e223e 성공. 기존 주소에서 비로그인 HTTP 200, 로컬과 본문·스크립트·CSS 일치, 일시정지 v20, 기본 모자와 해제 후 보트 1.8배를 확인했습니다. 원본 ASJ 앱과 분석 기능은 작업 범위 밖입니다.
- v18 → v20 모델은 인덱스를 공유하고 색·법선을 16비트로 저장합니다. 모자 포함 삼각형 5,984 → 5,876, 정점 17,952 → 7,264, 라이더 버퍼 646,272 → 209,592바이트. 가로 844×390·세로 390×844 총 2,922프레임의 장면 계산에서 최대 그리기 호출 85회와 텍스처 6개 유지. 단일 HTML은 1,198,950 → 1,204,584바이트. 실제 GPU 시간 측정은 아닙니다.
- 웹 빌드 및 테스트 300개 통과. 내부 브라우저에서 세 시점과 체형·색상·모자, 수동 HS ROLL TO BLIND 1,165점, 자동 크로우 모브 및 일반 조작 복귀를 확인했습니다. 다음 확인 대상은 실제 iPhone·Android의 두 손 입력, 장시간 FPS와 발열입니다.

## 2026-12-24 20:59 KST · ASJ v18 시점별 조향 공개

- 조이스틱과 도감 화살표는 화면 좌표 기준입니다. 라이더는 좌우, 보트는 라이더와 반대인 좌우, 측면은 위가 강 건너쪽(월드 +X), 아래가 카메라 쪽(−X)입니다. 측면은 수면의 오르내림과 무관하게 이 기준을 유지합니다. 레귤러 기준 HS 진입을 위한 바깥 방향은 라이더 →, 보트 ←, 측면 ↑이며 TS는 반대입니다. 구피·스위치에서는 반대쪽을 안내합니다. 힐·토는 보드 진행 방향이 뒤집힐 때도 구분합니다. 입력 중 카메라를 바꾸면 손 위치를 새 축으로 다시 계산하고, 리플레이 복귀 시 도감에도 반영됩니다. 측면 방향키 ↑↓ 추가, A·D 유지. 조작 난이도와 판정은 유지했습니다.
- [GitHub main](https://github.com/jongsunP/wake-ride/commit/41e4d9f66732d663b6808a17101174057369e1ef) `41e4d9f`, Sites `f13bf4b` 동일 트리 `c523e38389042f09e3e19b00860d89cd8e1b12a2`. 공개 v18 `appgdep_6b2d090fe9c881919ea5bab91e5fbb1c` 성공. 익명 200, 본문·JS·CSS 일치, 공개판 v18 측면 상하 조이스틱·안내 확인.
- 자동 테스트 298개 통과. 가로·세로, 3배율, 속도·위치·로프 호선 등 카메라 투영 720조건과 방향 전환·취소·도감 확인. 브라우저에서 보트 왼쪽·측면 위로 각각 HS 롤 투 블라인드 1,165점, 측면 아래로 TS 크로우 모브 1,190점 확인. 이후 실제 iPhone·Android 두 손 조작과 화면 전환 및 장시간 발열·FPS는 별도 검증입니다.

## 2026-12-24 20:54 KST · ASJ v17 공개

- 사용자는 특히 일시정지 메뉴의 가독성을 요청했습니다. 계속 타기·리플레이와 새 경기를 분리하고, 조작법·기술 도감·내 설정은 본문만 스크롤합니다. 480×270 가로에서 메뉴 본문이 사라지던 문제를 수정했습니다.
- 산타 모자 기본 착용. 일시정지 → 내 설정 → 산타 모자에서 토글합니다. 모자를 꺼도 다른 설정과 경기 시작을 거치며 유지하고 새로고침 시 초기화합니다. 구형 아파트와 동 번호를 제거하고 강변을 유리 외벽·테이퍼 타워·트윈동이 있는 서울 업무지구로 교체했습니다. 3D는 웹에서도 전문 모델과 재질로 개선 가능하나 기존 동작, 장비와 손잡이 결합 및 모바일 부하 검증이 필요합니다. 모델 교체 작업은 하지 않았습니다.
- [GitHub main](https://github.com/jongsunP/wake-ride/commit/b4cf0e0ebb67d98e2616511da99748701391dd7d) `b4cf0e0` 및 Sites `9a14dcd` 트리 일치. 공개 v17 `appgdep_6b2d07d1f14c81919c1dfe70e9cd60c9` 성공, 익명 HTTP 200과 JS/CSS, 출시판 모자 스위치 켜짐 확인. 292개 통과. 브라우저에서 모자 착탈·유지, 대회 5개 기록, 리플레이와 가로·세로 화면 확인. 가상 카메라 2,922프레임에서 최대 예상 드로우 수 유지. v16 대비 머리에 370삼각형 추가, 건물 인스턴스 444→395. 모바일 실기기 FPS·발열은 미측정.

## 2026-12-24 20:45 KST · ASJ v16 경량 디자인 공개

- 사용자는 게임이 무거워지지 않는 범위에서 디자인 개선을 원합니다. 맑은 서울 강변과 대회 분위기를 유지하고 기존 상수만 바꿔 하늘·강변·광원·청록 수면과 흰 웨이크 대비를 정리했습니다. 점수판, 착지 결과, 조이스틱 눈금과 기술 버튼, 시범·일시정지 메뉴는 CSS와 SVG로 정돈했습니다. 조작·판정과 기존 분석 앱은 그대로입니다.
- [개인 GitHub main](https://github.com/jongsunP/wake-ride/commit/bd0cb56cec01f26e23064b9e2b4206fed3447e11) `bd0cb56`, Sites 소스 `6fb7e12`, 파일 트리 `0410305d01bc01ccd3b6379e48ee68fb470def4d` 일치. 기존 주소 v16 배포 `appgdep_6b2d0592e65081919bd1279b4f5608ff` 성공. 로그인 없이 HTTP 200, 본문·JS·CSS 대조와 공개판 v16 진입 확인.
- 테스트 289개 통과. 빌드 시 CSS 축소와 WAV 무음 패딩 제거로 단일 HTML 1,205,406 → 1,190,167바이트, gzip -9 513,851 → 513,300바이트. 3개 음원의 PCM 바이트 일치 및 브라우저 로딩 확인. 7개 모바일 크기에서 점수판과 메뉴 사이 8~14px. 수동 롤 투 블라인드 1,165점 유지. 로컬 QA 도구 `qa/design-cost.mjs`로 v15와 총 2,922프레임 비교 시 지오메트리 38개, 재질 21개, 텍스처 6개, 조명 2개, 버퍼와 추정 드로우 수 동일. 실기기 FPS와 CSS 합성·발열 측정은 별개입니다. 다음은 v15 아래의 기기·라이더 검증부터 진행합니다.

## 2026-12-24 20:36 KST · ASJ v15 공개 완료

- 사용자 요청은 v14 검토 순서대로 웹에서 가능한 개선을 최대한 처리하고 개인 GitHub와 현 공유 주소에 공개하는 것입니다. 토큰이 부족하면 검증 가능한 범위별로 저장하고 남은 항목과 다음 작업을 기록합니다. 이번에는 아래 웹 범위를 한 번에 공개했습니다.
- [GitHub main](https://github.com/jongsunP/wake-ride/commit/6a8b3ff829e8efb55f7994c60bcf492d794e78cc) `6a8b3ff`, Sites 소스 `59af2c7`. 이력은 분리하고 동일한 트리 `e183edeb534792542151526fd08fba95ff7c7537` 확인. Sites v15 배포 `appgdep_6b2d0381a51081918b161fe7acc9c8c6` 성공. 기존 주소 비로그인 HTTP 200, 본문·JS·CSS 일치, 실제 공개판 일시정지 v15·내 설정·5회 대회 확인. ASJ 원본 앱의 기존 로컬 변경은 그대로 두고 네이티브 빌드나 회사 업무는 진행하지 않았습니다.
- 준비 직전 해제·역조향과 기술 버튼의 물리 틱 내 입력 순서를 통일하고, 준비 시 다음 진입면을 표시합니다. 계속 바깥으로 밀면 이전처럼 바깥으로 뜁니다. 그랩 유지 예약과 본 인정 시점을 맞추고, 낮은 점프는 앞서 입력한 동작부터 허용해 과한 회전만 줄였습니다. 기술별 이륙 준비와 정점 회전, 블라인드 착지, 글라이드 견인거리 및 로프 처짐, 멜론·노즈·테일을 반영했습니다. 모든 플립에 몸 위치를 강제로 보정하면 튀므로 거리 보정은 글라이드에만 적용했습니다.
- 광원·카빙 물보라·착수 잔물결·반사 빈도, 슬로모션 보간, 시범·리플레이 전신 구도와 일시정지 비교를 적용했습니다. 도감 → 시범 → 따라 타기 → 자유 라이딩에서 직접 도전 → 성공한 동일 기술 리플레이의 시범 비교(팝·정점·착지 동기화) 순서입니다. 스탠스·체형·장비·조작 크기와 선택형 효과음·진동이 있습니다. Sound로 인보트·물보라·착수 효과음을 제작해 모노 16kHz WAV로 포함했습니다.
- 5회 대회는 낙수 0점도 한 시도이고 각 행에서 재생합니다. 도감 개인 베스트는 세션 내 유지하고 수동 JSON 저장·불러오기만 지원합니다. 새로고침 시 초기화하며 계정·로컬스토리지·서버 업로드는 없습니다. 지원 브라우저에서 경기장 화면만 무음 MP4/WebM으로 생성하고 사용자 선택으로 저장·공유합니다.
- 검증은 npm test 289/289, 웹 빌드, diff 점검 통과. 엔진에서 양손 24조건, 수동·시범 12종과 양 스탠스, 3체형 시범 28,626프레임 주요 부위·보드 로프 교차 0건, 세로 보트 시범 확대 4,376프레임 장비와 전신 경계 잘림 0건. 내장 브라우저 로컬에서 844×390 수동 HS 롤 투 블라인드 1,165점, 가로·세로 비교, 구피·노즈, 대회 5회 합계 2,015점, 작은 화면 320×568·568×280, 도감 시범·연습·직접 도전, 효과음 로딩 확인. 390×844 H.264 무음 MP4 6.439초 저장 후 4구간 디코딩 확인. 영상 공유는 외부 전송 없이 버튼과 모의 호출까지입니다.

### 다음에 이어갈 일

1. 다음 시작은 두 원격의 대응 트리를 확인한 뒤 공개판으로 실제 iPhone Safari·Android Chrome에서 양손 끝점 입력, 탭/앱 중단 복귀, 녹화 저장·공유 시트, 효과음 지연과 지원 기기 진동, 15분 이상 프레임·발열 확인입니다. 브라우저 가상 크기와 수치 검증은 실기기 결과가 아닙니다.
2. 초보자가 한 번에 따라 타고 수동으로 성공하는지, 실제 라이더가 자막 없이 동작을 구분하는지 확인합니다. 저점프의 보조 체공·회전 허용량은 게임성 절충이며 피드백으로 조정합니다. 비교는 현재 시범 12종과 일치한 착지의 정지·탐색에 한정됩니다. 미완성 시도 비교, 마지막 착지 뒤 여유 구간, 로프 길이 설정과 글라이드 외 견인거리 개선은 후속 후보입니다.
3. 앱 전용 오프라인 자동 보존은 웹에 도입하지 않았습니다. 네이티브 통합·스토어 출시나 영상 분석은 별도 요청 시 진행합니다. 하단 v14 검토는 구현 이전의 비교 근거입니다.

## ASJ v14 유료 앱 품질 검토

2026-12-24 20:18 KST. 사용자는 기존 게임과의 비교에 더해 독립된 유료 앱으로서의 완성도 검토를 요청했습니다. **아래는 제안이며 미구현입니다.** 공개 웹과 GitHub 소스는 v14 유지. 현재 웹의 무로그인·새로고침 초기화 정책도 유지합니다.

### 이번에 확인한 차이

- [Trickwater 베타](https://trickwater.vercel.app/)는 예전 [GlideWater 제작자 글](https://www.reddit.com/r/ClaudeAI/comments/1x9wt73/how_i_communicate_with_claude_vs_what_i_get_from/)의 데모 링크에서 연결됩니다. 현재 화면과 조작 설명을 직접 확인했습니다. 경기·자유 주행·훈련을 구분하고, 에지에 따라 퍼지는 물과 보드 뒤에 남는 선이 눈에 띕니다. ASJ는 큰 라이더와 한국 도심 배경, 순서 입력 방식을 유지할 가치가 있습니다.
- [Pocket Shredders](https://apps.apple.com/kr/app/pocket-shredders/id6823505217)는 두 엄지 조작과 트릭 수집·성장, [Wakeboarding Gizmo](https://apps.apple.com/kr/app/wakeboarding-gizmo/id6800885335)는 진입면별 명칭·도감과 점수 설명, [Butter Cutter](https://buttercutter.app/)는 시범→직접 타기→실패 이유가 참고점입니다. [Ripper Skipper](https://github.com/carimura/ripperskipper#controls)는 잡는 손과 위치별 그랩을 구분합니다. 별도 유료 앱 [True Skate](https://apps.apple.com/kr/app/true-skate/id549105915)에서는 미세 조작에 대한 반응과 리플레이 공유가 좋은 비교점입니다. 이들 항목은 스토어·공식 자료 기준입니다.
- [국내 경기 1:15:24](https://www.youtube.com/watch?v=Z37jTTPVIJ8&t=4524s)와 [뭄바 결승 46:20](https://www.youtube.com/watch?v=YXXwGZxmmFk&t=2780s)을 포함해 여러 구간의 화면을 확인했습니다. 보드가 파도에서 빠져나올 때 한쪽에 남는 짧은 물줄기, 흰 거품과 어두운 립, 간결한 선수 장비와 수면 대비가 참고점입니다. 두 영상 모두 표본 관찰이며 동작 각도를 추출하지 않았습니다.

### 다음 개발 순서 제안

1. **같은 의도에 같은 결과.** 첫 우측 끝 직전 10.296m, 같은 물리 틱에서 해제→JUMP는 투웨이크 395점, JUMP→해제는 알리 40점입니다. 반대쪽도 재현됩니다. `src/assist.js`에서 같은 틱의 해제·역조향을 모아 판정하고 끝까지 계속 미는 바깥 점프는 보존합니다. `src/main.js`의 ‘준비!’ 시점 힐·토 표시는 현재 바깥쪽 속도 기준이어서 다음 진입면과 반대였습니다(24/24). 기본 스탠스에서 왼쪽 끝은 TS 크로우 모브, 오른쪽 끝은 HS 텐트럼입니다. 중앙에는 기존 ‘준비!’만 유지하고 스틱 옆에 예상 진입면을 표시합니다. GRAB 0.8초는 준비 시점에 누르면 일반 그랩, 팝 시점에 누르면 인디 본으로 나뉩니다. 유지 의도를 예약하고 자세가 성립할 때만 실제 판정과 표시를 함께 바꾸는 방안을 검토합니다.
2. **기술마다 이륙 전부터 다르게.** HS에서 네 종류의 선입력(JUMP·FLIP·ROLL·GLIDE)이 첫 공중 프레임까지 134틱 동안 보드·상체·손 변환을 공유합니다. [텐트럼의 트립 엣지](https://www.wakeboardingmag.com/blog/how-to/higher-learning-wakeboarding/2004/05/06/trippin-out/)와 백롤의 진입, 레일리의 신전이 마지막 0.2~0.3초부터 구분되게 합니다. 늦게 누르는 조작은 유지합니다. 정점에서 엔진의 스핀 누계가 KGB는 선입력 360°·시연 12°, [크로우 모브](https://www.wakeboardingmag.com/blog/how-to/higher-learning-wakeboarding/2015/08/05/how-to-learn-your-first-mobe-crow-mobe/)는 85°·180°였습니다. 실제 선수 각도가 아닙니다. `assist.js`, `demos.js`, `practice.js`에서 팝·정점·패스·착지 기준을 공유하도록 검토합니다.
3. **낮은 점프와 큰 기술의 차이.** 중앙 평수에서 0.15초 간격 ROLL→ROLL→SPIN→SPIN→GRAB은 상승폭 0.35m, 궤적상 약 0.54초를 1.56초로 늘려 1,445점입니다. 같은 입력의 투웨이크는 3.05m·1,800점입니다. 실전에서 낮은 점프를 할 때는 표현 가능한 동작만 인정하고 큰 기술은 다음 진입 연습과 연결하는 안입니다. 자동으로 방향을 돌리거나 입력 타이밍을 어렵게 하지 않습니다. 자유·시범과 대회 규칙을 구분할지는 사용자와 결정합니다.
4. **손잡이·수면·중계 구도.** HS 레일리에서 견인점~핸들 거리가 13.97~14.98m로 달라져도 줄은 팽팽한 직선입니다. 로프 관통 수정과 별개로 손잡이 기준 거리·양팔 도달·줄 처짐을 함께 조정합니다. 수면 반짝임과 라이더 조명 방향을 통일하고 카빙 때 한쪽에 퍼지는 물막과 착수 직후 부서지는 거품을 강화합니다. 보트 시점의 배트윙 1.8배 확대를 좌표 투영한 결과 세로 390×844는 189프레임 중 126개에서 보드 일부가 잘렸고 가로 844×390은 0개였습니다. 시범·리플레이에만 전신 자동 구도를 제공하고 수동 줌을 보존합니다. 120Hz 화면 가정 0.25배속에서 1초에 서로 다른 자세 31개, 반사 패스 90회였습니다. `main.js`의 샘플 정수 내림과 `quality.js`의 동일 시간 반사 갱신을 확인합니다. 실기기 FPS 측정값은 아닙니다.
5. **첫 구매 경험.** 예시로 첫 1분에 원하는 기술 선택→시범→같은 기술을 수동 착지→내 장면을 나란히 비교합니다. 앱에서만 스탠스·기술별 베스트·도감과 개인 기록을 오프라인으로 보존하고 5개 기술로 경기 한 세트를 구성합니다. 로프 하중, 팝, 착수의 효과음과 햅틱, 조절 가능한 조작 영역, 영상 저장·공유를 검토합니다. 새 도시나 멀티플레이보다 한 코스의 반복 가치를 먼저 확인합니다.

출시 판단 전에는 실제 iPhone·Android에서 양손 입력, 중단·복귀와 15분 이상 열·프레임 유지, 초보자의 첫 성공, 실제 라이더의 무자막 기술 식별을 확인합니다. 이번 검토는 브라우저·엔진 재현과 공개 자료 범위입니다.

## 2026-12-24 20:09 KST · ASJ v14 공개 완료

- 사용자 요청에 따라 작업 중 기존 공개판을 유지하고, 검증 후 개인 GitHub 보관과 기존 Sites 주소 공개를 함께 마쳤습니다.
  [GitHub main `697236a`](https://github.com/jongsunP/wake-ride/commit/697236a7f2d4ccc97c8fc1d2263b61ffabbc3516)과 Sites Git `8a5b69cfc1d791b3c9e5a48d569d35be50dcd25b`의 파일 트리 `faa1c116a357667ea021688c960ad856a6484476`가 일치합니다.
  Sites 버전 `appgprj_6b2cd2df79fc8191b0b1c82b131e18e5~appgver_228fdd6d9c8c8191a3b6d1b701927367`,
  배포 `appgdep_6b2cfd24dbe0819194008a6528b5c79c` 성공. 공개 주소·계정·저장소 이름은 유지하고 Sites 표시 제목을 ASJ로 변경했습니다.
- 아래 v12 검토의 5개 항목을 반영했습니다. 수동 턴을 실제 도달 거리로 판정하고 초입 입력을 잠시 보관합니다.
  1,848건 중 도달 863건과 미도달 985건을 모두 맞췄습니다. 중앙에서 스틱을 되돌린 뒤 강제 복귀, 착지 직후 JUMP 드래그의 중복 점프를 막았습니다.
- 역순 입력에서 핸들 패스와 어깨·손의 회복 순서를 조정하고 글라이드 연속 스핀 및 바깥쪽 그랩을 보정했습니다.
  2키 864건 관통 49→0건. 역순 3,020건, 8~10m 그랩 2,440건, 비정형 3키 600건, 자동 12종에서도 검사 구간 내 교차 0건입니다.
  일부 표본이 겹치며 로프 3구간 중심선과 머리·조끼·다리·보드의 교차 검사입니다.
- 90초 도전은 상위 10회 착지만 합산하고 교체 차액과 기술 원점수를 구분합니다. 동일 입력의 제자리 롤 90회 4,025점, 투웨이크 롤 25회 7,760점입니다.
  자유 라이딩 누적은 유지했습니다. 연습·리플레이 중 화면 전환 시 진행과 일시정지를 보존합니다. 작은 가로 화면의 결과·줌·조작 위치도 조정했습니다.
- 웹 빌드와 테스트 262개 통과. 내장 브라우저 가로·세로 9개 크기에서 주요 조작부와 연습 화면을 확인했습니다.
  수동 JUMP→ROLL→BLIND와 BLIND→FLIP은 각 1/1 착지했습니다. 비로그인 HTTP 200, 공개 페이지 본문·코드·스타일 일치 및 오프닝과 메뉴 v14 확인.
  ASJ 앱·AI 분석 코드는 건드리지 않았습니다. 다음 검증은 실제 휴대폰 양손 조작, 앱 전환 복귀(모의 이벤트만 검사), 장시간 성능입니다.

## 2026-12-24 19:54 KST · v13 공개 및 개인 GitHub 저장

- 사용자가 다른 기기에서 직접 코드를 확인할 수 있도록 게임을 독립 저장소로 보관했습니다.
  [README](https://github.com/jongsunP/wake-ride#readme)에 기능별 코드 위치와 로컬 실행법이 있습니다.
  GitHub `main`의 v12 `5b55f5b`와 [v13 `5434d39`](https://github.com/jongsunP/wake-ride/commit/5434d393ebeb067f6883e8e19e55115a2396cadf)는 각각
  Sites `41d4c75`, `bbaa9061e1bf34dff0b8634953e0675fcf1fd7a4`와 파일 트리가 일치합니다.
- 기존 공유 주소에 게임만 배포했습니다. Sites 버전 13 `appgprj_6b2cd2df79fc8191b0b1c82b131e18e5~appgver_e6fe32a6b63881919f5156c230944f93`,
  배포 `appgdep_6b2cf9ace03c8191bb6e4a35c105e53b` 성공. 비로그인 HTTP 200과 배포 파일의 본문·스크립트·스타일 일치 확인.
- 처음 약 4.35초 동안 도크에서 로프가 팽팽해지고 앞발이 들리면서 자동 점프 후 카메라가 라이딩 시점으로 연결됩니다.
  탭으로 건너뛸 수 있고 동작 줄이기 설정을 따릅니다. 오프닝은 점수·시간·착지·리플레이에 포함되지 않으며 재시작과 90초 도전에는 반복되지 않습니다.
- 197개 테스트 통과 및 웹 빌드 성공. 로컬 모바일 크기별 확인 후 공개판에서도 오프닝 → 수동 조작 → 일시정지 메뉴의 v13, 0점·착지 0/0을 확인했습니다.
  실물 휴대폰 양손 조작 및 장시간 성능은 미검증입니다. ASJ 앱의 기존 로컬 변경은 그대로 뒀습니다.
- 다음 개발은 아래 v12 검토의 수동 턴·드래그, 역순 로프 관통, 90초 도전 채점과 모바일 복귀·좁은 가로 화면 개선부터입니다. v13에서는 이 항목들을 수정하지 않았습니다.

### 게임 소스와 배포판 동기화

기존 Sites 이력에 회사 이메일이 들어 있어 GitHub에는 개인 계정의 비공개 이메일로 v12부터 별도 이력을 만들었습니다.
기존 게임 폴더의 로컬 `main`은 Sites 이력이며 GitHub 리모트 이름은 `github`입니다. GitHub와 Sites는 자동 연동되지 않습니다.
재개 시 두 원격의 변경을 확인하고 `git fetch github main` 후 `git diff github/main HEAD`로 비교합니다.
서로 다른 이력을 합치거나 Sites 이력 전체를 GitHub에 밀지 않습니다.
양쪽에 새 버전을 반영할 때는 직전 GitHub 원격과 대응하는 Sites 버전에 차이가 없는지 확인한 뒤
게임 폴더에서 `git commit-tree 'HEAD^{tree}' -p github/main -m '버전 및 변경 요약'`으로 GitHub용 커밋을 만들고
해당 커밋만 `git push github <sha>:refs/heads/main`으로 올립니다. 두 파일 트리와 공개 응답을 각각 확인합니다.

## 2026-12-24 19:43 KST · 공개 버전 12 추가 검토

사용자가 링크를 이미 공유했습니다. 기존 주소의 Sites 공개 상태, 비로그인 200과 배포 코드·스타일 일치를 확인했습니다. 게임 Git `main` `41d4c75` 유지, 검토만 진행했습니다. 아래는 사용자 제보 통계가 아닌 버전 12의 재현 결과입니다.

1. **수동 턴.** 양쪽에서 끝에 도달하기 한 틱 전 반대 조향을 하면 실제 10.35m까지 나가도 알리 85점입니다. 같은 6m 복귀 지점에서 누른 정상 투웨이크는 395점입니다. 첫 턴에서 좌우, 세기 4개, 22시점(준비 직전 18틱~직후 3틱) 조합 176건 중 10.30m 도달 92건에서 60건 누락. `src/steering.js`에서 바깥쪽 속도가 남은 동안 슬라럼 판정을 지우지 않은 메모리 내 비교는 92/92 성공, 미도달 84건 오판·강제 잠금 0건이었습니다. 추가로 짧은 역조향 후 즉시 스틱을 놓는 조건도 확인할 것.
2. **한 번의 JUMP 드래그가 두 번의 점프가 됨.** 첫 평수 JUMP에서 ROLL로 밀어 떼는 모의 포인터를 실제 `main.js`로 검사했습니다. 64틱은 백롤 1회, 65틱은 알리와 백롤 2회입니다. 착지 시점에 이미 잡은 제스처와 새 터치를 분리하고 같은 제스처의 기술을 같은 점프에 귀속하는 쪽을 권합니다.
3. **역순 로프 관통.** `src/scene.js`의 실제 보트 기울기 주파수 2로 맞춰, 양쪽 진입·스탠스 2종·간격 0~0.8초 9개·허용된 2키 24조합 중 49/864건에서 3개 로프 구간과 신체·보드의 교차를 검출했습니다. BLIND→FLIP 26, SPIN→FLIP 18, BLIND→GLIDE 4, BLIND→GRAB 1. HS BLIND 후 0.4초에 FLIP이면 조끼·머리에 11틱 교차합니다. 정순 288건·3종 486건·자동 12종은 여전히 0건입니다. 기존 qa/public-v11-review.mjs는 주파수 2.6이므로 다음 검증 때 실제 장면과 통일합니다.
4. **90초 도전.** 매초 제자리 ROLL 90회 32,425점, 양쪽 투웨이크 ROLL 25회 18,110점. ROLL 뒤 0.15초에 SPIN과 GRAB을 번갈아 연결하면 97,855 대 41,695점입니다. 후자의 상위 10회만 비교하면 11,350 대 17,750점입니다. 자유 라이딩은 보존하고 도전 채점만 조정하는 안을 검토합니다.
5. **모바일 복귀와 화면.** blur 또는 문서 숨김 모의 이벤트는 따라 타기와 리플레이를 끝내 버립니다. 내장 브라우저의 숨긴 빈 탭 생성만으로는 재현되지 않아 실기기 확인이 필요합니다. 공개판 568×260에서 인디 텐트럼 투 블라인드 따라 타기 성공, 결과 카드가 기술명 영역에 8px 겹치며 568×220에서는 기술명 전체를 덮습니다. 320×568 세로와 수동 복귀는 정상입니다.

다음 우선순위는 수동 턴·드래그, 역순 자세, 도전 채점과 모바일 복귀입니다. 변경이나 추가 배포는 진행하지 않았습니다.

## 2026-12-24 19:37 KST · 버전 12 공개 완료

- 당시 버전 12를 공개했습니다. 사용자의 후속 배포 지시로 버전 11 유지 결정을 갱신했습니다.
  [SUWONJSPARK88](https://wake-ride.parkjongsunfrankie.chatgpt.site)의 기존 주소와 공개 범위를 유지했습니다. 게임만 배포했고 ASJ 분석, 회사 자료, 계정 변경은 없습니다.
- Sites Git `main` `41d4c756df79358ac9f6bc75d9e8cb6b48df19fe`에 게임 소스 7개와 테스트 4개를 반영했습니다.
  버전 ID `appgprj_6b2cd2df79fc8191b0b1c82b131e18e5~appgver_6780ca99c2a88191a1896ca78c1aad22`,
  배포 ID `appgdep_6b2cf560989c8191b1cc3234ec5da086`, 결과 `succeeded`입니다. 이전 공개 기준은 v11 `6622801`입니다.
- 직전 조작·로프 보정, 작은 화면 안내, 중앙 통과 판정을 포함합니다. 재빌드와 테스트 189개 통과.
  비로그인 HTTP 200 및 HTML의 게임 본문, CSS, 게임 스크립트가 검증한 빌드와 일치했습니다.
  내장 브라우저에서 공개 주소의 경기장·조이스틱·JUMP·첫 안내를 확인했습니다. 실기기 양손 터치와 지속 성능은 미검증입니다.
- 배포 압축본과 검증 자료는 로컬 `qa/history/20261224/`에 보관하고 로컬 서버는 종료했습니다.
  다음 작업은 공개 버전 12에서 iPhone Safari·Android Chrome의 양손 입력, 조향 전환, 화면 회전, 연속 플레이 확인입니다.
- 개발 계기는 AI 라이딩 영상 분석을 위해 게임의 트릭 판정 방식을 찾아보다 직접 웹게임을 만든 것입니다.
  지인 개발자에게 공유할 때는 짧은 농담으로 소개합니다. 모델 추가 학습을 진행한 것으로 표현하지 않습니다.
  소개 문구를 게임에 추가하거나 외부로 전송하지 않았습니다.

## 2026-12-24 19:31 KST · 조작과 로프 관통 개선, 로컬 검증 완료

- **공개판은 버전 11 그대로 유지**합니다. 별도 배포 지시 전까지 게임 전용 Sites Git과 공개 주소는 수정하지 않습니다.
  이전 검토의 5개 항목을 `~/Repository/wake-ride`의 `main` 기준점 `6622801` 위 미커밋 변경으로 보존했습니다.
  로컬 웹 산출물은 `dist/index.html`, 실행은 `npm start` 후 http://127.0.0.1:8717/ 입니다. ASJ 앱과 분석 기능은 그대로입니다.
- `src/assist.js`, `src/run.js`에서 오른손 입력 순서를 즉시 표시하고 유효한 기술에만 체공 보정을 적용합니다.
  이번 조정값은 한 점프에 추가 시간 총 1.6초, 최대 더블 롤과 1080° 스핀입니다. 백롤 이후 ROLL 50회는
  체공 30.87초·17,780점에서 1.65초·1,120점(더블 롤)으로, 불가능한 GLIDE 50회는 1.65초·780점(백롤)으로 확인했습니다.
  착지 직전의 입력도 해당 점프로만 처리하며 공중에서 누른 키로 다음 점프를 시작하지 않습니다.
  1.550초와 1.5583초 BLIND 모두 한 번의 ROLL TO BLIND로 착지했습니다.
- `src/main.js`, `src/game.css`에서 자동 진입 도중 다시 잡은 방향은 착지 때까지 유지한 경우에만 반영합니다.
  첫 입력 전 6초가 지나도 안내를 유지하고 작은 가로 화면에도 표시하며 ‘준비!’가 집중 모드 안내보다 우선합니다.
  `src/touchdown.js`, `src/judge.js`에서 이륙 시 저장한 진입 방향으로 착지와 리플레이를 판정합니다.
  중앙 직전 좌우 약 5.7cm에서 이륙한 8.41m 사례 모두 반대편 착지로 정정했습니다.
- 플립 시작 후 그랩 0.40초, 첫·두 번째 스핀 0.60·0.86초, 블라인드 0.90초부터 동작을 이어갑니다.
  `src/rider.js`에서 지지하는 손을 바 중앙으로 옮기고 팔 도달 거리와 보드 끝을 고려해 핸들을 조정했습니다.
  12종 수동 조합 288건의 로프 교차 42→0건, 3종 486건 206→0건, 불규칙·늦은 입력 816건 모두 목표 기술 착지 및 교차 0건.
  자동 12종에서도 검사한 로프 3개 구간과 머리·조끼·다리·보드 메시 교차가 없었습니다.
- `npm test` 189개 통과. `tests/assist.test.mjs`, `tests/wake-crossing.test.mjs` 수정과 신규
  `tests/controls.test.mjs`, `tests/flip-rope.test.mjs`를 다음 소스 반영 시 함께 포함합니다.
  로컬 웹 빌드 및 서버 응답 비교 통과. 내장 브라우저에서 667×320, 568×260, 320×568의 첫 안내를 육안 확인했습니다.
  세로에서 HS ROLL TO BLIND(1,170점) 후 가로 전환과 SW TS CROW MOBE(+1,145점) 모두 CLEAN, 누적 2,315점입니다.
  실기기 iPhone Safari·Android Chrome 동시 터치와 지속 성능은 미검증입니다. 다음은 이 개발본의 실기기 체감 확인입니다.

## 2026-12-24 19:18 KST · 공개판 실전 검토

기존 공개 버전 11(`6622801`)과 동일한 로컬 웹 산출물을 검토했습니다. 기존 168개 테스트는 통과했습니다.
시연용 링크는 유지합니다. 아래는 추가로 재현한 문제와 검토 의견입니다. 게임 소스나 배포본은 바꾸지 않았습니다.

1. **연타로 체공과 점수가 늘어납니다.** 오른쪽 끝에서 놓고 백롤을 하면 체공 1.65초, 780점입니다.
   0.2초 간격으로 ROLL을 5회 더 누르면 3.94초, 6회전인데 DOUBLE ROLL 2,480점이 됩니다.
   실행할 수 없는 GLIDE도 50회 누르면 백롤 체공이 11.11초로 늘어납니다.
   `src/run.js`의 flightStep에서 유효 동작을 먼저 판별하고 한 번의 점프에 주는 총 보정량을 제한합니다.
   더블 롤, 연속 스핀과 12개 조합은 보존합니다. 90초 점수 경쟁 확대 전에 우선 해결할 사항입니다.
2. **입력 순서를 우선합니다.** 같은 롤에서 체공 1.550초의 BLIND는 롤 투 블라인드 1회,
   1.5583초는 백롤 뒤 새 평수 블라인드로 2회입니다. 오른쪽 입력 표시는 같습니다.
   `src/assist.js`의 착지 직전 남은 입력을 구분해 가능한 후속기는 같은 점프에 연결하고,
   새 점프 예약은 의도가 명확할 때만 구분해서 보여주는 방안을 검토합니다.
   `src/main.js`의 왼손 재접촉도 팝 한 틱 전부터 밀면 무시되고 한 틱 뒤는 동작합니다(모의 포인터).
   자동 진입 확정 후에도 계속 잡은 방향은 추적하고 착지 후에만 적용하는 방안을 권합니다.
3. **첫 시도와 안내.** 내장 브라우저 667×320 가로 첫 안내가 숨겨집니다. 690px 이하 가로 CSS와
   6초 자동 종료 조건을 개선하고, 집중 모드 알림과 준비 문구가 겹칠 수 있어 우선순위를 조절합니다.
   320×568에서 크로우 모브 따라 타기 성공, 568×260에서 롤 투 블라인드 입력 후 세로 복귀와
   1,165점 기록은 확인했습니다. 실제 사용자의 반응, 실기기 멀티터치와 프레임은 별도 확인 대상입니다.
4. **수동 기술의 자세.** 스탠스 2개, 자동 기술 12종의 순서를 준비·이륙 시점부터 0~0.5초 간격 6가지로
   수동 실행한 288개 모두 목표 기술로 반대편 착지했습니다. 매 틱 3개 로프 구간과 몸통·다리·머리·보드의
   메시 교차를 검사해 크로우 모브 24건, 스케어크로우 4건, 인디 텐트럼 투 블라인드 14건에서 관통을
   확인했습니다. 자동 12종은 0건입니다. 인디 텐트럼 투 블라인드에서 팔 길이도 최대 약 25% 늘어납니다.
   비교 실험에서 플립 뒤 그랩·블라인드와 첫·두 번째 스핀을 동작 단계에 맞춰 실행했을 때
   42/288→0/288, 위 3종을 0~80틱 간격으로 별도 검증했을 때 206/486→0/486이었습니다.
   입력 타이밍을 대신 배치한 모의 검증입니다. 실제 적용 시 입력은 즉시 표시하고 자연스러운 동작 단계에서
   실행하며 늦은 입력과 불규칙한 간격에도 검증합니다.
5. **드문 판정 오류.** 중앙을 지나기 약 5.7cm 전에 기술을 누르면 다음 틱에서 이륙 지점의 부호가 뒤집혀
   8.41m 비행해도 립까지 11.68m 부족 표시가 나옵니다. 이륙·착지·리플레이가 같은 진입 방향을 참조해야 합니다.

로컬 재현 도구는 게임 폴더의 `qa/public-v11-input.mjs`, `qa/public-v11-review.mjs`입니다.
두 번째는 `--sweep`으로 촘촘한 간격을 검사하고 `--phase --late .60`으로 비교합니다.
이 도구들은 Git 제외 대상입니다. 개인 기록에만 결과를 남깁니다.

## 2026-12-24 19:12 KST · 첫 공개판 유지와 다음 시작점

- **현재 공개판은 버전 11**입니다. Sites의 공개 설정과 소스 `6622801`, 로컬 게임
  `main`, 로그인 없이 받은 게임 본문과 스크립트가 일치합니다. 게임 Git 작업 폴더는
  깨끗하고 테스트 168개를 다시 통과했습니다. 기존 QR도 위 공개 주소로 연결됩니다.
  이번 정리에서는 코드를 바꾸거나 다시 배포하지 않았습니다.
- **공개 베타로 공유하기에 충분하다는 검토 의견**입니다. 수동 주행과 12종 자동 시연,
  90초 도전, 착지 판정, 점수와 리플레이를 한 링크에서 경험할 수 있습니다.
  사용자는 원하는 조작감에 가까워졌다고 평가했습니다. 실제 외부 사용자 반응은 아직 모릅니다.
- 다음 개선은 현재 공개본을 유지한 채 같은 소스에서 로컬로 검증합니다. 후속 배포는 별도
  요청이 있을 때 진행합니다. 기존 웹의 재현 기준은 버전 11, 이전 비교 기준은 버전 10입니다.
  게임 폴더의 이전 웹 산출물과 검증 사본은 로컬 `qa/history/20261224/`에 모았습니다.
- 우선순위는 iPhone Safari와 Android Chrome에서 두 손 동시 입력, 연속 턴, 가로 회전과
  전체화면 복귀, 몇 분간 프레임과 발열 확인입니다. 처음 타는 사람이 별도 설명 없이
  ‘준비!’에서 손을 놓고 기술을 이어갈 수 있는지도 봅니다. 실기기 측정 전에는
  모바일 성능이나 대규모 동시 접속을 보장하지 않습니다.
- ASJ 앱의 기존 미커밋 연동 상태는 [ASJ 기록](action-sports-journal-app.md)에 구분해
  보존했습니다. 이번 웹 공개에 앱 빌드와 영상 분석은 포함하지 않았습니다.

## 2026-12-24 19:09 KST · 턴 반응과 연속 주행

- 원격 기준점(공개 버전 10, 개인 기록 `9a3351e`)을 남긴 후 **버전 11** 공개.
  게임 전용 Git `main` `662280134f957f3307dca5d32fb2ba98bdfd5f94`,
  배포 `appgdep_6b2cef3dd09c8191809ca23f77fc7328` 성공. 비로그인 HTTP 200 및
  공개 본문과 스크립트가 검증한 웹 빌드와 일치하고, 제목 및 문구 갱신을 확인했습니다.
- 긴 턴에서만 가속을 높여 우측으로 3초 유지한 뒤 놓고 ROLL → BLIND를 눌렀을 때
  이륙까지 1.27→1.07초가 걸립니다. ‘준비!’가 나타난 순간 바로 놓고 입력하면 1.32→1.12초입니다.
  시뮬레이션에서 더 높은 속도는 수동 최대 조향 후 관성만으로 반대 끝에 거의 닿아 제외했습니다.
- 자동 턴으로 잠긴 공중에서도 다음 조향을 미리 잡을 수 있습니다. 착지 순간까지 누른 방향만
  물 위에서 이어지고 먼저 놓으면 사라집니다. 공중 경로와 채점은 유지합니다. 연속 라이딩에서
  다음 ‘준비!’가 뜰 때 직전 점수 설명은 닫고 점수는 유지합니다. 전망탑 능선과 겹치던 건물을 덜어냈습니다.
- 테스트 168개 통과. 양방향 × 스탠스 2개 × 조향 7단계 × 대기 7가지 × 기술 입력 5가지로
  980회 시뮬레이션하여 투웨이크 착지와 다음 준비까지 확인했습니다. 추가 점프 0회.
  844×390 내장 브라우저에서 HS 백롤 중 반대 방향을 잡은 뒤 TS 레일리로 2/2 착지,
  총 1,730점을 확인했습니다. 740×340에서 직전 점수 780점과 중앙 신호만 남는 것도 확인했습니다.
  키보드와 화면 버튼으로 확인했습니다. 다음은 실기기 양손 멀티터치와 프레임 유지,
  반복 라이딩에서 준비 정지의 길이와 착지 관성 체감입니다.

## 2026-12-24 19:04 KST · 서울 강변과 조작감 기준점

- 게임 공개 이름은 **SUWONJSPARK88**입니다. 기존 공개 링크와 계정, 게임 전용
  폴더와 Git은 그대로 유지합니다. Sites 표시 이름과 웹 제목, 홈 화면 이름, 메뉴,
  선착장 표지 전체를 바꿨습니다. 공개 버전 **10**, 게임 Git `main`
  `102f135739e1e406a518905bcda5d6b2200ae101`, 배포 `appgdep_6b2cee00d9bc8191a41ac1eec6c66ba4` 성공.
  이 기준점은 다음 조작감 개선 전의 비교 대상으로 남깁니다. ASJ 또는 회사 제품을 배포하지 않았습니다.
- [멜버른 대회 자료](https://nautique.com/press/nautique-athletes-shine-at-moomba-masters)와
  [반포한강공원 자료](https://hangang.seoul.go.kr/www/contents/663.do?mid=463)를 참고해
  서울 도심을 연상시키는 가상 경기장을 만들었습니다. 한강의 아치교, 아파트 동별 외벽,
  고층 업무지구, 전망탑과 낮은 능선, 자전거길과 관람석, 수면 반사를 반영했습니다.
  호주 대회 유튜브 원본 영상은 이번에 직접 재생하지 못했습니다.
- 버전 8(`a50105f`)에서 웨이크 사이 약 8.72→7.33m, 슬라럼 끝 9.8→10.35m,
  왼손은 핸들, 오른손은 기술 순서로 분리했습니다. 중앙에서 놓으면 그 방향으로 감속합니다.
  슬라럼 중 놓으면 끝까지 간 뒤 자동 턴하고 착지 또는 중앙 통과까지 조향이 잠깁니다.
  계속 잡고 직접 반대로 밀면 수동입니다. 바깥으로 미는 중간에 점프하면 밖으로 진행합니다.
  중앙 알리와 원웨이크는 짧고, 최대 높이는 끝까지 나갔다가 들어오는 투웨이크에만 줍니다.
- 버전 9(`ccfc70c`)부터 중앙에는 **‘준비!’**만 표시합니다. 슬라럼 끝에서 최대 0.65초
  장면을 멈추고 90초 도전 시간을 보존합니다. 기술 입력이나 직접 턴 즉시 이어집니다.
  손을 놓은 상태로 끝에 닿기 직전 약 0.09초 입력도 받습니다. 수동 턴의 세기 차이를
  키웠고 알리는 두 스탠스 모두 앞발 먼저, 뒷발이 따라오며 정점에서 수평으로 만듭니다.
  버전 10에서 일시정지 중 HS·TS 설명은 삭제했고 주행 중 힐·토 표시는 유지합니다.
- 버전 8, 9, 10 비로그인 HTTP 200 및 배포 본문 일치를 확인했습니다. 버전 10 테스트 164개 통과.
  내장 브라우저 모바일 가로·세로 크기로 이름, 메뉴, 강변, 기본·보트·측면 카메라와 ‘준비!’를
  확인했습니다. ROLL → BLIND만으로 HS 1,165점 착지를 확인했습니다.
  실제 휴대폰 멀티터치, 발열과 프레임은 미확인입니다.
- 버전 7과 같은 3초 우측 유지 후 해제에서 ROLL → BLIND 유무에 따른 이륙 전 경로 차이가
  최대 1.84m에서 0m가 됐습니다. 손을 놓고 이륙까지 0.80초에서 1.27초로 길어졌습니다.
  다음은 방향과 기술 독립, 짧은 입력, 웨이크 통과를 보존하며 이 지연을 줄이는 작업입니다.

## 2026-12-24 18:35 KST · 조작 보조와 연습 공개

- 요청대로 조작을 간소화한 버전 6(`0175e68`)을 먼저 공개하고 후속 개발과
  피드백을 반영한 **버전 7**(`0a5e84cb029da0e8c8d36e34d553847f15fb74d8`)을
  같은 공개 주소에 배포했습니다. 배포 `appgdep_6b2ce73f2be48191a649d1301fb156b9`
  성공, 비로그인 HTTP 200, 게임 본문·스크립트가 로컬 검증본과 일치했습니다.
  게임 전용 Git에 저장했고 ASJ 앱 빌드와 영상 분석 배포는 하지 않았습니다.
- **왼손은 방향 유지와 해제, 오른손은 누른 순서**입니다. 정확한 팝 시점이나
  긴 누르기를 요구하지 않습니다. 짧게 JUMP를 누르고 턴 중에도 연속 입력할 수 있습니다.
  바깥으로 미는 중에 JUMP를 먼저 누르면 그대로 밖으로 뜹니다. 충분히 나가서
  ‘놓으면 투웨이크’가 표시되면 손을 놓거나 안쪽으로 돌린 뒤 JUMP 한 번으로
  진입·팝·반대편 착지가 연결됩니다. 손을 놓는 것만으로 뛰지 않습니다.
  중앙 평수에서는 낮은 알리, 안에서 밖으로는 짧은 원웨이크, 넓은 컷에서
  돌아올 때는 높은 투웨이크입니다. 이륙과 기술 입력 시 횡속도를 유지합니다.
  착수 직전의 추가 입력은 다음 점프로 넘길 수 있습니다.
- 자동 복합 기술 12개에 버튼 순서를 표시하고 ‘따라 타기’에서 다음 키를 기다립니다.
  수동 점수와 시간을 보존합니다. HS에서 KGB는 ROLL → BLIND → SPIN,
  백 모브는 ROLL → SPIN → SPIN입니다. 힐·토 표시, 하중과 착지 충격에 따른 자세,
  착지 구간, 물보라를 개선했습니다. 모바일에서는 화면 픽셀 수와 반사 갱신 빈도를 조절합니다.
  동작과 연습 방식은 [선수 인터뷰](https://www.heydaywakeboats.com/hangout-zone/wakeboarding-tips.html)와
  [WakeTips](https://www.wake.sg/waketips/)도 참고했습니다.
- 테스트 137개 통과. 복합 기술 12개 × 스탠스 2개 × 진입 위치 3개 × 입력 속도 4개를
  검증했습니다. 별도 시뮬레이션에서 조작 3,150개 중 투웨이크 1,416개가 반대편에 착지했습니다.
  844×390 브라우저에서 HS ROLL TO BLIND 1,165점, 320×568에서 반대편 단독 점프
  395점과 리플레이를 확인했습니다. 방향키와 화면 버튼을 사용했습니다.
  다음 확인은 실제 휴대폰에서 두 손 터치 조합과 렌더링 속도, 양쪽 턴과 점프 체감입니다.

## 2026-12-24 18:02 KST · 1차 시연 기준점

- 이후 개선과 분리해 보존할 공개 기준은 Sites 버전 **5**, Git `38fa07a`입니다.
  Sites 저장 버전의 소스와 로컬 HEAD가 일치하고 작업 폴더는 깨끗합니다.
  버전 ID는 `appgprj_6b2cd2df79fc8191b0b1c82b131e18e5~appgver_a4252403771881919bc047173138a4ae`입니다.
  배포 `appgdep_6b2cdf4624388191a00dc844090fa4ef` 성공, 공개 주소에서 로그인 없이 게임 본문 일치,
  테스트 86개 통과를 재확인했습니다. 이 기준점을 위해 같은 내용으로 재배포하지 않았습니다.
- 회귀 비교는 크로우 모브와 텐트럼 투 블라인드의 슬라럼 1배속 → 팝부터 0.5배속,
  뒤로 탐색, 수동 복귀 시 점수·시간 보존, 늦은 롤 낙수 후 재시작 순으로 합니다.
  이전 버전을 확인할 때는 Sites의 해당 저장 버전을 사용합니다. 이후 소스나 공개판을 임의로 되돌리지 않습니다.
- 다음 개발은 사용자가 제공한 [한국 대회](https://www.youtube.com/watch?v=Z37jTTPVIJ8)와
  [국제 대회](https://www.youtube.com/watch?v=YXXwGZxmmFk) 및 추가 자료에서
  실제 라이딩과 현재 동작·화면의 차이를 비교해 우선순위를 정합니다.
  영상 URL의 시작 시간에 국한하지 않습니다. 이 기준점에는 후속 구현이 포함되지 않습니다.

## 2026-12-24 공개 및 시연

- 공개 버전 5, Git `38fa07a3184c0e7c7625d176ad16e4afe749682c`.
  Sites 소스 도구에서 개인 이름과 `no-reply@localhost`를 작업별로 지정했습니다.
  기존 사이트의 공개 대상과 주소를 유지했습니다. 비로그인 HTTP 200과 공개 게임 본문이 로컬 산출물과 일치했습니다.
- Three.js와 120Hz 시뮬레이션으로 수동 조작, 90초 도전, 인디 본, 글라이드, 블라인드,
  기술·스타일·계열 점수, 낙수, 리플레이, 세 시점, 줌, 전체화면과 집중 모드를 구현했습니다.
  게임의 자체 판정이며 실제 선수 영상의 분석 결과나 공식 대회 채점으로 해석하지 않습니다.
- 자동 복합 기술 12개는 보트 중앙에서 출발해 약 8.4m까지 슬라럼으로 나간 뒤
  턴, 재진입, 팝, 공중 기술, 착지까지 수동과 같은 물리 계산으로 진행합니다.
  원래 시간과 점수를 보존합니다. 재생 구간은 슬라럼 → 진입 → 팝 → 정점 → 착지입니다.
- 자동 기술은 슬라럼과 재진입까지 1배속, 첫 공중 프레임인 팝부터 착지 후까지 0.5배속입니다.
  재생 속도 변경은 해당 구간에만 적용하며 수동 리플레이 속도와 분리합니다.
  모바일 가로 크기 브라우저에서 크로우 모브의 자동 전환·되감기와 텐트럼 투 블라인드의 초기화를 확인했습니다.
- 테스트 86개 통과. 12종의 연속 궤적과 착지, 로프·손·바인딩 위치를 검사했습니다.
  브라우저에서 모바일 가로·세로 화면과 수동 복귀를 확인했습니다. 초기 공개판에서
  인디 본 365점 후 늦은 롤로 낙수할 때 1/2 착지와 365점 유지, 새로고침 초기화를 확인했습니다.
- 다음 확인은 실기기 Safari와 Android에서 양손 터치, 프레임 유지, 전체화면과 회전입니다.
  웹은 게임 폴더의 `npm test`, `npm run build`, `npm start`로 재현합니다.
  전용 미리보기는 `http://127.0.0.1:8717/`입니다. 재개 시 Sites 최신 소스와 버전을 대조합니다.
  앱 연동은 [ASJ 개인 기록](action-sports-journal-app.md)을 확인합니다.
  웹 작업 중에는 ASJ 파일을 덮어쓰는 `--asj`를 사용하지 않습니다.
