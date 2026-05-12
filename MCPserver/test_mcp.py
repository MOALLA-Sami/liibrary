import asyncio
from fastmcp import Client
async def test():
    async with Client("./MCPserver/mcp_server.py") as client:
        # ── lister les outils disponibles ──────────────────
        outils = await client.list_tools()
        print("=== Outils disponibles ===")
        for outil in outils:
            print(f" - {outil.name} : {outil.description}")
        # ── ajouter des livres ─────────────────────────────
        print("\n=== Ajout de livres ===")
        r1 = await client.call_tool("ajouter_livre", {
        "title": "Davinci Code",
        "author": "Dan Brown",
        "year": 2010
        })
        print(f"Ajouté : {r1.data}")
        r2 = await client.call_tool("ajouter_livre", {
        "title": "Angles and Deamons",
        "author": "Dan Brown",
        "year": 2008
        })
        print(f"Ajouté : {r2.data}")
        r3 = await client.call_tool("ajouter_livre", {
        "title": "Origin",
        "author": "Dan Brown",
        "year": 2018
        })
        print(f"Ajouté : {r3.data}")
        # ── lister tous les livres ─────────────────────────
        print("\n=== Liste des livres ===")
        result = await client.call_tool("lister_livres", {})
        livres = result.data
        for livre in livres:
            print(f" {livre}")
        # ── obtenir un livre par ID ────────────────────────
        print("\n=== Obtenir livre ID=1 ===")
        result = await client.call_tool("obtenir_livre", {"book_id": 1})
        print(f" {result.data}")
        # ── tester un ID inexistant ────────────────────────
        print("\n=== Obtenir livre ID=999 (inexistant) ===")
        result = await client.call_tool("obtenir_livre", {"book_id": 999})
        print(f" {result.data}")
        # ── rechercher par auteur ──────────────────────────
        print("\n=== Livres de Frank Herbert ===")
        result = await client.call_tool("rechercher_par_auteur", {
        "author": "Frank Herbert"
        })
        for r in result.data:
            print(f" {r}")
        # ── statistiques ───────────────────────────────────
        print("\n=== Statistiques ===")
        result = await client.call_tool("statistiques", {})
        stats = result.data
        print(f" Total : {stats['total']}")
        print(f" Plus prolifique: {stats['auteur_le_plus_prolifique']}")
        print(f" Plus ancien : {stats['livre_le_plus_ancien']}")
        print(f" Plus récent : {stats['livre_le_plus_recent']}")
asyncio.run(test()) 
