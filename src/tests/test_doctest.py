import doctest
from pathlib import Path

import pytest

import remedapy as R

NOT_DOCSTRINGED = {
    'conditional',
    'drop_last',
    'drop_last_while',
    'entries',
    'evolve',
    'filter',
    'first',
    'first_by',
    'flat',
    'flat_map',
    'fold',
    'for_each',
    'for_each_dict',
    'from_entries',
    'from_keys',
    'get',
    'group_by',
    'group_by_prop',
    'identity',
    'index_by',
    'intersection',
    'intersection_with',
    'invert',
    'is_callable',
    'is_empty',
    'is_even',
    'is_float',
    'is_list',
    'is_none',
    'is_number',
    'is_odd',
    'is_proper_subset',
    'is_proper_superset',
    'is_sequence',
    'is_sized',
    'is_subset',
    'is_superset',
    'is_truthy',
    'keys',
    'last',
    'map',
    'map_keys',
    'map_to_obj',
    'map_values',
    'map_with_feedback',
    'mean',
    'mean_by',
    'merge',
    'merge_all',
    'merge_deep',
    'negate',
    'nth_by',
    'omit',
    'omit_by',
    'once',
    'only',
    'partial',
    'partition',
    'path_or',
    'pick',
    'pick_by',
    'pipe',
    'piped',
    'prop',
    'pull_object',
    'random_string',
    'range',
    'rank_by',
    'reduce',
    'sample',
    'set',
    'set_path',
    'sorted_index',
    'sorted_index_by',
    'sorted_index_with',
    'sorted_last_index',
    'sorted_last_index_by',
    'splice',
    'split',
    'split_at',
    'split_when',
    'sum_by',
    'swap_indices',
    'swap_props',
    'take_last',
    'take_last_while',
    'tap',
    'times',
    'truncate',
    'unique',
    'unique_by',
    'unique_with',
    'values',
    'when',
}


class TestDoctests:
    @pytest.mark.parametrize(
        'fn',
        R.__all__,
    )
    def test_doctests(self, fn: str):
        """Test all doctests using pytest."""
        if fn in NOT_DOCSTRINGED:
            return
        path = str(Path(__file__).parent.parent / 'remedapy' / f'{fn}.py')
        results = doctest.testfile(path, module_relative=False, extraglobs={'R': R}, optionflags=doctest.ELLIPSIS)
        assert results.attempted > 0
        if results.failed:
            assert not results.failed
