import time
import uuid
import requests
import pytest
from config import base_url, REQUEST_TIMEOUT, TEST_CATEGORY_ID
from db_utils import get_goods_by_id, get_goods_by_sn


def test_add_goods_lifecycle(admin_headers):
    unique_sn = f"auto_{uuid.uuid4().hex[:8]}"
    goods_name = f"测试商品_{int(time.time())}"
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
    res = requests.post(f"{base_url}/goods/create", headers=admin_headers, json=payload, timeout=REQUEST_TIMEOUT)
    assert res.status_code == 200
    resp = res.json()
    assert resp["errno"] == 0, f"创建失败: {resp.get('errmsg')}"

    db_data = get_goods_by_sn(unique_sn)
    assert db_data is not None, f"数据库未找到 goodsSn={unique_sn}"
    goods_id = db_data["id"]
    print(f"添加成功，商品ID: {goods_id}")

    db_data = get_goods_by_id(goods_id)
    assert db_data is not None
    assert db_data["name"] == goods_name
    print(f"数据库校验通过: {db_data['name']}")

    del_res = requests.post(f"{base_url}/goods/delete", headers=admin_headers, json={"id": goods_id}, timeout=REQUEST_TIMEOUT)
    assert del_res.status_code == 200
    assert del_res.json()["errno"] == 0, f"删除失败: {del_res.json().get('errmsg')}"

    deleted_check = get_goods_by_id(goods_id)
    if deleted_check is not None:
        assert deleted_check.get("deleted") == 1 or deleted_check.get("deleted") is True
    print(f"环境清理完成，商品ID {goods_id} 已软删除")


@pytest.mark.parametrize("name_input, price, should_succeed, description", [
    ("正常商品", 99.00, True, "正常价格和名称"),
    ("", 99.00, False, "名称为空"),
    ("超长商品名" * 10, 99.00, True, "超长名称边界值"),
    ("边界价格", 0.01, True, "最低正价格"),
    ("零价格", 0.00, False, "价格为零"),
    ("负价格", -10.00, False, "价格为负"),
])
def test_add_goods_scenarios(admin_headers, name_input, price, should_succeed, description):
    unique_sn = f"auto_{uuid.uuid4().hex[:8]}"
    goods_name = f"{name_input}_{int(time.time())}" if name_input else name_input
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
    res = requests.post(f"{base_url}/goods/create", headers=admin_headers, json=payload, timeout=REQUEST_TIMEOUT)
    assert res.status_code == 200
    resp = res.json()

    if should_succeed:
        assert resp["errno"] == 0, f"[{description}] 创建失败: {resp.get('errmsg')}"
        db_data = get_goods_by_sn(unique_sn)
        assert db_data is not None, f"数据库未找到 goodsSn={unique_sn}"
        goods_id = db_data["id"]
        print(f"[{description}] 添加成功，商品ID: {goods_id}")

        db_data = get_goods_by_id(goods_id)
        assert db_data is not None
        assert db_data["name"] == goods_name
        print(f"[{description}] 数据库校验通过")

        del_res = requests.post(f"{base_url}/goods/delete", headers=admin_headers, json={"id": goods_id}, timeout=REQUEST_TIMEOUT)
        assert del_res.status_code == 200
        assert del_res.json()["errno"] == 0, f"[{description}] 删除失败: {del_res.json().get('errmsg')}"

        deleted_check = get_goods_by_id(goods_id)
        if deleted_check is not None:
            assert deleted_check.get("deleted") == 1 or deleted_check.get("deleted") is True
        print(f"[{description}] 清理完成")
    else:
        assert resp["errno"] != 0, f"[{description}] 期望失败却成功了"
        print(f"[{description}] 按预期失败，errno={resp['errno']}, errmsg={resp.get('errmsg')}")
