"""
Serveur MCP Green Transport
"""

import asyncio
import logging
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

from .tools.calculate_emissions import calculate_trip_emissions
from .tools.compare_modes import compare_transport_modes
from .tools.yearly_impact import yearly_commute_impact
from .tools.suggest_alternative import suggest_alternative
from .constants import TRANSPORT_MODES

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Créer l'instance du serveur
app = Server("green-transport-server")


@app.list_tools()
async def list_tools() -> list[Tool]:
    """Liste tous les tools disponibles"""
    return [
        Tool(
            name="calculate_trip_emissions",
            description="Calcule les émissions CO2 d'un trajet en fonction de la distance et du mode de transport",
            inputSchema={
                "type": "object",
                "properties": {
                    "distance_km": {
                        "type": "number",
                        "description": "Distance du trajet en kilomètres"
                    },
                    "transport_mode": {
                        "type": "string",
                        "enum": TRANSPORT_MODES,
                        "description": "Mode de transport"
                    }
                },
                "required": ["distance_km", "transport_mode"]
            }
        ),
        Tool(
            name="compare_transport_modes",
            description="Compare les émissions de tous les modes de transport pour une même distance",
            inputSchema={
                "type": "object",
                "properties": {
                    "distance_km": {
                        "type": "number",
                        "description": "Distance du trajet en kilomètres"
                    }
                },
                "required": ["distance_km"]
            }
        ),
        Tool(
            name="yearly_commute_impact",
            description="Calcule l'impact annuel d'un trajet domicile-travail",
            inputSchema={
                "type": "object",
                "properties": {
                    "distance_km": {
                        "type": "number",
                        "description": "Distance aller simple en kilomètres"
                    },
                    "transport_mode": {
                        "type": "string",
                        "enum": TRANSPORT_MODES,
                        "description": "Mode de transport"
                    },
                    "days_per_week": {
                        "type": "number",
                        "description": "Nombre de jours par semaine (défaut: 5)",
                        "default": 5
                    }
                },
                "required": ["distance_km", "transport_mode"]
            }
        ),
        Tool(
            name="suggest_alternative",
            description="Suggère une alternative plus écologique au mode de transport actuel",
            inputSchema={
                "type": "object",
                "properties": {
                    "distance_km": {
                        "type": "number",
                        "description": "Distance du trajet en kilomètres"
                    },
                    "current_mode": {
                        "type": "string",
                        "enum": TRANSPORT_MODES,
                        "description": "Mode de transport actuel"
                    }
                },
                "required": ["distance_km", "current_mode"]
            }
        )
    ]


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """Exécute un tool en fonction de son nom"""
    
    try:
        if name == "calculate_trip_emissions":
            result = calculate_trip_emissions(
                distance_km=arguments["distance_km"],
                transport_mode=arguments["transport_mode"]
            )
        
        elif name == "compare_transport_modes":
            result = compare_transport_modes(
                distance_km=arguments["distance_km"]
            )
        
        elif name == "yearly_commute_impact":
            result = yearly_commute_impact(
                distance_km=arguments["distance_km"],
                transport_mode=arguments["transport_mode"],
                days_per_week=arguments.get("days_per_week", 5)
            )
        
        elif name == "suggest_alternative":
            result = suggest_alternative(
                distance_km=arguments["distance_km"],
                current_mode=arguments["current_mode"]
            )
        
        else:
            raise ValueError(f"Tool inconnu: {name}")
        
        return [TextContent(type="text", text=str(result))]
    
    except Exception as e:
        logger.error(f"Erreur lors de l'exécution du tool {name}: {str(e)}")
        return [TextContent(type="text", text=f"Erreur: {str(e)}")]


async def main():
    """Point d'entrée principal du serveur"""
    logger.info("Démarrage du serveur MCP Green Transport...")
    
    try:
        async with stdio_server() as (read_stream, write_stream):
            logger.info("Serveur démarré avec succès")
            await app.run(
                read_stream,
                write_stream,
                app.create_initialization_options()
            )
    except Exception as e:
        logger.error(f"Erreur fatale du serveur: {str(e)}")
        raise


def run():
    """Fonction wrapper pour exécuter le serveur"""
    asyncio.run(main())


if __name__ == "__main__":
    run()