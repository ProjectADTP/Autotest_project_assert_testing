class Asserts:
    # Метод проверки полученного статус кода с ожидаемым
    @staticmethod
    def assert_status_code(response_status_code, status_code):
        assert status_code == response_status_code, \
            f'Ошибка! Ожидался статус код: {status_code}, получено: {response_status_code}'
        print('Успешно! Статус-код корректен')
