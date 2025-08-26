import unittest
from main import PackageStack, sort

class TestSort(unittest.TestCase):

    _packages: list[tuple[float, float, float, float, PackageStack]] = [
        (float(10), float(10), float(10), float(5), 'STANDARD'),
        (float(10.45), float(10), float(10), float(25.3), 'SPECIAL'),
        (float(1_000), float(1_000), float(1_000), float(100), 'REJECTED'),
        (float(0), float(1_000), float(1_000), float(10), 'REJECTED'),
        (float(10), float(10), float(10), float(-3), 'REJECTED'),
        (float(10), float(10), float(150), float(15), 'SPECIAL'),
    ]

    def test_package_stack_sorting(self, ):
        for package in self._packages[0:3]:
            package_stack: PackageStack = sort(*package[:4])
            self.assertEqual(package[4], package_stack)

    def test_invalid_package_dimensions(self):
        package: tuple[float, float, float, float, PackageStack] = self._packages[3]
        package_stack: PackageStack = sort(*(package[0:4]))
        self.assertEqual(package_stack, package[4])

    def test_invalid_package_mass(self):
        package: tuple[float, float, float, float, PackageStack] = self._packages[4]
        package_stack: PackageStack = sort(*(package[0:4]))
        self.assertEqual(package_stack, package[4])

    def test_bulk_dimension(self):
        package: tuple[float, float, float, float, PackageStack] = self._packages[5]
        package_stack: PackageStack = sort(*(package[0:4]))
        self.assertEqual(package_stack, package[4])

if __name__ == '__main__':
    unittest.main()
