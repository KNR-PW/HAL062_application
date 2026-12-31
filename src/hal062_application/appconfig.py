import json
import os
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class AppConfig:
    rover_ip: str = "192.168.2.69"
    rover_port: int = 8888
    use_legacy_can_format: bool = False
    use_only_tcp: bool = True

    @classmethod
    def load(cls) -> AppConfig:
        path = Path("config.json")
        if not path.exists():
            return cls()

        data = json.loads(path.read_text(encoding="utf-8"))
        defaults = cls()

        # Merge loaded values onto defaults so partial or older files still work
        return cls(
            rover_ip=data.get("rover_ip", defaults.rover_ip),
            rover_port=data.get("rover_port", defaults.rover_port),
            use_legacy_can_format=data.get(
                "use_legacy_can_format", defaults.use_legacy_can_format
            ),
            use_only_tcp=data.get("use_tcp", defaults.use_only_tcp),
        )

    def save(self) -> None:
        path = Path("config.json")
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(asdict(self), indent=2)

        # Write to a temp file first, then atomically replace the target file
        fd, tmp_path = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write(payload + "\n")
            os.replace(tmp_path, path)
        except Exception:
            Path(tmp_path).unlink(missing_ok=True)
            raise


settings = AppConfig.load()
settings.save()
