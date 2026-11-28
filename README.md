# Gemini CLI Chatbot

Google GenAI의 최신 Interactions API와 `gemini-3.1-flash-lite` 무료 모델을 사용하는 터미널 챗봇입니다.  
**메모리(히스토리) 기능 없이** 매 턴 독립적인 1회성 Q&A로 빠르고 가볍게 동작합니다.

---

## 실행 방법

### 1. API 키 설정
`.env` 파일에 발급받은 Gemini API 키를 입력합니다.
```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.1-flash-lite
```

### 2. 실행
```powershell
uv run python src/main.py
```

### 3. 종료
대화창에서 `exit`, `quit`을 입력하거나 `Ctrl+C`를 누릅니다.
