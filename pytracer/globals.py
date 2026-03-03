from pytracer import ConfigBuilder

config_builder = ConfigBuilder()

def set_config_builder(b: ConfigBuilder):
    global config_builder
    config_builder = b
