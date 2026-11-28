from typing import Iterator
from google import genai
from src.config import GEMINI_API_KEY, GEMINI_MODEL


class TerminalChatbot:
    """메모리(히스토리) 없이 매번 독립적인 질문-답변을 수행하는 Stateless 챗봇"""

    def __init__(self, api_key: str | None = None, model: str | None = None):
        self.api_key = api_key or GEMINI_API_KEY
        self.model = model or GEMINI_MODEL

        if not self.api_key:
            raise ValueError(
                "GEMINI_API_KEY가 설정되어 있지 않습니다. .env 파일에 키를 입력하거나 환경변수로 등록해주세요."
            )

        # google-genai Client 초기화
        self.client = genai.Client(api_key=self.api_key)

    def ask_stream(self, prompt: str) -> Iterator[str]:
        """
        Interactions API를 사용하여 단일 턴 스트리밍 응답을 생성합니다.
        (previous_interaction_id나 대화 히스토리를 전달하지 않아 이전 대화가 기억되지 않습니다.)
        """
        response_stream = self.client.interactions.create(
            model=self.model,
            input=prompt,
            stream=True,
        )

        for event in response_stream:
            # step.delta 이벤트 중 텍스트 파트 추출
            step_delta = getattr(event, "delta", None)
            if step_delta and getattr(step_delta, "type", "") == "text":
                text = getattr(step_delta, "text", "")
                if text:
                    yield text
            elif hasattr(event, "output_text") and event.output_text:
                yield event.output_text
