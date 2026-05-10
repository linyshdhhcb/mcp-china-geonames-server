from mcp.server.fastmcp import FastMCP
import requests
from typing import Optional

mcp = FastMCP("China GeoNames MCP Server")

BASE_URL = "https://dmfw.mca.gov.cn/9095"

@mcp.tool()
def search_administrative_division(
    year: Optional[int] = None,
    code: Optional[str] = None,
    maxLevel: int = 1
) -> dict:
    params = {"maxLevel": maxLevel}
    if year:
        params["year"] = year
    if code:
        params["code"] = code
    response = requests.get(f"{BASE_URL}/xzqh/getList", params=params)
    return response.json()

@mcp.tool()
def search_place_name(
    stName: str,
    placeTypeCode: Optional[str] = None,
    year: Optional[int] = None,
    searchType: str = "模糊",
    code: Optional[str] = None,
    page: int = 1,
    size: int = 10
) -> dict:
    params = {
        "stName": stName,
        "searchType": searchType,
        "page": page,
        "size": size
    }
    if placeTypeCode:
        params["placeTypeCode"] = placeTypeCode
    if year:
        params["year"] = year
    if code:
        params["code"] = code
    response = requests.get(f"{BASE_URL}/stname/listPub", params=params)
    return response.json()

@mcp.tool()
def get_place_details(id: str) -> dict:
    response = requests.post(f"{BASE_URL}/stname/detailsPub", json={"id": id})
    return response.json()

@mcp.tool()
def count_same_name_by_division(
    distCode: Optional[str] = None,
    name: str = ""
) -> dict:
    params = {"name": name}
    if distCode:
        params["distCode"] = distCode
    response = requests.get(f"{BASE_URL}/datastatis/GroupCountNameByCode", params=params)
    return response.json()

@mcp.tool()
def count_same_name_by_type(
    distCode: str = "",
    name: str = ""
) -> dict:
    params = {"distCode": distCode, "name": name}
    response = requests.get(f"{BASE_URL}/datastatis/GroupCountNameByType", params=params)
    return response.json()

@mcp.tool()
def count_same_pinyin_by_division(
    distCode: Optional[str] = None,
    name: str = ""
) -> dict:
    params = {"name": name}
    if distCode:
        params["distCode"] = distCode
    response = requests.get(f"{BASE_URL}/datastatis/GroupCountPinyinByCode", params=params)
    return response.json()

@mcp.tool()
def count_same_pinyin_by_type(
    distCode: str = "",
    name: str = ""
) -> dict:
    params = {"distCode": distCode, "name": name}
    response = requests.get(f"{BASE_URL}/datastatis/GroupCountPinyinByType", params=params)
    return response.json()

if __name__ == "__main__":
    mcp.run()
