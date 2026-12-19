# Foodway Record

**Status: draft 0.2. Not yet stable.** Version 1.0 will follow a pilot on posts from [The African Gourmet](https://www.theafricangourmet.com).

A Foodway Record is a structured record of an African food practice that keeps what recipe formats leave out: who spoke for the practice, who taught it, and who worked for it. When any of these is missing, the record says why.

Part of the **Edible Archives** project by Ivy Newton, The African Gourmet.

## What it can record

`ea:kind` is one of: `recipe`, `ritual`, `kitchen`, `practice`, `ingredient`.

## The one rule: every fact is a claim

Every fact is either a value with its source:

```json
{ "ea:value": "women (harvest)", "ea:source": "fruits2009" }
```

or `null` with a typed absence:

```json
{ "ea:value": null, "ea:absence": { "ea:kind": "not_asked", "ea:reason": "no study times this work in Senegal" } }
```

A bare `null` fails validation. A gap in the record has to say what kind of gap it is.

## Kinds of absence

| Kind | Meaning |
| --- | --- |
| `not_asked` | No source examines it. The record never asked the question. |
| `not_recorded` | It happened, but nobody wrote it down. |
| `not_found` | Searched for and not located. It may exist. Say what was searched in `ea:searched`. |
| `lost` | Once known, now gone. Say where in `ea:lostAt`. |
| `withheld` | Kept private on purpose: sacred, family or anonymous knowledge. |
| `not_applicable` | Does not apply, such as a collective act with no single person. |

## The parts

| Part | Holds |
| --- | --- |
| `ea:standardRecord` | What existing formats already hold, such as Schema.org `prepTime` |
| `ea:authorship` | The four acts of narrative authorship: naming, technique, origin, communal meaning |
| `ea:steps` + `ea:lineage` | Who gave each step, which generation, how it was learned |
| `ea:upstreamLabor` | Who worked before the counter, how long, the cost to the body, risk, and what the work means to the workers |
| `ea:names` | Local terms; `ea:verified: true` requires a source |
| `ea:sources` | Every source, by id, with its type |

A claim with a value can carry `ea:certainty`: `measured`, `estimated`, `reported` or `illustrative`.

## Files

```
schema/foodway-record-0.2.schema.json   the format (JSON Schema 2020-12)
examples/                               example records
tools/validate.py                       checks records against the schema
```

Examples:

- `fufu.foodway.jsonld`: recipe (family placeholders marked)
- `palm-wine-libation.foodway.jsonld`: ritual
- `fire-pit-kitchen.foodway.jsonld`: kitchen
- `bissap-labor.foodway.jsonld`: upstream labor

## Check a record

```
pip install jsonschema
python tools/validate.py examples/*.jsonld
```

The validator checks the schema and confirms that every source id used in a record is listed in its `ea:sources`.

## Namespace

`ea:` = `https://chicafricanculture.github.io/foodway-record/ns#`

## How to cite

See `CITATION.cff`. Once version 1.0 is released, each version will have its own DOI on Zenodo. Cite the version you used.

## License

[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may use, share and adapt this format, including commercially, as long as you credit Ivy Newton, The African Gourmet.
