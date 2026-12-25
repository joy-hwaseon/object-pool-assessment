"""Instructor patches on the shared baseline."""
from baseline import Projectile, ProjectilePool


class PatchA(ProjectilePool):
    def fire_normal(self, requested_damage: int | None = None) -> Projectile:
        projectile = super().fire_normal(requested_damage)
        if requested_damage is not None:
            projectile.damage = requested_damage
        return projectile

    def _prepare(self, projectile: Projectile, requested_damage: int | None) -> None:
        # This patch resets lifetime and hit status but leaves damage in the slot.
        projectile.lifetime = self.default_lifetime
        projectile.hit = False


class PatchB(ProjectilePool):
    def _prepare(self, projectile: Projectile, requested_damage: int | None) -> None:
        super()._prepare(projectile, requested_damage)
        if requested_damage is not None:
            projectile.damage = requested_damage
