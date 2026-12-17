import configparser
import os

CONFIG_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config", "config.ini")


def get_config(section, key):
    config = configparser.ConfigParser()
    config.read(CONFIG_PATH)
    return config.get(section, key)