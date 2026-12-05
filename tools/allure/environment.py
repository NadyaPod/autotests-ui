import platform
import sys

from config import settings


def create_allure_environment_file() -> None:
    env_data = [f"{key}={value}" for key, value in settings.model_dump(exclude={"test_user"}).items()]

    system_data = [
        f"os_info={platform.system()}, {platform.release()}",
        f"python_version={sys.version}",
    ]

    properties = "\n".join(env_data + system_data)

    environment_file = settings.allure_results_dir / "environment.properties"

    with environment_file.open("w", encoding="utf-8") as file:
        file.write(properties)
