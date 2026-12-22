import random

from missing_number_xor import find_missing_number


class TestFindMissingNumber:
    def test_the_missing_number_is_in_the_middle(self):
        assert find_missing_number([3, 0, 1]) == 2

    def test_the_missing_number_is_the_largest_possible_value(self):
        assert find_missing_number([0, 1]) == 2

    def test_a_larger_example(self):
        assert find_missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8

    def test_the_missing_number_is_zero(self):
        assert find_missing_number([1]) == 0

    def test_a_single_element_list_missing_one(self):
        assert find_missing_number([0]) == 1


class TestRandomStressWithAKnownMissingValue:
    def test_many_random_sequences_find_the_exact_removed_value(self):
        """The core correctness property: for a randomly built
        complete range with one randomly chosen value removed and
        the rest shuffled, the XOR approach must recover exactly
        that removed value - confirming the "every present number
        cancels itself out, leaving only the unpaired missing
        number" reasoning holds across many random range sizes and
        missing values."""
        rng = random.Random(1)
        for _ in range(200):
            n = rng.randint(1, 20)
            full_range = list(range(n + 1))
            missing = rng.choice(full_range)
            values = [x for x in full_range if x != missing]
            rng.shuffle(values)
            assert find_missing_number(values) == missing
