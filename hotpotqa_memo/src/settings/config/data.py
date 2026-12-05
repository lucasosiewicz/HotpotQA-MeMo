from dataclasses import dataclass
from pathlib import Path

from yaml import safe_load, YAMLError


@dataclass(frozen=True, slots=True)
class DatasetConfig:
    name: str
    configuration: str
    cache_dir: Path
    processed_dir: Path
    splits: list[str, ...]


def get_dataset_config(path: str) -> DatasetConfig:
    with open(path) as config:
        try: 
            config = safe_load(config)["dataset"]
            print(config)
            return DatasetConfig(
                name=config['name'],
                configuration=config['configuration'],
                cache_dir=Path(config['cache_dir']),
                processed_dir=Path(config['processed_dir']),
                splits=tuple(config['splits'])
            )
        except YAMLError as e:
            raise ValueError(f"Invalid dataset config file: {path}") from e
