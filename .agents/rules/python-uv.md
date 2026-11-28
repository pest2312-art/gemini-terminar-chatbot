---
trigger: model_decision
description: "Python 환경 구성, 가상환경 생성, 패키지 설치(pip/poetry 대체), 스크립트 실행 등 Python 관련 작업 시 적용"
---

# Python 실행 및 패키지 관리 지침

- **Python 및 패키지 관리에는 반드시 `uv`만 사용한다.**
  - `pip`, `poetry`, `conda`, `virtualenv` 등 다른 도구를 직접 사용하지 않는다.
- **가상환경 생성**: `uv venv --python 3.12`를 사용한다.
- **패키지 설치 및 관리**: `uv add <package>` 또는 `uv pip install`을 사용한다.
- **스크립트 및 도구 실행**: 시스템 `python`을 직접 실행하지 않고 항상 `uv run`(`uv run python <file>`, `uv run <tool>`)을 통해 실행한다.
