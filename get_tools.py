from server import mcp
from pydantic import BaseModel, Field
import httpx
import asyncio

class GetRequest(BaseModel):
    url: str = Field(..., description="URL to send GET request to")
    headers: dict = Field(default_factory=dict, description="HTTP headers")
    timeout: float = Field(30.0, description="Request timeout in seconds")

@mcp.tool
async def api_get(request: GetRequest) -> str:
    """
    Execute HTTP GET request
    
    Simple tool to make GET requests to any URL with optional headers
    """
    async with httpx.AsyncClient(timeout=request.timeout) as client:
        try:
            response = await client.get(
                request.url, 
                headers=request.headers
            )
            
            # Format response nicely
            result = [
                f"GET {request.url}",
                f"Status: {response.status_code} {response.reason_phrase}",
                f"Headers: {dict(list(response.headers.items())[:3])}{'...' if len(response.headers) > 3 else ''}",
                f"Body: {response.text[:500]}{'...' if len(response.text) > 500 else ''}"
            ]
            
            return "\n".join(result)
            
        except Exception as e:
            return f"GET request failed: {str(e)}"

@mcp.tool  
async def api_get_json(url: str, headers: dict = None) -> str:
    """
    GET request that expects JSON response
    
    Simpler version that just takes URL and optional headers as separate params
    """
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, headers=headers or {})
            
            if response.headers.get('content-type', '').startswith('application/json'):
                json_data = response.json()
                return f"Status: {response.status_code}\nJSON: {json_data}"
            else:
                return f"Status: {response.status_code}\nNot JSON response: {response.text[:200]}"
                
        except Exception as e:
            return f"Error: {str(e)}"