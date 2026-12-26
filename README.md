# Foodway Record

**Status: draft 0.6. Not yet stable.** Version 1.0 will follow a pilot on posts from [The African Gourmet](https://www.theafricangourmet.com).

Why this exists: SARAH

A Foodway Record is a structured record of an African food practice that keeps what recipe formats leave out: who spoke for the practice, who taught it, and who worked for it. When any of these is missing, the record says why.

Part of the **SARAH** project by Ivy Newton, The African Gourmet.

## Create your first record in 5 minutes

1. Open the [Foodway Record builder](https://chicafricanculture.github.io/foodway-record/builder.html) ([builder.html](builder.html)). You can also download that file and open it in a browser without an internet connection.
2. Enter the dish or practice, where it happens, and who told you about it. Say once who taught it, then add the steps you know.
3. Tick **Missing / don't know** wherever a fact is missing, and choose why. Open the optional sections only if you need them.
4. Read the plain-English preview and download your .foodway.jsonld file. The form fills in the technical fields and saves the full Foodway Record format. Nothing you enter is uploaded.

To try it first, choose **Load simple starter** or **Load sample (Kampala orphanage posho)** in the builder.

Here is the same starter record as a file. It is an illustrative example. The three steps all use the one lineage at the top.

```json
{
  "@context": {"@vocab": "https://schema.org/", "ea": "https://chicafricanculture.github.io/foodway-record/ns#"},
  "@type": "ea:Foodway",
  "ea:schemaVersion": "0.6",
  "ea:kind": "recipe",
  "name": "Mandazi",
  "description": "An illustrative record of small fried breads.",
  "ea:setting": "household",
  "ea:place": {"ea:value": null, "ea:absence": {"ea:absenceKind": "not_known_here", "ea:reason": "The person recording this was never told where the family recipe began."}},
  "ea:lineage": [
    {
      "ea:person": {"ea:value": "Aunt Mary", "ea:source": "recorder", "ea:certainty": "illustrative"},
      "ea:relation": "aunt",
      "ea:generation": {"ea:value": 1, "ea:source": "recorder", "ea:certainty": "illustrative"},
      "ea:learnedBy": "alongside"
    }
  ],
  "ea:steps": [
    {"text": "Mix the flour, sugar, coconut milk and baking powder into a soft dough."},
    {"text": "Roll out the dough and cut it into triangles."},
    {
      "text": "Fry the triangles, turning them once.",
      "ea:cue": {"ea:value": "The outside is golden brown.", "ea:source": "recorder", "ea:certainty": "illustrative"}
    }
  ],
  "ea:sources": [
    {"ea:id": "recorder", "ea:citation": "Illustrative example for Foodway Record 0.6; not a real person's account.", "ea:sourceType": "author"}
  ]
}
```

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
| `ea:authorship` | The four acts of narrative authorship: naming, technique, origin, communal meaning. Record one or more acts; each can hold several claims when people disagree |
| `ea:lineage` | Who gave the practice, which generation, how it was learned. Write it once at the top of the record |
| `ea:steps` | The steps, in order. Only `text` is required. A step can have its own `ea:lineage` when it came from someone else |
| `ea:setting` | Where the practice happens: one setting or a list, such as household, orphanage or school |
| `ea:voices` | What children, eaters, cooks, staff and others said about the food |
| `ea:comparedTo` | How the practice compares with another setting, time or household, and why it stayed the same or changed |
| `ea:consent` | Permission to share the record and the words of the people in it |
| `ea:people` | People and their other names: maiden names, nicknames and spellings in records |
| `ea:senses` | What people saw, smelled, tasted, felt and heard, what it told them, and who noticed. Record only the senses observed, or record all five with stated gaps |
| `ea:season` | When the food is gathered or eaten, where, and why then. Sources that disagree can both be kept |
| `ea:byPlace` | What the same plant is in each place: `food` or `unfood`, whether the dish can be made there, and why not |
| `ea:upstreamLabor` | Who worked before the counter, how long, the cost to the body, risk, and what the work means to the workers |
| `ea:names` | Local terms; `ea:verified: true` requires a source |
| `ea:corrections` | Claims checked and found wrong, including in the author's own post, and what to do about them |
| `ea:sources` | Every source, by id, with its type |

## Who taught it

In version 0.6, `ea:generation` counts back from the **cook**, not from the person recording: `0` = the cook themselves; `1` = the person who taught the cook; `2` = that person's teacher; and so on. It is still a claim, so it can also be a typed absence.

A step without its own `ea:lineage` inherits the record's top-level `ea:lineage`. A step with its own lineage uses that lineage instead. If a step has no `ea:position`, its place in the list gives its order. The builder numbers steps automatically.

In a lineage, `ea:learnedBy` is one of:

- `taught`: told or shown on purpose.
- `watched`: learned by observing.
- `alongside`: learned hands-on, working beside the teacher.
- `corrected`: learned by being corrected.
- `improvised`: worked out by trial and adaptation.
- `institutional`: absorbed from an institutional routine or staff.
- `peer`: learned from peers or older children, such as on a kitchen rota.
- `documented`: known from a written or recorded source.
- `unknown`: not known.

## Settings, voices and comparisons

`ea:setting` is one of, or a list of: `household`, `school`, `orphanage`, `foster_home`, `camp`, `street`, `market`, `community`, `ceremonial`, `institution`, `other`.

Each entry in `ea:voices` needs `ea:role` (`child`, `eater`, `cook`, `caregiver`, `staff`, `vendor`, `elder`, `observer`, `other`) and `ea:quote`. It can also name the speaker in `ea:speaker`, say what the words are about in `ea:about`, and point to a step with `ea:stepPosition`. When the words are reported rather than quoted exactly, say so in the claim's `ea:note`.

Each entry in `ea:comparedTo` needs `ea:baseline` (what the food is compared with) and `ea:comparison` (what matches or changed). Add `ea:intent` for the stated reason. If nobody compared an institution's food with food at home, record `ea:comparison` as `not_asked`. The same part can compare two households' versions of a dish.

## Consent and people's names

`ea:consent` needs `ea:permission`: `public_named`, `public_anonymous`, `community_only`, `restricted` or `unknown`. It can add `ea:grantedBy`, `ea:date` and `ea:note`. No consent entry does not mean permission was given. This field records permission; it does not itself restrict access to a file.

Each person in `ea:people` has an `ea:id` and `ea:preferredName`, and can have `ea:otherNames`, `ea:relation` and `ea:note`. A lineage link can point to that person with `ea:personRef`.

## Senses and authorship

In version 0.6, `ea:senses` and `ea:authorship` each need at least one entry when used. Leaving an entry out means only that it was not included in this record. To say deliberately why something is missing, record a typed absence. Each act of authorship can hold one claim or a list of claims, each with its own source.

A claim with a value can carry `ea:certainty`: `measured`, `estimated`, `reported` or `illustrative`.

## Files

```
schema/foodway-record-0.6.schema.json   the format (JSON Schema 2020-12)
builder.html                            fill-in form that builds a record
ns.html                                 the list of terms
examples/                               example records
tools/validate.py                       checks records against the schema
```

Examples:

- `minimal-recipe.foodway.jsonld`: a short, illustrative starter record (0.6)
- `orphanage-posho.foodway.jsonld`: the first 0.6 pilot, posho and beans in Kampala children's homes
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

The validator checks each record against the version it says it uses, and confirms that every source id used in a record is listed in its `ea:sources`. For 0.6 records it also checks links to people and steps. Earlier records remain valid under their own versions.

To check the records produced by the builder (requires Node.js):

```
python tools/test_builder.py
```

## How to contribute or suggest a term

Foodway Record is open for others to use and improve. You do not need to know how to code.

- **Suggest a term or describe a gap:** open an issue on [GitHub](https://github.com/ChicAfricanCulture/foodway-record/issues). Describe the food practice in plain words, say what you could not record, and suggest a term if you have one.
- **Share a record:** attach a `.foodway.jsonld` file made with the builder to an issue, or propose a change with a pull request. Add a short note saying where the record comes from.
- **Protect people's privacy:** share only what the people involved agreed to make public. Remove private names and details before posting.

New terms and changes are recorded in [CHANGELOG.md](CHANGELOG.md), with the reason for each change.

## Namespace

`ea:` = `https://chicafricanculture.github.io/foodway-record/ns#`

## How to cite

See `CITATION.cff`. Once version 1.0 is released, each version will have its own DOI on Zenodo. Cite the version you used.

## License

[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may use, share and adapt this format, including commercially, as long as you credit Ivy Newton, The African Gourmet.
