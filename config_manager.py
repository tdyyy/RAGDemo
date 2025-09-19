from pathlib import Path

import yaml
from flatten_dict import flatten

class Config:
    def __init__(self, yaml_path):
        self._load_config(yaml_path)

    def _load_config(self, yaml_path):
        with open(yaml_path, 'r') as f:
            config_dict = yaml.safe_load(f)
            self._data = flatten(config_dict, reducer='dot')

    def get(self,name):
        return self._data[name]
    def __getitem__(self,name):
        return self._data[name]

# 在模块加载时，立即加载配置
# 这个变量将对所有导入本模块的地方可见
# 并且只会被初始化一次
_config_path = Path(__file__).parent / "config.yml"
CONFIG = Config(_config_path)