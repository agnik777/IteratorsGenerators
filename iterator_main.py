class FlatIterator:

    def __init__(self, list_of_list):
        self.start_list = list_of_list
        self.first_cursor = 0
        self.second_cursor = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.second_cursor < len(self.start_list[self.first_cursor]):
            item = self.start_list[self.first_cursor][self.second_cursor]
            self.second_cursor += 1
            return item
        else:
            self.first_cursor += 1
            if self.first_cursor == len(self.start_list):
                raise StopIteration
            else:
                self.second_cursor = 1
                item = self.start_list[self.first_cursor][0]
                return item


def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f',
                                                   'h', False, 1, 2, None]


if __name__ == '__main__':
    test_1()
