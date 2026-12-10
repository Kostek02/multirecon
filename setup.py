from setuptools import find_packages, setup

setup(
    name="multirecon",
    version="1.0.0",
    description="Multi-Recon Framework - reconnaissance strategy evaluation",
    packages=find_packages(exclude=["tests", "prototype", "prototype.*"]),
    python_requires=">=3.10",
    install_requires=[
        "pyyaml>=6.0",
        "numpy>=1.24",
        "scipy>=1.11",
    ],
    extras_require={
        "dev": ["pytest>=8.0"],
        "rl": ["gymnasium>=0.29"],
        "torch": ["torch>=2.0"],
        "plots": ["matplotlib>=3.8"],
    },
    entry_points={
        "console_scripts": [
            "multirecon=mrf.console.cli:main",
            "mrf-reset=mrf.scenario.cli:main",
            "mrf-run=mrf.experiment.cli:main",
            "mrf-train=mrf.rl.cli:main",
            "mrf-analyse=mrf.analysis.cli:main",
            "mrf-benchmark=mrf.benchmark.cli:main",
            # Preferred mrf-* names
            "mrf-export=mrf.evaluation.export_cli:main",
            "mrf-figures=mrf.evaluation.plots_cli:main",
            "mrf-repro=mrf.report.repro_cli:main",
            "mrf-report=mrf.report.experiment_cli:main",
            "mrf-episode-diagnostics=mrf.evaluation.diagnostics_cli:main",
            "mrf-describe-episode=mrf.experiment.describe_episode_cli:main",
            "mrf-describe-experiment=mrf.experiment.describe_experiment_cli:main",
            "mrf-describe-scenario=mrf.report.scenario_cli:main",
            "mrf-describe-oracle=mrf.benchmark.describe_oracle_cli:main",
            "mrf-describe-strategy=mrf.report.strategy_cli:main",
            "mrf-describe-heuristic-trace=mrf.experiment.describe_heuristic_trace_cli:main",
            "mrf-describe-training=mrf.rl.describe_training_cli:main",
            "mrf-describe-results=mrf.report.describe_results_cli:main",
        ],
    },
)
