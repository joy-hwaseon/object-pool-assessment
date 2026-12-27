# 오브젝트 풀 재사용 평가 재현 자료

다음 논문의 실행 결과를 재현하기 위한 코드와 수업 자료입니다.

> 최화선, 「생성형 AI 활용 과제 후 코드 이해·수정·검증 능력을 평가하는 방법: 게임 투사체 오브젝트 풀 사례」, 한국컴퓨터정보학회 동계학술대회 논문집, 2027.

생성형 AI 활용을 허용한 첫 과제 뒤에, 같은 평가용 코드를 AI 없이 수정하는 후속 평가를 설계한 사례입니다. 이 저장소에는 평가용 코드, 교수자가 작성한 두 수정본, 필수 테스트 7개, 학생용 안내문이 들어 있습니다.

## 구성

| 파일 | 내용 |
| --- | --- |
| `baseline.py` | 후속 평가의 평가용 코드. 첫 과제 요구사항을 충족한 교수자 구현이며, 요청 피해량을 인자로 받지만 사용하지 않는다. |
| `examples.py` | 교수자가 작성한 수정본 A(결함 있음)와 수정본 B(요구사항 충족) |
| `verify.py` | 필수 테스트 7개와 두 발사 추적 기능 |
| `materials/instructions.md` | 첫 과제와 후속 평가의 학생용 안내문 |
| `materials/task1/` | 첫 과제용 코드(`_prepare`의 본문이 비어 있음)와 `verify.py` |

## 실행 환경

- Python 3.10 이상
- 외부 패키지나 게임 엔진은 필요하지 않습니다.
- 논문의 결과는 Python 3.12.14에서 확인했습니다.

## 결과 재현

저장소의 최상위 폴더에서 다음 명령을 실행합니다.

```bash
python verify.py <대상> <모드>
```

- `<대상>`: `baseline`(평가용 코드), `a`(수정본 A), `b`(수정본 B)
- `<모드>`
  - `trace`: 일반 발사에서 피해량 40을 요청해 적중시키고 반환한 뒤, 스크립트 발사에서 요청 피해량을 생략해 같은 투사체를 다시 꺼냈을 때의 결과를 출력합니다.
  - `variant`: 필수 테스트 7개(논문의 표 2)를 실행합니다.
  - `original`: 첫 과제의 기존 동작 테스트 1개를 실행합니다.

### 기대 결과

```text
$ python verify.py baseline trace
first_damage=10 second_damage=10 same_object=True lifetime=3 hit=False
$ python verify.py a trace
first_damage=40 second_damage=40 same_object=True lifetime=3 hit=False
$ python verify.py b trace
first_damage=40 second_damage=10 same_object=True lifetime=3 hit=False
```

| 대상 | 필수 테스트(`variant`) | 통과한 테스트 |
| --- | --- | --- |
| 평가용 코드(`baseline`) | 2/7 | T1, T6 |
| 수정본 A(`a`) | 3/7 | T1, T2, T6 |
| 수정본 B(`b`) | 7/7 | 전체 |

## 필수 테스트

| ID | `verify.py` 함수(접두사 `test_` 생략) | 입력과 기대 결과 |
| --- | --- | --- |
| T1 | `reuse_with_original_defaults` | 일반 기본값 → 스크립트 기본값 (10 → 10) |
| T2 | `first_normal_override` | 일반 요청값 40 (40) |
| T3 | `normal_to_scripted_default` | 일반 요청값 40 → 스크립트 요청값 생략 (40 → 10) |
| T4 | `scripted_to_normal_default` | 스크립트 요청값 25 → 일반 요청값 생략 (25 → 10) |
| T5 | `repeated_overrides` | 일반 40 → 스크립트 25 → 일반 35 (40 → 25 → 35) |
| T6 | `default_twice` | 두 경로 모두 요청값 생략 (10 → 10) |
| T7 | `zero_override_and_configured_default` | 풀 기본값 17, 일반 요청값 0 → 스크립트 요청값 생략 (0 → 17) |

T2~T7은 꺼낸 직후의 상태(수명 3, 미적중, 활성)와 반환 직후의 비활성 상태도 함께 검사합니다. T7은 요청 피해량 0을 거짓으로 처리해 무시하는 결함도 검출합니다.

## 수업 자료로 사용할 때

- 학생용 안내문은 `materials/instructions.md`에 있습니다.
- 후속 평가에서는 평가용 코드를 먼저 출력물이나 PDF로 보여 주고 예측을 받습니다. 코드 파일과 `verify.py`는 예측을 제출한 뒤에 줍니다.
- `examples.py`에는 정답에 해당하는 수정본 B가 들어 있으므로 학생에게 배포하지 않습니다.
- 이 저장소는 공개되어 있으므로, 실제 수업에서는 피해량 값이나 함수 이름을 바꾼 변형 과제를 사용하기를 권합니다.

## 라이선스

MIT License. 자세한 내용은 `LICENSE`를 참고하세요.

---

## Summary (English)

Reproduction materials for a Korean conference paper on assessing code comprehension, modification, and verification after an AI-permitted task. `baseline.py` is the assessment code, `examples.py` holds two instructor-written patches (A: defective, B: correct), and `verify.py` runs the seven required tests (`variant`) or a two-shot trace (`trace`). Run `python verify.py b variant` with Python 3.10 or later; no external packages are needed.
