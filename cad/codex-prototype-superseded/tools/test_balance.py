"""Numerical/unknown-data checks; synthetic fixtures are NOT hardware measurements."""
import copy
import json
import unittest
from pathlib import Path

from balance import calculate

ROOT=Path(__file__).resolve().parents[1]


class BalanceChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inputs=json.loads((ROOT/"mass_inputs.json").read_text())
        cls.verification=json.loads((ROOT/"reports/verification.json").read_text())

    def fixture(self):
        data=copy.deepcopy(self.inputs)
        for component in data["components"]:
            if component["mass_g"] is None:
                component["mass_g"]=1.0  # Synthetic fixture only.
        return data

    def test_unknown_mass_does_not_produce_cg(self):
        data=self.fixture()
        data["components"][0]["mass_g"]=None
        result=calculate(data,self.verification,"test")
        self.assertEqual(result["status"],"incomplete")
        self.assertNotIn("cg_xyz_mm",result)
        self.assertNotIn("total_mass_g",result)

    def test_battery_translation_changes_cg_by_mass_fraction(self):
        data=self.fixture()
        baseline=calculate(data,self.verification,"final")
        data["battery_offset_mm"]=[1,6]
        shifted=calculate(data,self.verification,"final")
        battery_mass=next(c["mass_g"] for c in data["components"] if c.get("position")=="battery")
        for axis,offset in enumerate([1,6]):
            self.assertAlmostEqual(shifted["cg_xyz_mm"][axis]-baseline["cg_xyz_mm"][axis],
                battery_mass*offset/baseline["total_mass_g"],delta=0.0011)
        self.assertEqual(shifted["cg_xyz_mm"][2],baseline["cg_xyz_mm"][2])

    def test_negative_mass_rejected(self):
        data=self.fixture();data["components"][0]["mass_g"]=-1
        with self.assertRaises(ValueError):calculate(data,self.verification,"test")

    def test_battery_outside_retention_range_rejected(self):
        data=self.fixture();data["battery_offset_mm"]=[0,7]
        with self.assertRaises(ValueError):calculate(data,self.verification,"test")

    def test_thrust_without_voltage_rejected(self):
        data=self.fixture();data["total_static_thrust_gf"]=100
        data["thrust_test_loaded_voltage_v"]=None
        with self.assertRaises(ValueError):calculate(data,self.verification,"test")


if __name__=="__main__":unittest.main()
