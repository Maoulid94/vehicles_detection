import tomllib

class ConfigLoader:
    @staticmethod
    def load_config(config_path="pyproject.toml"):
        with open(config_path, "rb") as f:
            return tomllib.load(f)