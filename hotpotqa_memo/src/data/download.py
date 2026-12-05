from datasets import load_dataset

from hotpotqa_memo.src.settings import get_dataset_config
from hotpotqa_memo.src.settings.paths import DATA_CONFIG_PATH



if __name__ == "__main__":
    config = get_dataset_config(DATA_CONFIG_PATH)
    dataset = load_dataset(
        path=config.name, 
        name=config.configuration,
        split=config.splits,
        cache_dir=config.cache_dir,
    )

