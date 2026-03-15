from pathlib import Path

from game.application.game_session import GameSession
from game.domain.model.enums import GameMode, Role
from game.infrastructure.json_event_repository import JsonEventRepository
from game.infrastructure.llm_client import LLMConfig, LocalAIPlayer
from game.presentation.rich_presenter import RichPresenter

DATA_DIR = Path(__file__).parent / "data" / "events"


def _test_connection(config: LLMConfig) -> tuple[bool, str]:
    """Send a trivial prompt to verify the LLM is reachable."""
    try:
        import json
        import urllib.request

        if config.backend == "ollama":
            payload = json.dumps({
                "model": config.model,
                "messages": [{"role": "user", "content": "hi"}],
                "stream": False,
                "options": {"num_predict": 1},
            }).encode()
        else:
            payload = json.dumps({
                "model": config.model,
                "messages": [{"role": "user", "content": "hi"}],
                "max_tokens": 1,
            }).encode()

        req = urllib.request.Request(
            config.url,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            resp.read()
        return True, ""
    except Exception as exc:
        return False, str(exc)


def main() -> None:
    presenter = RichPresenter()
    lang = presenter.show_language_selector()
    repository = JsonEventRepository(DATA_DIR, lang=lang)

    presenter.show_title_screen()
    presenter.show_intro()
    mode, solo_role = presenter.show_main_menu()

    ai_player = None
    ai_role: Role | None = None

    if mode == GameMode.AI_LOCAL and solo_role is not None:
        # solo_role = the role the HUMAN plays, AI plays the opposite
        ai_role = Role.GOVERNMENT if solo_role == Role.CEO else Role.CEO
        backend, model = presenter.show_ai_setup()
        config = LLMConfig(backend=backend, model=model)

        ok, error = _test_connection(config)
        proceed = presenter.show_ai_connection_result(ok, error)
        if not proceed:
            return

        ai_player = LocalAIPlayer(config)

    session = GameSession(repository, presenter, ai_player, ai_role)
    session.run(mode=mode, solo_role=solo_role)


if __name__ == "__main__":
    main()
