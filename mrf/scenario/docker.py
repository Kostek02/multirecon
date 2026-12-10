"""Docker Compose orchestration for MRF scenarios."""

from __future__ import annotations

import subprocess
import time
from dataclasses import dataclass

from mrf.scenario.schema import Scenario


@dataclass(frozen=True)
class DeployResult:
    success: bool
    duration_seconds: float
    containers: tuple[str, ...]
    error: str | None = None


@dataclass(frozen=True)
class HealthResult:
    healthy: bool
    running: tuple[str, ...]
    failures: tuple[str, ...]


class ScenarioDocker:
    """Manage Docker Compose lifecycle for a validated Scenario."""

    def __init__(
        self,
        scenario: Scenario,
        *,
        health_timeout_seconds: float = 90.0,
        health_poll_seconds: float = 2.0,
    ) -> None:
        self.scenario = scenario
        self.health_timeout_seconds = health_timeout_seconds
        self.health_poll_seconds = health_poll_seconds

    @property
    def _compose_file(self) -> str:
        return str(self.scenario.compose_file)

    @property
    def _compose_workdir(self) -> str:
        return str(self.scenario.compose_file.parent)

    def _run_compose(self, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
        cmd = ["docker", "compose", "-f", self._compose_file, *args]
        return subprocess.run(
            cmd,
            check=check,
            capture_output=True,
            text=True,
            cwd=self._compose_workdir,
        )

    def up(self, *, build: bool = True) -> DeployResult:
        """Start the scenario cyber range."""
        started = time.perf_counter()
        args = ["up", "-d"]
        if build:
            args.append("--build")

        try:
            self._run_compose(*args)
            health = self.wait_healthy()
            duration = time.perf_counter() - started
            if not health.healthy:
                return DeployResult(
                    success=False,
                    duration_seconds=duration,
                    containers=health.running,
                    error=f"health check failed: {', '.join(health.failures)}",
                )
            return DeployResult(
                success=True,
                duration_seconds=duration,
                containers=self.scenario.container_names,
            )
        except subprocess.CalledProcessError as exc:
            duration = time.perf_counter() - started
            detail = (exc.stderr or exc.stdout or str(exc)).strip()
            return DeployResult(
                success=False,
                duration_seconds=duration,
                containers=(),
                error=detail,
            )

    def down(self, *, remove_volumes: bool = False) -> None:
        """Stop and remove scenario containers."""
        args = ["down", "--remove-orphans"]
        if remove_volumes:
            args.append("-v")
        self._run_compose(*args)

    def reset(self, *, build: bool = True) -> DeployResult:
        """Tear down and redeploy the scenario."""
        self.down()
        return self.up(build=build)

    def container_running(self, container_name: str) -> bool:
        """Return True if the named container is running."""
        result = subprocess.run(
            [
                "docker",
                "inspect",
                "-f",
                "{{.State.Running}}",
                container_name,
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        return result.returncode == 0 and result.stdout.strip() == "true"

    def healthcheck(self) -> HealthResult:
        """Check all scenario containers from YAML are running."""
        running: list[str] = []
        failures: list[str] = []
        for name in self.scenario.container_names:
            if self.container_running(name):
                running.append(name)
            else:
                failures.append(name)
        return HealthResult(
            healthy=not failures,
            running=tuple(running),
            failures=tuple(failures),
        )

    def wait_healthy(self) -> HealthResult:
        """Poll until all containers are running or timeout."""
        deadline = time.perf_counter() + self.health_timeout_seconds
        last: HealthResult | None = None
        while time.perf_counter() < deadline:
            last = self.healthcheck()
            if last.healthy:
                return last
            time.sleep(self.health_poll_seconds)
        return last or self.healthcheck()
