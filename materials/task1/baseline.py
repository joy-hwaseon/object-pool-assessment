"""Starter code for the first task (Python 3.10+)."""
from dataclasses import dataclass


@dataclass
class Projectile:
    damage: int
    lifetime: int
    hit: bool = False
    active: bool = False

    def impact(self) -> int:
        if not self.active or self.hit:
            raise RuntimeError("Only an active, unspent projectile can hit")
        self.hit = True
        self.lifetime = 0
        return self.damage


class ProjectilePool:
    """One slot, single thread, one outstanding rental."""

    def __init__(self, default_damage: int = 10, default_lifetime: int = 3):
        self.default_damage = default_damage
        self.default_lifetime = default_lifetime
        self._slot = Projectile(default_damage, default_lifetime)

    def fire_normal(self, requested_damage: int | None = None) -> Projectile:
        return self._rent(requested_damage)

    def fire_scripted(self, requested_damage: int | None = None) -> Projectile:
        return self._rent(requested_damage)

    def _rent(self, requested_damage: int | None) -> Projectile:
        projectile = self._slot
        if projectile.active:
            raise RuntimeError("Pool exhausted")
        self._prepare(projectile, requested_damage)
        projectile.active = True
        return projectile

    def _prepare(self, projectile: Projectile, requested_damage: int | None) -> None:
        # TODO(첫 과제): 투사체를 꺼낼 때 피해량을 풀의 기본값으로,
        # 수명을 default_lifetime으로, 적중 여부를 False로 초기화한다.
        raise NotImplementedError

    def release(self, projectile: Projectile) -> None:
        if projectile is not self._slot or not projectile.active:
            raise ValueError("Only the current rental can be released")
        projectile.active = False
