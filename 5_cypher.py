import os

from dotenv import load_dotenv
from langchain_neo4j import Neo4jGraph

load_dotenv()

URI = os.getenv("NEO4J_URI")
USERNAME = os.getenv("NEO4J_USERNAME")
PASSWORD = os.getenv("NEO4J_PASSWORD")
DATABASE = os.getenv("NEO4J_DATABASE")

graph = Neo4jGraph(
    url=URI,
    username=USERNAME,
    password=PASSWORD,
    database=DATABASE
)

# graph.query(
#      """
#     MATCH (improve:Project {id: "장애율 개선 프로젝트"})
#     MATCH (team:Team)
#     WHERE team.id IN ["보안팀",	"플랫폼팀"]
#     MERGE (team)-[:COLLABORATES_ON]->(improve)
#     """
# )
graph.query(
    """
    MATCH (refactor:Project	{id: "결제 시스템 리팩터링"})
    MATCH (team:Team)
    WHERE team.id IN ["보안팀",	"플랫폼팀"]
    MATCH (team)-[old]->(refactor)
    DELETE old
    """
)