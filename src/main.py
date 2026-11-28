import sys
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.live import Live
from rich.markdown import Markdown

# 프로젝트 루트를 sys.path에 추가하여 src 모듈 직접 실행 지원
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.chatbot import TerminalChatbot
from src.config import GEMINI_API_KEY, GEMINI_MODEL

console = Console()


def print_banner():
    banner_text = (
        f"[bold cyan]Gemini CLI 챗봇[/bold cyan] ([green]{GEMINI_MODEL}[/green])\n"
        "[dim]* 메모리(히스토리) 기능 없이 매 턴 독립적인 1회성 Q&A로 동작합니다.[/dim]\n"
        "[yellow]종료하려면 'exit', 'quit' 또는 Ctrl+C를 입력하세요.[/yellow]"
    )
    console.print(Panel(banner_text, title="🤖 AI Assistant", expand=False))


def check_api_key() -> bool:
    if not GEMINI_API_KEY or GEMINI_API_KEY == "your_gemini_api_key_here":
        console.print(
            Panel.fit(
                "[bold red]오류: GEMINI_API_KEY가 설정되지 않았습니다![/bold red]\n\n"
                "1. [link=https://aistudio.google.com/apikey]Google AI Studio[/link]에서 무료 API 키를 발급받으세요.\n"
                "2. 프로젝트 폴더의 [bold yellow].env[/bold yellow] 파일에 키를 입력하세요:\n"
                "   [cyan]GEMINI_API_KEY=AIzaSy...[/cyan]\n\n"
                "설정 후 다시 실행해주세요.",
                title="API 키 필요",
                border_style="red",
            )
        )
        return False
    return True


def main():
    print_banner()

    if not check_api_key():
        return

    try:
        bot = TerminalChatbot()
    except Exception as e:
        console.print(f"[bold red]챗봇 초기화 실패:[/bold red] {e}")
        return

    while True:
        try:
            console.print()
            user_input = console.input("[bold green]사용자>[/bold green] ").strip()

            if not user_input:
                continue

            if user_input.lower() in ("exit", "quit", ":q"):
                console.print("\n[cyan]챗봇을 종료합니다. 좋은 하루 되세요![/cyan]")
                break

            console.print("[bold magenta]Gemini>[/bold magenta] ", end="")

            accumulated_text = ""
            with Live(console=console, refresh_per_second=15, vertical_overflow="visible") as live:
                for chunk in bot.ask_stream(user_input):
                    accumulated_text += chunk
                    live.update(Markdown(accumulated_text))

            if not accumulated_text:
                console.print("[dim](응답 내용이 비어있습니다.)[/dim]")

        except KeyboardInterrupt:
            console.print("\n\n[yellow]대화가 사용자에 의해 중단되었습니다. 종료합니다.[/yellow]")
            break
        except Exception as e:
            console.print(f"\n[bold red]오류 발생:[/bold red] {e}")


if __name__ == "__main__":
    main()
