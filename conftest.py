import pytest
from utils import login, get_headers
#pytest配置
@pytest.fixture(scope="function")
def admin_headers():
    token = login()
    return get_headers(token)
