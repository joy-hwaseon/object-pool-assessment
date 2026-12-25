"""Run the original contract, the variant contract, or a two-shot trace."""
import argparse
import unittest

from baseline import ProjectilePool

INITIAL_LIFETIME = 3


def trace(pool_type):
    pool = pool_type()
    first = pool.fire_normal(40)
    first_damage = first.impact()
    pool.release(first)
    second = pool.fire_scripted()
    initial_lifetime, initial_hit = second.lifetime, second.hit
    second_damage = second.impact()
    print(f"first_damage={first_damage} second_damage={second_damage} "
          f"same_object={first is second} lifetime={initial_lifetime} hit={initial_hit}")
    pool.release(second)


def test_suite(pool_type, contract):
    class OriginalContract(unittest.TestCase):
        def test_reuse_with_original_defaults(self):
            pool = pool_type()
            first = pool.fire_normal()
            self.assertEqual(first.impact(), 10)
            pool.release(first)
            second = pool.fire_scripted()
            self.assertIs(first, second)
            self.assertEqual((second.damage, second.lifetime, second.hit),
                             (10, INITIAL_LIFETIME, False))
            self.assertTrue(second.active)
            pool.release(second)

    class VariantContract(unittest.TestCase):
        def check_rentals(self, steps, default=10):
            pool = pool_type(default_damage=default)
            previous = None
            for route, requested, expected in steps:
                context = f"{route}({requested!r})"
                projectile = getattr(pool, route)(requested)
                if previous is not None:
                    self.assertIs(projectile, previous, context)
                self.assertEqual((projectile.damage, projectile.lifetime,
                                  projectile.hit, projectile.active),
                                 (expected, INITIAL_LIFETIME, False, True), context)
                self.assertEqual(projectile.impact(), expected, context)
                pool.release(projectile)
                self.assertFalse(projectile.active, context)
                previous = projectile

        def test_first_normal_override(self):
            self.check_rentals([("fire_normal", 40, 40)])

        def test_normal_to_scripted_default(self):
            self.check_rentals([("fire_normal", 40, 40), ("fire_scripted", None, 10)])

        def test_scripted_to_normal_default(self):
            self.check_rentals([("fire_scripted", 25, 25), ("fire_normal", None, 10)])

        def test_repeated_overrides(self):
            self.check_rentals([("fire_normal", 40, 40), ("fire_scripted", 25, 25),
                                ("fire_normal", 35, 35)])

        def test_default_twice(self):
            self.check_rentals([("fire_normal", None, 10), ("fire_scripted", None, 10)])

        def test_zero_override_and_configured_default(self):
            self.check_rentals([("fire_normal", 0, 0), ("fire_scripted", None, 17)],
                               default=17)

    loader = unittest.defaultTestLoader
    suite = loader.loadTestsFromTestCase(OriginalContract)
    if contract == "variant":
        suite.addTests(loader.loadTestsFromTestCase(VariantContract))
    return suite


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("implementation", choices=("baseline", "a", "b"))
    parser.add_argument("mode", choices=("original", "variant", "trace"))
    args = parser.parse_args()
    pool_type = ProjectilePool
    if args.implementation != "baseline":
        from examples import PatchA, PatchB

        pool_type = {"a": PatchA, "b": PatchB}[args.implementation]
    if args.mode == "trace":
        trace(pool_type)
        return 0
    result = unittest.TextTestRunner(verbosity=2).run(test_suite(pool_type, args.mode))
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
