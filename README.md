<a href="https://choiym84.github.io/#hwabun"><img align="right" width="38%" src="./stream.svg" alt="화분의 수집 API에서 받은 로그를 Kafka로 보내고 추천과 판매자 통계가 나눠 읽는 과정"></a>

# 최열음

Java와 Spring Boot로 백엔드를 개발합니다.

쇼핑몰에서 클릭 한 건이 추천과 판매자 통계에 어떻게 쓰이는지 다뤘습니다. 요즘은 모의투자를 만들면서 같은 주문이 두 번 들어와도 잔고가 한 번만 줄어드는지 확인하고 있습니다.

**[웹 포트폴리오](https://choiym84.github.io/)** &nbsp; · &nbsp; **[주문 실험](https://choiym84.github.io/#lab)** &nbsp; · &nbsp; **[배포 기록](https://choiym84.github.io/#deploy)**

<br clear="all">

## 프로젝트에서 고민한 것들

| 프로젝트 | 질문 | 맡은 일 |
| --- | --- | --- |
| [화분](https://choiym84.github.io/#hwabun) | 클릭 세 건 중 두 건이 잘못됐다면 전부 다시 보내야 할까? | 로그 수집기, 주문·결제, 판매자 지표 API, Jenkins 배포 |
| [방방봐](https://choiym84.github.io/#bangbangbwa) | 같은 얼룩을 계속 비추면 사진을 몇 장 남겨야 할까? | 하자 탐지 모델 학습과 배포, [사진과 좌표 저장](https://github.com/choiym84/bangbangbwa/blob/main/backend/src/main/java/com/backend/bangbangbwa/domain/detection/DetectionService.java), 점검 PDF |
| [Watch Clone](https://choiym84.github.io/#watchclone) | 주먹을 쥔 손목을 돌렸을 때 왜 브이로 인식했을까? | 음향 분석, 영상 검수 도구, 로봇손 제어 |

## 지금 실험하는 것

한 주에 35,000원인 주식을 두 주씩 사는 주문이 동시에 들어왔습니다. 잔고는 10만 원입니다. 주문 번호가 같을 때와 다를 때, 잔고는 똑같이 3만 원 남지만 **두 번째 요청에 돌려줄 답은 다릅니다.**

[가상 거래 재생](https://choiym84.github.io/#lab) · [Python과 SQLite 실험 코드](https://github.com/choiym84/choiym84.github.io/blob/main/scripts/orders.py) · [동시 요청과 롤백 테스트](https://github.com/choiym84/choiym84.github.io/blob/main/tests/test_orders.py)

사이트를 배포할 때마다 GitHub Actions에서 더미 요청 1,000건을 처리하고 잔고와 체결 기록을 대조합니다.

[![포트폴리오 테스트와 배포](https://github.com/choiym84/choiym84.github.io/actions/workflows/pages.yml/badge.svg?branch=main)](https://github.com/choiym84/choiym84.github.io/actions/workflows/pages.yml)
