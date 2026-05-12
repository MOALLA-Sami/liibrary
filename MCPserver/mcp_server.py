import httpx
from fastmcp import FastMCP
mcp = FastMCP("Books MCP Server")
BASE_URL = "http://127.0.0.1:8000"
# Outil MCP pour interagir avec l'API de la bibliothèque pour ajouter un livre
@mcp.tool()
def ajouter_livre(title: str, author: str, year: int) -> dict:
    """Ajoute un nouveau livre à la bibliothèque."""
    response = httpx.post(f"{BASE_URL}/books/", json={
    "title": title,
    "author": author,
    "year": year
    })
    return response.json()
# Outil MCP pour interagir avec l'API de la bibliothèque pour lister tous les livres
@mcp.tool()
def lister_livres() -> list:
    """Retourne tous les livres de la bibliothèque."""
    response = httpx.get(f"{BASE_URL}/books/")
    return response.json()
# Outil MCP pour interagir avec l'API de la bibliothèque pour obtenir les détails d'un livre par son ID
@mcp.tool()
def obtenir_livre(book_id: int) -> dict:
    """Récupère un livre par son ID."""
    response = httpx.get(f"{BASE_URL}/books/{book_id}")
    if response.status_code == 404:
        return {"erreur": "Livre introuvable"}
    return response.json()
# Outil MCP pour rechercher des livres par titre ou par auteur
@mcp.tool()
def rechercher_par_auteur(author: str) -> list:
    """Recherche tous les livres d'un auteur donné."""
    response = httpx.get(f"{BASE_URL}/books/")
    livres = response.json()
    return [l for l in livres if l["author"].lower() == author.lower()]
# Outil MCP pour obtenir des statistiques sur la bibliothèque
@mcp.tool()
def statistiques() -> dict:
    """Retourne des statistiques générales sur la bibliothèque."""
    response = httpx.get(f"{BASE_URL}/books/")
    livres = response.json()

    if not livres:
        return {"total": 0}

    auteurs = {}
    for livre in livres:
        auteurs[livre["author"]] = auteurs.get(livre["author"], 0) + 1

    return {
    "total": len(livres),
    "auteur_le_plus_prolifique": max(auteurs, key=auteurs.get),
    "livre_le_plus_ancien": min(livres, key=lambda x: x["year"]),
    "livre_le_plus_recent": max(livres, key=lambda x: x["year"]),
    "repartition_par_auteur": auteurs
    }
if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=3001,path="/mcp")
