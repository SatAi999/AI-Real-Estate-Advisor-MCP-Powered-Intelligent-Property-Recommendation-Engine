"""
MCP Server - Property Intelligence API
Exposes 4 tools for property data access and analysis
"""

import logging
from pathlib import Path
from typing import Dict, Any

from mcp_server.data_loader import PropertyDataLoader
from mcp_server.tools import PropertyTools
import config

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class MCPServer:
    """
    Model Context Protocol Server
    Provides structured access to property data and intelligence
    """
    
    def __init__(self, properties_file: Path = config.PROPERTIES_FILE):
        logger.info("Initializing MCP Server...")
        
        # Initialize data loader
        self.data_loader = PropertyDataLoader(properties_file)
        
        # Initialize tools
        self.tools = PropertyTools(self.data_loader)
        
        logger.info(f"MCP Server initialized with {len(self.data_loader.get_all_properties())} properties")
    
    def call_tool(self, tool_name: str, **kwargs) -> Dict[str, Any]:
        """
        Call an MCP tool by name
        
        Args:
            tool_name: Name of the tool to call
            **kwargs: Tool-specific arguments
            
        Returns:
            Tool response as dictionary
        """
        
        if not hasattr(self.tools, tool_name):
            return {
                "status": "error",
                "message": f"Unknown tool: {tool_name}"
            }
        
        try:
            tool_method = getattr(self.tools, tool_name)
            result = tool_method(**kwargs)
            
            logger.info(f"Tool '{tool_name}' executed successfully")
            return result
            
        except Exception as e:
            logger.error(f"Error executing tool '{tool_name}': {e}")
            return {
                "status": "error",
                "message": str(e)
            }
    
    def get_available_tools(self) -> Dict[str, str]:
        """Get list of available tools with descriptions"""
        return {
            "get_all_properties": "Fetch all properties in the dataset",
            "filter_properties": "Filter properties by budget, city, type, bedrooms, amenities",
            "score_properties": "Score and rank properties based on user preferences",
            "compare_properties": "Compare multiple properties side-by-side"
        }


# Global server instance
_server_instance = None


def get_server() -> MCPServer:
    """Get or create global MCP server instance"""
    global _server_instance
    
    if _server_instance is None:
        _server_instance = MCPServer()
    
    return _server_instance


if __name__ == "__main__":
    # Test server initialization
    server = get_server()
    
    print("\n" + "="*60)
    print("🚀 MCP SERVER RUNNING")
    print("="*60)
    
    print("\n📊 Available Tools:")
    for tool_name, description in server.get_available_tools().items():
        print(f"  • {tool_name}: {description}")
    
    print("\n✅ Server ready for requests")
    print("="*60 + "\n")
    
    # Test basic functionality
    print("Testing get_all_properties...")
    result = server.call_tool("get_all_properties")
    print(f"✅ Loaded {result['count']} properties")
    
    print("\nTesting filter_properties...")
    result = server.call_tool(
        "filter_properties",
        budget=80,
        city="Mumbai",
        min_bedrooms=2
    )
    print(f"✅ Found {result['count']} properties matching filters")
    
    print("\n🎉 MCP Server is operational!\n")
