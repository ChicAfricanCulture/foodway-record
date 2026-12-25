# Foodway Record

**Status: draft 0.5. Not yet stable.** Version 1.0 will follow a pilot on posts from [The African Gourmet](https://www.theafricangourmet.com).

Why this exists: SARAH

A Foodway Record is a structured record of an African food practice that keeps what recipe formats leave out: who spoke for the practice, who taught it, and who worked for it. When any of these is missing, the record says why.

Part of the **SARAH** project by Ivy Newton, The African Gourmet.

## What it can record

`ea:kind` is one of: `recipe`, `ritual`, `kitchen`, `practice`, `ingredient`.

## The one rule: every fact is a claim

Every fact is either a value with its source:

```json
{ "ea:value": "women (harvest)", "ea:source": "fruits2009" }
```

or `null` with a typed absence:

```json
{ "ea:value": null, "ea:absence": { "ea:absenceKind": "not_asked", "ea:reason": "no study times this work in Senegal" } }
```

A bare `null` fails validation. A gap in the record has to say what kind of gap it is.

## Kinds of absence (`ea:absenceKind`)

| Kind | Meaning |
| --- | --- |
| `not_asked` | No source examines it. The record never asked the question. |
| `not_recorded` | It happened, but nobody wrote it down. |
| `not_found` | Searched for and not located. It may exist. Say what was searched in `ea:searched`. |
| `lost` | Once known, now gone. Say where in `ea:lostAt`. |
| `withheld` | Kept private on purpose: sacred, family or anonymous knowledge. |
| `not_applicable` | Does not apply, such as a collective act with no single person. |
| `prohibited` | The rules in this place do not allow it. |
| `not_known_here` | It is here, but the knowledge of it as food did not reach the person making the record. Others may know it. |

## The parts

| Part | Holds |
| --- | --- |
| `ea:standardRecord` | What existing formats already hold, such as Schema.org `prepTime` |
| `ea:authorship` | The four acts of narrative authorship: naming, technique, origin, communal meaning |
| `ea:steps` + `ea:lineage` | Who gave each step, which generation, how it was learned |
| `ea:senses` | What people saw, smelled, tasted, felt and heard, what it told them, and who noticed. All five senses, or a stated gap |
| `ea:season` | When the food is gathered or eaten, where, and why then. Sources that disagree can both be kept |
| `ea:byPlace` | What the same plant is in each place: `food` or `unfood`, whether the dish can be made there, and why not |
| `ea:upstreamLabor` | Who worked before the counter, how long, the cost to the body, risk, and what the work means to the workers |
| `ea:names` | Local terms; `ea:verified: true` requires a source |
| `ea:corrections` | Claims checked and found wrong, including in the author's own post, and what to do about them |
| `ea:sources` | Every source, by id, with its type |

In a lineage, `ea:learnedBy` is one of: `taught`, `watched`, `alongside` (hands-on, working beside the teacher), `corrected`, `documented`, `unknown`.

A claim with a value can carry `ea:certainty`: `measured`, `estimated`, `reported` or `illustrative`.

## Files

```
schema/foodway-record-0.5.schema.json   the format (JSON Schema 2020-12)
ns.html                                 the list of terms
examples/                               example records
tools/validate.py                       checks records against the schema
```

Examples:

- `ugali.foodway.jsonld`: recipe, with the five senses
- `smiley.foodway.jsonld`: recipe, with the five senses and the work behind it
- `desert-date.foodway.jsonld`: ingredient, with the five senses and four calendars that disagree
- `fufu.foodway.jsonld`: recipe
- `winged-yam-fufu.foodway.jsonld`: a recipe that cannot be made where the author lives
- `shea-butter.foodway.jsonld`: ingredient
- `palm-wine-libation.foodway.jsonld`: ritual
- `fire-pit-kitchen.foodway.jsonld`: kitchen
- `bissap-labor.foodway.jsonld`: upstream labor
- `fufu-family-template.foodway.jsonld`: a template for family lineage (placeholders marked)

## Check a record

```
pip install jsonschema
python tools/validate.py examples/*.jsonld
```

The validator checks each record against the version it says it uses, and confirms that every source id used in a record is listed in its `ea:sources`.

## Namespace

`ea:` = `https://chicafricanculture.github.io/foodway-record/ns#`

## How to cite

See `CITATION.cff`. Once version 1.0 is released, each version will have its own DOI on Zenodo. Cite the version you used.

## License

[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may use, share and adapt this format, including commercially, as long as you credit Ivy Newton, The African Gourmet.
