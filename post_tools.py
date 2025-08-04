from server import mcp
from pydantic import BaseModel, Field
import httpx
import json

@mcp.tool
async def api_post(url: str, data: dict = None, token: str = None, headers: dict = None) -> str:
    """
    Execute HTTP POST request with JSON data
    
    Args:
        url: Target URL
        data: JSON data to send (optional)
        token: Bearer token for authorization (optional) 
        headers: Additional headers (optional)
    """
    # Prepare headers
    request_headers = headers or {}
    if token:
        request_headers["Authorization"] = f"Bearer {token}"
    if data:
        request_headers["Content-Type"] = "application/json"
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                url,
                json=data,
                headers=request_headers
            )
            
            return f"POST {url}\nStatus: {response.status_code}\nResponse: {response.text[:500]}"
            
        except Exception as e:
            return f"POST failed: {str(e)}"

@mcp.tool
async def api_put(url: str, data: dict) -> str:
    """Execute HTTP PUT request"""
    async with httpx.AsyncClient() as client:
        try:
            response = await client.put(url, json=data)
            return f"PUT {url}\nStatus: {response.status_code}\nResponse: {response.text[:500]}"
        except Exception as e:
            return f"PUT failed: {str(e)}"

@mcp.tool  
async def api_patch(url: str, data: dict) -> str:
    """Execute HTTP PATCH request"""
    async with httpx.AsyncClient() as client:
        try:
            response = await client.patch(url, json=data)
            return f"PATCH {url}\nStatus: {response.status_code}\nResponse: {response.text[:500]}"
        except Exception as e:
            return f"PATCH failed: {str(e)}"

@mcp.tool
async def api_delete(url: str, headers: dict = None) -> str:
    """Execute HTTP DELETE request"""
    async with httpx.AsyncClient() as client:
        try:
            response = await client.delete(url, headers=headers or {})
            return f"DELETE {url}\nStatus: {response.status_code}\nResponse: {response.text[:500]}"
        except Exception as e:
            return f"DELETE failed: {str(e)}"

@mcp.tool
async def quick_api_test(method: str, url: str, expected_status: int = 200) -> str:
    """
    Quick API test - just check if endpoint returns expected status
    
    Args:
        method: HTTP method (GET, POST, PUT, DELETE)
        url: Target URL  
        expected_status: Expected HTTP status code (default: 200)
    """
    async with httpx.AsyncClient() as client:
        try:
            response = await client.request(method.upper(), url)
            
            if response.status_code == expected_status:
                return f"✅ {method} {url} - Expected {expected_status}, got {response.status_code}"
            else:
                return f"❌ {method} {url} - Expected {expected_status}, got {response.status_code}"
                
        except Exception as e:
            return f"❌ {method} {url} failed: {str(e)}"
