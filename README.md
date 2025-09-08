# MCP Server Demo

A demonstration project showcasing MCP server capabilities with weather, restaurant table reservation and ServiceNow services.

## Features

### Weather Service
- Get current weather information for any city
- Retrieve weather alerts for US states
- Structured weather data with temperature, humidity, and conditions

### Restaurant Service
- Table reservation system with date availability
- Alternative date suggestions when preferred time is unavailable

### ServiceNow Service
- Get company details
- Get employees details
- Get contracts details
- Get products details

## Getting Started

### Prerequisites
- Python 3.8+
- [uv](https://github.com/astral-sh/uv) - Fast Python package installer and resolver

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/gps-prasad/mcp-server-demo.git
   cd mcp-server-demo
   ```

2. Create and activate a virtual environment:
   ```bash
   uv venv
   .\.venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   uv pip install -e .
   ```

## Running the Servers in Development

### Weather Server
```bash
uv run mcp dev weather_server.py
```

### Restaurant Reservation Server
```bash
uv run mcp dev restaurant_table_reservation_server.py
```

### ServiceNow Server
```bash
uv run mcp dev servicenow.py
```

## Project Structure
- weather_server.py: Dedicated weather service
- restaurant_table_reservation_server.py: Restaurant booking service
- servicenow.py: ServiceNow company dummy details

## Add the below JSON to the mcp.config on VS code to run the servers using GitHub copilot
```bash
{
	"servers": {
		      "wether": {
        "command": "C:/Users/<UserName>/.local/bin/uv.exe",
        "args": [
          "run",
          "--with",
          "mcp",
          "mcp",
          "run",
          "<project_root>/mcp-server-demo/server.py"
        ],
        "env": {
        }
      },
      "servicenow": {
        "command": "C:/Users/<UserName>/.local/bin/uv.exe",
        "args": [
          "run",
          "--with",
          "mcp",
          "mcp",
          "run",
          "<project_root>/mcp-server-demo/servicenow.py"
        ],
        "env": {
        }
      },
      "restaurant": {
        "command": "C:/Users/<UserName>/.local/bin/uv.exe",
        "args": [
          "run",
          "--with",
          "mcp",
          "mcp",
          "run",
          "<project_root>/mcp-server-demo/restaurant_table_reservation_server.py"
        ],
        "env": {
        }
      }
	}
}
```
