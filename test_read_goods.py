import requests
import pytest
from datetime import datetime
from config import base_url, REQUEST_TIMEOUT
from utils import login, get_headers
from db_utils import get_goods_by_id
#商品接口测试
@pytest.mark.parametrize("page,limit,expected_error", 
                         [(1, 1, 0), (1, 5, 0),(0,1,400),
                          (1,0,400),(1,-1,400),(1,1000,0)])
def test_get_goods_list(page, limit, expected_error):
    url = f"{base_url}/goods/list"
    res = requests.get(
            url,headers=get_headers(),
            params={"page": page, "limit": limit},timeout=REQUEST_TIMEOUT)
    #状态码，返回码，返回数据长度断言    
    assert res.status_code == 200    
    res_json = res.json()
    assert res_json["errno"] == expected_error, f"期望错误码：{expected_error}，实际错误码：{res_json['errno']}"
    if expected_error == 0:
        data = res_json["data"]
        assert data["page"] == page, f"当前页码不正确，期望值：{page}，实际值：{data['page']}"
        assert len(data["list"]) <= limit
        print(f"{datetime.now()} 商品列表: 总数={data['total']}, 当前页={data['page']}")
        for item in data["list"]:
            print(f"  ID={item['id']}  名称={item['name']}  价格={item['retailPrice']}")
        #校验商品列表数据与数据库数据一致性，首尾双向校验    
        if len(data["list"]) > 0:
            first_item = data["list"][0]
            db_first_item = get_goods_by_id(first_item["id"])
            assert db_first_item is not None, f"数据库中未找到ID为{first_item['id']}的商品"
            assert first_item["name"] == db_first_item["name"]
            if len(data["list"]) > 1:
                last_item = data["list"][-1]
                db_last_item = get_goods_by_id(last_item["id"])
                #防止数据库中未找到对应ID的商品，增加断言
                assert db_last_item is not None, f"数据库中未找到ID为{last_item['id']}的商品"
                assert last_item["name"] == db_last_item["name"]
                print(f"商品列表首尾数据与数据库一致性校验通过,第一条数据：{first_item['name']},最后一条数据：{last_item['name']}")
            else:print(f"商品列表只有一条数据，与数据库一致性校验通过,数据：{first_item['name']}")