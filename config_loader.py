import yaml


def load_service_config(config_text):
    return yaml.full_load(config_text)
