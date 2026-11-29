"""Extract dated CNMH military cases and UCDP fatal events for Sri Lanka."""

import argparse
import json
from pathlib import Path
from zipfile import ZipFile

import pandas as pd


CNMH_SIDES = {
    "FUERZAS ARMADAS ESTATALES": "state",
    "GRUPOS ARMADOS ORGANIZADOS": "organized_armed_group",
}
UCDP_COLUMNS = [
    "id", "relid", "type_of_violence", "conflict_new_id", "conflict_name", "dyad_new_id",
    "dyad_name", "side_a_new_id", "side_a", "side_b_new_id", "side_b", "country",
    "where_prec", "where_coordinates", "where_description", "adm_1", "adm_2",
    "latitude", "longitude", "event_clarity", "date_prec", "date_start", "date_end",
    "deaths_a", "deaths_b", "deaths_civilians", "deaths_unknown", "best", "high", "low",
    "source_article", "source_office", "source_date", "source_headline", "source_original",
]


def colombia(path):
    data = pd.read_csv(path, dtype={"source_id": str, "municipality_dane": str}, low_memory=False)
    cases = data.loc[data["source"].eq("casos-acciones-belicas.xlsx")].copy()
    dates = pd.to_datetime(cases["date"], format="%Y-%m-%d", errors="coerce")
    municipality = cases["municipality_dane"].str.fullmatch(r"\d{5}", na=False)
    municipality &= ~cases["municipality_dane"].str.endswith("000", na=False)
    located = cases.loc[dates.notna() & cases["date_precision"].eq("day") & municipality].copy()
    located = located.rename(columns={"actor_context": "initiative_reported"})
    located["initiative_side"] = located["initiative_reported"].map(CNMH_SIDES)
    located = located.sort_values(["date", "municipality_dane", "incident_id"])
    if not located["incident_id"].is_unique:
        raise ValueError("Repeated CNMH case IDs")
    return located, {
        "military_case_rows": len(cases),
        "exact_day_and_municipality": len(located),
        "source_initiative_side": located["initiative_side"].fillna("unassigned").value_counts().to_dict(),
        "first_date": located["date"].min(),
        "last_date": located["date"].max(),
    }


def sri_lanka(path):
    with ZipFile(path) as archive, archive.open("GEDEvent_v26_1.csv") as raw:
        reader = pd.read_csv(raw, usecols=UCDP_COLUMNS, chunksize=100_000, low_memory=False)
        country = pd.concat([chunk.loc[chunk["country"].eq("Sri Lanka")] for chunk in reader])
    start = pd.to_datetime(country["date_start"], errors="raise").dt.strftime("%Y-%m-%d")
    end = pd.to_datetime(country["date_end"], errors="raise").dt.strftime("%Y-%m-%d")
    data = country.loc[country["date_prec"].eq(1) & start.eq(end)].copy()
    data["date"] = start.loc[data.index]
    data = data.drop(columns=["date_start", "date_end"]).sort_values(["date", "id"])
    if not data["id"].is_unique:
        raise ValueError("Repeated UCDP event IDs")
    return data, {
        "sri_lanka_source_rows": len(country),
        "exact_day_events": len(data),
        "first_date": data["date"].min(),
        "last_date": data["date"].max(),
        "violence_type_counts": data["type_of_violence"].value_counts().sort_index().to_dict(),
        "state_ltte_state_based_events": int(
            (data["type_of_violence"].eq(1) & data["side_a"].eq("Government of Sri Lanka") & data["side_b"].eq("LTTE")).sum()
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cnmh_tidy_csv", type=Path)
    parser.add_argument("ucdp_zip", type=Path)
    parser.add_argument("output_directory", type=Path)
    args = parser.parse_args()
    args.output_directory.mkdir(parents=True, exist_ok=True)
    summary = {}
    for name, build, source in [
        ("colombia-cnmh-dated-military-cases", colombia, args.cnmh_tidy_csv),
        ("sri-lanka-ucdp-dated-fatal-events", sri_lanka, args.ucdp_zip),
    ]:
        table, summary[name] = build(source)
        table.to_csv(args.output_directory / f"{name}.csv.gz", index=False)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
