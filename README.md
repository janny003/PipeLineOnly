# PipeLineOnly

JAN 정비 분석을 agent review/interview 없이 순수 파이프라인 방식으로 실행하는 MFC GUI 프로젝트입니다.

## 유지한 GUI 틀

- 기존 MFC dialog 기반 UI 유지
- command/context/transcript/send/start/stop/log-load 흐름 유지
- child process stdout/stderr pipe 표시 유지
- 상태 패널과 진행 ListView 유지

## Pipeline Only 실행 흐름

1. GUI Start 버튼이 `tools/pipeline_only_runner.py`를 child process로 실행합니다.
2. runner가 `tools/generate_maintenance_report.py`를 호출합니다.
3. 시험 로그를 읽어 baseline 이상탐지/원인분류/위험도/고장배제 권고를 생성합니다.
4. Word 보고서와 JSON 보고서를 `out/` 아래에 저장합니다.
5. Ouroboros review, 인터뷰 질문, 최종확정 gate는 Pipeline Only 경로에서 실행하지 않습니다.

## 기본 GUI command

```text
"C:\Users\yjs\AppData\Local\hermes\hermes-agent\venv\Scripts\python.exe" "C:\Users\yjs\Desktop\JAN\PipeLineOnly\tools\pipeline_only_runner.py" --python "C:\Users\yjs\AppData\Local\hermes\hermes-agent\venv\Scripts\python.exe" --project-root "C:\Users\yjs\Desktop\JAN\PipeLineOnly" --log-root "C:\Users\yjs\Desktop\JAN\LOG" --out-doc "C:\Users\yjs\Desktop\JAN\PipeLineOnly\out\JAN_pipeline_only_report_ui.docx" --out-json "C:\Users\yjs\Desktop\JAN\PipeLineOnly\out\JAN_pipeline_only_report_ui.json"
```

## 직접 실행

```bat
C:\Users\yjs\AppData\Local\hermes\hermes-agent\venv\Scripts\python.exe C:\Users\yjs\Desktop\JAN\PipeLineOnly\tools\pipeline_only_runner.py --project-root C:\Users\yjs\Desktop\JAN\PipeLineOnly --log-root C:\Users\yjs\Desktop\JAN\LOG --out-doc C:\Users\yjs\Desktop\JAN\PipeLineOnly\out\JAN_pipeline_only_report_ui.docx --out-json C:\Users\yjs\Desktop\JAN\PipeLineOnly\out\JAN_pipeline_only_report_ui.json
```

## 검증

```bat
python -m pytest tests/test_pipeline_only_runner.py tests/test_gui_agent_status_static.py -q
```

빌드 검증은 Visual Studio Build Tools/MSBuild가 있는 환경에서 `OrobrosTest.vcxproj` Debug x64 기준으로 수행합니다.
