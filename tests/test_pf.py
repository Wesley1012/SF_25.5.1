
def test_pets_card_elements(fixture_cards_tests):
    driver, elements = fixture_cards_tests
    for name, locator_type, locator in elements:
        element = driver.find_element(locator_type, locator)
        assert element.is_displayed(), f'Элемент {name} не найден'


def test_pets_table_elements(fixture_table_tests):
    driver, rows, names, images, pets_data, unique_pets, pets_count = fixture_table_tests

    assert pets_count == len(rows), f'Ожидалось {pets_count} питомцев, найдено {len(rows)}'
    assert pets_count//2 == len(images), f'У половины питомцев нет фото {pets_count//2}/{len(images)}'
    assert all(all(field for field in pet) for pet in pets_data), 'Не все столбцы заполнены'
    assert len(names) == len(set(names)), f'Есть повторяющиеся имена: {len(names)} vs {len(set(names))}'
    assert len(pets_data) == len(unique_pets), f'Есть повторяющиеся питомцы: {len(pets_data)} vs {len(unique_pets)}'
