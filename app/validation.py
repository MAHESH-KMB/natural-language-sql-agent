import sqlglot
from sqlglot import exp

def validate_sql(sql: str) -> str:
    statements = sqlglot.parse(sql, read="postgres")
    if len(statements) != 1 or not isinstance(statements[0], exp.Select):
        raise ValueError("Only a single SELECT is allowed")
    tree = statements[0]
    forbidden = (exp.Insert, exp.Update, exp.Delete, exp.Create, exp.Drop, exp.Command, exp.Into, exp.Lock, exp.CTE, exp.Anonymous)
    if any(isinstance(node, forbidden) for node in tree.walk()):
        raise ValueError("Unsupported SQL operation")
    tables = list(tree.find_all(exp.Table))
    if not tables or any(t.name != "sales" or t.db not in ("", "analytics") or t.catalog for t in tables):
        raise ValueError("Only analytics.sales is allowed")
    return tree.sql(dialect="postgres")
