import logging
from typing import List, Any
import pytest

from Test_bank.src.mane.api.classes.api_manager import ApiManager
from Test_bank.src.mane.api.fixtures.api_fixture import api_manager
from Test_bank.src.mane.api.models.create_user_response import CreateUserResponse


@pytest.fixture
def created_obj():
    objects: List[Any] = []
    yield objects
    clean_user(objects)

def clean_user(objects: List[Any]):
    api_manager = ApiManager(objects)
    for u in objects:
        if isinstance(u, CreateUserResponse):
            api_manager.admin_steps.delete_user(u.id)
        else:
            logging.warning(f"Error in delete user_id: {u.id}")