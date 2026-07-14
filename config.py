import json
from pathlib import Path
from dataclasses import dataclass

@dataclass
class Config:
    bot_token: str
    admin_chat_id: int
    backend_api_url: str
    notifier_api_url: str
    default_branch_id: str
    services: list[dict]

    @classmethod
    def load(cls, path: str = "config.json") -> "Config":
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        telegram = data["telegram"]
        return cls(
            bot_token=telegram["bot_token"],
            admin_chat_id=int(telegram["admin_chat_id"]),
            backend_api_url=data.get("backend_api_url", "http://localhost:8080/api"),
            notifier_api_url=data.get("notifier_api_url", "http://localhost:8081/api/notify"),
            default_branch_id=data.get("default_branch_id", "00000000-0000-0000-0000-000000000001"),
            services=data.get("services", [])
        )

# Глобальный экземпляр конфигурации
cfg = Config.load()