import pathlib
content = """import time
import uuid
import requests
import pytest
from config import base_url, REQUEST_TIMEOUT, TEST_CATEGORY_ID
from db_utils import get_goods_by_id, get_goods_by_sn


def test_add_goods_lifecycle(admin_headers):
    unique_sn = "auto_{}".format(uuid.uuid4().hex[:8])
    goods_name = "测试商品_{}".format(int(time.time()))
    payload = {
        "goods": {
            "goodsSn": unique_sn,
            "name": goods_name,
            "categoryId": TEST_CATEGORY_ID,
            "retailPrice": 99.00,
            "isOnSale": True,
            "picUrl": "",
            "brief": "",
            "unit": "件"
        },
        "specifications": [
            {"specification": "规格", "value": "标准", "picUrl": ""}
        ],
        "products": [
            {"specifications": ["标准"], "price": 99.00, "number": 100}
        ],
        "attributes": []
    }
    res = requests.post("{}/goods/create".format(base_url), headers=admin_headers, json=payload, timeout=REQUEST_TIMEOUT)
    assert res.status_code == 200
    resp = res.json()
    assert resp["errno"] == 0, "创建失败: {}".format(resp.get("errmsg"))

    db_data = get_goods_by_sn(unique_sn)
    assert db_data is not None, "数据库未找到 goodsSn={}".format(unique_sn)
    goods_id = db_data["id"]
    print("添加成功，商品ID: {}".format(goods_id))

    db_data = get_goods_by_id(goods_id)
    assert db_data is not None
    assert db_data["name"] == goods_name
    print("数据库校验通过: {}".format(db_data["name"]))

    del_res = requests.post("{}/goods/delete".format(base_url), headers=admin_headers, json={"id": goods_id}, timeout=REQUEST_TIMEOUT)
    assert del_res.status_code == 200
    assert del_res.json()["errno"] == 0, "删除失败: {}".format(del_res.json().get("errmsg"))

    deleted_check = get_goods_by_id(goods_id)
    if deleted_check is not None:
        assert deleted_check.get("deleted") == 1 or deleted_check.get("deleted") is True
    print("环境清理完成，商品ID {} 已软删除".format(goods_id))


@pytest.mark.parametrize("name_input, price, should_succeed, description", [
    ("正常商品", 99.00, True, "正常价格和名称"),
    ("", 99.00, False, "名称为空"),
    ("超长商品名" * 10, 99.00, True, "超长名称边界值"),
    ("边界价格", 0.01, True, "最低正价格"),
    ("零价格", 0.00, True, "价格为零"),
    ("负价格", -10.00, True, "价格为负"),
])
def test_add_goods_scenarios(admin_headers, name_input, price, should_succeed, description):
    unique_sn = "auto_{}".format(uuid.uuid4().hex[:8])
    goods_name = "{}_{}".format(name_input, int(time.time())) if name_input else name_input
    payload = {
        "goods": {
            "goodsSn": unique_sn,
            "name": goods_name,
            "categoryId": TEST_CATEGORY_ID,
            "retailPrice": price,
            "isOnSale": True,
            "picUrl": "",
            "brief": "",
            "unit": "件"
        },
        "specifications": [
            {"specification": "规格", "value": "标准", "picUrl": ""}
        ],
        "products": [
            {"specifications": ["标准"], "price": price, "number": 100}
        ],
        "attributes": []
    }
    res = requests.post("{}/goods/create".format(base_url), headers=admin_headers, json=payload, timeout=REQUEST_TIMEOUT)
    assert res.status_code == 200
    resp = res.json()

    if should_succeed:
        assert resp["errno"] == 0, "[{}] 创建失败: {}".format(description, resp.get("errmsg"))
        db_data = get_goods_by_sn(unique_sn)
        assert db_data is not None, "数据库未找到 goodsSn={}".format(unique_sn)
        goods_id = db_data["id"]
        print("[{}] 添加成功，商品ID: {}".format(description, goods_id))

        db_data = get_goods_by_id(goods_id)
        assert db_data is not None
        assert db_data["name"] == goods_name
        print("[{}] 数据库校验通过".format(description))

        del_res = requests.post("{}/goods/delete".format(base_url), headers=admin_headers, json={"id": goods_id}, timeout=REQUEST_TIMEOUT)
        assert del_res.status_code == 200
        assert del_res.json()["errno"] == 0, "[{}] 删除失败: {}".format(description, del_res.json().get("errmsg"))

        deleted_check = get_goods_by_id(goods_id)
        if deleted_check is not None:
            assert deleted_check.get("deleted") == 1 or deleted_check.get("deleted") is True
        print("[{}] 清理完成".format(description))
    else:
        assert resp["errno"] != 0, "[{}] 期望失败却成功了".format(description)
        print("[{}] 按预期失败，errno={}, errmsg={}".format(description, resp["errno"], resp.get("errmsg")))
"""
pathlib.Path(r"C:\Users\ASUS\Desktop\git\test_create_goods.py").write_text(content, encoding="utf-8")
print("ok")
