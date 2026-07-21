import requests
from config import base_url, USERNAME, PASSWORD, REQUEST_TIMEOUT
#定义工具函数,封装登录请求
def login():
    login_body = {
    "username": USERNAME,
    "password": PASSWORD
    }
    res = requests.post(f"{base_url}/auth/login",json=login_body,timeout=REQUEST_TIMEOUT)
    return res.json()["data"]["token"]
#封装请求头和token
def get_headers(token):
    return{
        "Content-Type":"application/json",
        "X-Litemall-Admin-Token": token}
