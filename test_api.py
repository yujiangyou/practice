import requests
base_url = "http://localhost:9527/admin"
#设置全局变量
token = ""
#封装登录请求
def login():
    global token
    login_body = {
        "username":"admin123",
        "password":"admin123"
        }
    res = requests.post(f"{base_url}/auth/login",
                        json=login_body,timeout=5)
    token = res.json()["data"]["token"]
#封装请求头和token
def get_headers():
    return{
        "Content-Type":"application/json",
        "X-Litemall-Admin-Token": token}
#商品接口测试
def get_goods_list():
    url = f"{base_url}/goods/list"
    res = requests.get(url,headers=get_headers(),
                       params={"page":1,"limit":10},timeout=5)
    print("商品列表数据：", res.json())
#用户接口测试
def get_user_list():
    url = f"{base_url}/user/list"
    res = requests.get(url,headers=get_headers(),
                       params={"page":1,"limit":10},timeout=5)
    print("用户列表数据：", res.json())
if __name__ == "__main__":
    login()
    get_goods_list()
    get_user_list()
