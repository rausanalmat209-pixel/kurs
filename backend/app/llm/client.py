import json
from typing import Any, Protocol, runtime_checkable
import httpx
from app.core.config import settings


class LLMError(Exception):
    """LLM клиентінің базалық қатесі."""
    pass


@runtime_checkable
class LLMClient(Protocol):
    """LLM клиентінің протоколы."""

    async def generate_json(
        self,
        prompt: str,
        schema: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        ...

    async def status(self) -> str:
        ...


class OllamaClient:
    """Жергілікті Ollama клиенті."""

    def __init__(
        self,
        base_url: str | None = None,
        model: str | None = None,
        timeout_seconds: float | None = None,
    ) -> None:
        self.base_url = (base_url or settings.llm_base_url).rstrip("/")
        self.model = model or settings.llm_model
        self.timeout_seconds = timeout_seconds or settings.llm_timeout_seconds

    async def generate_json(
        self,
        prompt: str,
        schema: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        url = f"{self.base_url}/api/chat"
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "stream": False,
            "options": {"temperature": 0.2},
        }
        if schema:
            payload["format"] = schema

        try:
            async with httpx.AsyncClient(timeout=self.timeout_seconds) as client:
                response = await client.post(url, json=payload)
                response.raise_for_status()
                data = response.json()
        except httpx.HTTPError as exc:
            raise LLMError(f"Ollama HTTP қатесі: {exc}") from exc
        except Exception as exc:
            raise LLMError(f"Ollama сұраныс қатесі: {exc}") from exc

        content = data.get("message", {}).get("content", "")
        try:
            return json.loads(content)
        except (json.JSONDecodeError, TypeError) as exc:
            raise LLMError(f"LLM жауабын JSON ретінде оқу мүмкін болмады: {content}") from exc

    async def status(self) -> str:
        """Ollama күйін тексеру: up | model-missing | down."""
        url = f"{self.base_url}/api/tags"
        try:
            async with httpx.AsyncClient(timeout=min(self.timeout_seconds, 5.0)) as client:
                response = await client.get(url)
                if response.status_code != 200:
                    return "down"
                data = response.json()
        except httpx.HTTPError:
            return "down"
        except Exception:
            return "down"

        models = data.get("models", [])
        model_names = [m.get("name", "") for m in models]
        target = self.model.lower()
        has_model = any(
            target == name.lower() or name.lower().startswith(f"{target}:")
            for name in model_names
        )
        return "up" if has_model else "model-missing"


class FakeLLMClient:
    """Сынаққа арналған жалған (Fake) LLM клиенті."""

    def __init__(self) -> None:
        self.mock_response: dict[str, Any] = {
            "result": "success",
            "message": "Fake LLM response",
        }

    async def generate_json(
        self,
        prompt: str,
        schema: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self.mock_response

    async def status(self) -> str:
        return "up"


_client_instance: LLMClient | None = None


def get_llm_client() -> LLMClient:
    """Параметрлерге байланысты LLM клиентін қайтаратын фабрика."""
    global _client_instance
    if _client_instance is not None:
        return _client_instance

    provider = (settings.llm_provider or "").lower()
    if provider == "ollama":
        _client_instance = OllamaClient()
    else:
        _client_instance = FakeLLMClient()
    return _client_instance
