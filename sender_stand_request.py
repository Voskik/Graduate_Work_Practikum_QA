import requests
import data
import configuration


def create_new_order(body):
    return requests.post(configuration.URL + configuration.CREATE_ORDER, json=body, headers=data.headers)



def get_order_by_track(track):
    return requests.get(configuration.URL + configuration.GET_ORDER + track)

