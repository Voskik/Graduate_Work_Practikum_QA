# Никита Лазарев 33-я когорта - Финальный проект, Инженер по тестированию плюс
import data
import sender_stand_request


def test_success_check_get_info_by_track():
    create_new_order = sender_stand_request.create_new_order(
        data.create_order_body)
    track = str(create_new_order.json()["track"])
    response = sender_stand_request.get_order_by_track(track)
    assert response.status_code == 200
