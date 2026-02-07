import remedapy as R


class TestConditional:
    def test_data_first(self):
        # R.conditional(data, ...cases);
        nameOrId: str | int | bool = 3
        r = R.conditional(
            nameOrId,
            [(R.is_string, lambda name: f'Hello {name}'), (R.is_number, lambda id: f'Hello ID: {id}')],
        )
        assert r == 'Hello ID: 3'
        r2 = R.conditional(
            nameOrId,
            [
                (R.is_string, lambda name: f'Hello {name}'),
                (R.is_number, lambda id: f'Hello ID: {id}'),
                (R.constant(True), R.constant(None)),
            ],
        )
        assert r2 == 'Hello ID: 3'
        r3 = R.conditional(
            nameOrId,
            [
                (R.is_string, lambda name: f'Hello {name}'),
                (R.is_number, lambda id: f'Hello ID: {id}'),
                R.constant(None),
            ],
        )
        assert r3 == 'Hello ID: 3'
        r4 = R.conditional(
            nameOrId,
            [
                (R.is_string, lambda name: f'Hello {name}'),
                (R.is_number, lambda id: f'Hello ID: {id}'),
                R.constant(''),
            ],
        )
        assert r4 == 'Hello ID: 3'
        r5 = R.conditional(
            None,
            [
                (R.is_string, lambda name: f'Hello {name}'),
                (R.is_number, lambda id: f'Hello ID: {id}'),
                R.constant(''),
            ],
        )
        assert r5 == ''

    def test_data_last(self):
        # R.conditional(...cases)(data);
        # nameOrId: str | int | bool = 3
        # assert R.pipe(
        #  nameOrId,
        #  R.conditional(
        #  [R.isString, (name) => `Hello ${name}`],
        #  [R.isNumber, (id) => `Hello ID: ${id}`],
        #  ),
        #  ) == 'Hello ID: 3'
        # assert R.pipe(
        #  nameOrId,
        #  R.conditional(
        #  [R.isString, (name) => `Hello ${name}`],
        #  [R.isNumber, (id) => `Hello ID: ${id}`],
        #  R.constant(undefined),
        #  ),
        #  ) == 'Hello ID: 3'
        # assert R.pipe(
        #  nameOrId,
        #  R.conditional(
        #  [R.isString, (name) => `Hello ${name}`],
        #  [R.isNumber, (id) => `Hello ID: ${id}`],
        #  (something) => `Hello something (${JSON.stringify(something)})`,
        #  ),
        #  ) == 'Hello ID: 3'
        pass
