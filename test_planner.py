import unittest
from itertools import product

from planner import allocate


class PlannerTest(unittest.TestCase):
    def test_worked_examples(self):
        for windows, plan, gap in [
            ((120, 60, 30), (120, 0, 0), 0),
            ((60, 60, 30), (60, 60, 0), 0),
            ((30, 60, 30), (30, 60, 30), 0),
            ((15, 60, 30), (0, 60, 30), 30),
            ((0, 0, 30), (0, 0, 30), 90),
        ]:
            self.assertEqual(allocate(120, windows), (plan, gap))

    def test_greedy_can_strand_minutes(self):
        self.assertEqual(allocate(75, [60, 30]), ((45, 30), 0))

    def test_unsplittable(self):
        self.assertEqual(allocate(75, [60, 30], splittable=False), ((0, 0), 75))
        self.assertEqual(allocate(75, [30, 90], splittable=False), ((0, 75), 0))

    def test_compare_to_exhaustive_search(self):
        for slots in product(range(5), repeat=3):
            for minutes in range(10):
                feasible = [p for p in product(*(range(s + 1) for s in slots))
                            if 1 not in p and sum(p) <= minutes]
                expected = max(feasible, key=lambda p: (sum(p), p))
                self.assertEqual(allocate(minutes, slots, 2), (expected, minutes - sum(expected)))

    def test_invalid_inputs(self):
        for value in (-1, 0.5, True):
            with self.assertRaises(ValueError):
                allocate(30, [value])

    def test_empty_and_below_minimum(self):
        self.assertEqual(allocate(90, []), ((), 90))
        self.assertEqual(allocate(10, [50]), ((0,), 10))
        self.assertEqual(allocate(0, [20, 0]), ((0, 0), 0))
        self.assertEqual(allocate(121, [20, 50, 30]), ((0, 50, 30), 41))
        with self.assertRaises(ValueError):
            allocate(90, [60, 30], minimum=0)

    def test_earliest_tie_break(self):
        self.assertEqual(allocate(90, [60, 60]), ((60, 30), 0))
        self.assertEqual(allocate(90, [80, 60]), ((60, 30), 0))
        self.assertEqual(allocate(80, [60, 90]), ((50, 30), 0))

    def test_a_short_window_cannot_displace_an_existing_plan(self):
        for goal in (30, 75, 90, 135):
            with self.subTest(goal=goal):
                blocks, gap = allocate(goal, [60, 30])
                updated, left = allocate(goal, [60, 15, 30])
                self.assertEqual(updated, (blocks[0], 0, blocks[1]))
                self.assertEqual(left, gap)
                self.assertEqual(sum(updated) + left, goal)
