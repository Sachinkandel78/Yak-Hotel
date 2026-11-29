# from background_task import background
from .services import analyse_popular_items

# @background(schedule=0)   //no more use of background task(for simple task ko lagi basic vanum) we use shared task instead of it for harder task or for celery.
# def update_popular_menu_items():
#     print("-----updating popular items-----------")
#     analyse_popular_items()
#     print("updated")

# @background(schedule=0) = Django Background Tasks.
# @shared_task = Celery
    

from celery import shared_task


@shared_task
def update_popular_menu_items_celery():
    print("-----updating popular items-----------")
    analyse_popular_items()
    print("updated")