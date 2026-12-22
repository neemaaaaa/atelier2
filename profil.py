import sys
import pandas as pd

from pipeline.store import connect

pd.set_option("display.width", 160)

con = connect()


def show(title, sql):
    if sys.argv[1:] and title.split(".")[0] not in sys.argv[1:]:
        return

    print(f"\n{title}")
    print(con.execute(sql).fetchdf().to_string(index=False))


show("1. Volume par source", """
    SELECT
        _source AS source,
        count(*) AS lignes,
        count(DISTINCT series_id) AS series,
        min(period) AS debut,
        max(period) AS fin
    FROM brut.observations
    GROUP BY _source
    ORDER BY _source
""")


show("2. Statistiques descriptives", """
    SUMMARIZE
    SELECT *
    FROM brut.observations
""")
show("3. Unités", """
    SELECT
        _source AS source,
        unit,
        count(*) AS lignes
    FROM brut.observations
    GROUP BY ALL
    ORDER BY 1, 2
""")

show("4. Codes devise", """
    SELECT
        series_id,
        unit,
        count(*) AS lignes
    FROM brut.observations
    WHERE series_id LIKE 'FX_%'
    GROUP BY ALL
    ORDER BY 1
""")
show("5. Cours suspects", """
    WITH cours AS (
        SELECT
            series_id,
            period,
            value,
            lag(value) OVER (
                PARTITION BY series_id
                ORDER BY period
            ) AS precedent
        FROM brut.observations
        WHERE series_id LIKE 'FX_%'
    )
    SELECT *
    FROM cours
    WHERE value <= 0
       OR abs(value / NULLIF(precedent, 0) - 1) > 0.05
    ORDER BY period
""")

show("6. Doublons et révisions", """
    SELECT
        series_id,
        period,
        count(*) AS nombre,
        list(value) AS valeurs
    FROM brut.observations
    GROUP BY series_id, period
    HAVING count(*) > 1
    ORDER BY period
""")

con.close()