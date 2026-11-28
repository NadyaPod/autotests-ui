from config import settings
import platform
import sys


def create_allure_environment_file():
    env_data = [f"{key}={value}" for key, value in settings.model_dump().items()]

    system_data = [
        f"os_info={platform.system()}, {platform.release()}",
        f"python_version={sys.version}",
    ]

    properties = '\n'.join(env_data + system_data)

    with open(settings.allure_results_dir.joinpath("environment.properties"), "w+") as file:
        file.write(properties)
