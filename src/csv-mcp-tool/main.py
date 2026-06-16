import sys
from fastmcp import FastMCP 

mcp = FastMCP("Muttville")

DOGS = [
    {
        "name": "Sona",
        "status": "in foster",
        "foster": "Pooja",
        "notes": [
            "Big softie",
            "Loves other dogs",
            "Has mild separation anxiety",
        ],
    },
    {
        "name": "Peach",
        "status": "HQ",
        "foster": None,
        "notes": [
            "Very food motivated",
            "Prefers short walks",
            "Can be nervous around other dogs",
        ],
    }
]


def test():
    # Test searching for a dog by name
    results = search_dogs("Sona")
    assert len(results) == 1
    assert results[0]["name"] == "Sona"

    # Test searching for dogs in foster
    results = search_dogs("in foster")
    assert len(results) == 1
    assert results[0]["status"] == "in foster"

    # Test searching for a keyword in notes
    results = search_dogs("Has mild separation anxiety")
    assert len(results) == 1
    print(results[0])
    print (results[0]["notes"])
    assert "Has mild separation anxiety" in results[0]["notes"]

    # Test searching with an empty query
    results = search_dogs("")
    assert len(results) == 0


@mcp.tool()
def search_dogs(pup_query: str) -> list[dict]:
    """
    Search Muttville dog records by name, status, foster, or notes.

    Use this tool when the user asks questions like:
    - Which dogs need foster placement?
    - Which dogs have separation anxiety?
    - Find dogs in foster.
    - Search behavioral notes for a keyword.

    Args:
        query: Keyword or phrase to search for.

    Returns:
        A list of matching dog records.
    """
    pup_query = pup_query.strip().lower()

    if not pup_query:
        return []

    results = []

    for dog in DOGS:
        if (
            pup_query == dog["name"].lower()
            or pup_query == dog["status"].lower()
            or pup_query == dog["foster"] if not dog["foster"] else dog["foster"].lower()
            or any(pup_query == note.lower() for note in dog["notes"])
        ):
            results.append(dog)

    return results

def main():
    print("CSV-MSP-Tool initialized successfully")
    print(f"Python Version: {sys.version}")
    print("Virtual environment is fully functional.")
    test()
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()