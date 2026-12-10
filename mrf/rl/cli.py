"""CLI for offline RL training (tabular Q-learning and DQN)."""

from __future__ import annotations

import argparse
import sys

from mrf.rl.config import load_training_config
from mrf.rl.dqn_trainer import train_dqn
from mrf.rl.trainer import train


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mrf-train", description="MRF offline RL trainer")
    parser.add_argument("config", help="Path to training YAML")
    parser.add_argument(
        "--log-every",
        type=int,
        default=0,
        help="Log a diagnostic episode every N training episodes (0 = disabled)",
    )
    args = parser.parse_args(argv)

    config = load_training_config(args.config)
    if config.learner == "dqn":
        result = train_dqn(config, log_every=args.log_every)
        print(result.training_id, result.checkpoint_path)
        print(
            f"episodes={result.episodes} buffer={result.buffer_size} "
            f"final_loss={result.final_loss}"
        )
    else:
        result = train(config, log_every=args.log_every)
        print(result.training_id, result.checkpoint_path)
        print(f"episodes={result.episodes} states={result.state_count} entries={result.entry_count}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
