# Changelog

From version 0.4 on, each entry says why a term was added, as well as what was added.

## 0.6.0 (draft, 2026-12-26)

**Why:** The format was too long and repetitive for someone who simply wants to write down a dish. The author's stress test with her essay on orphanage foodways, "The Foodways We Didn't Think to Document: What Children in Orphanages Actually Eat", also showed that the format had no clear place for the words of children who eat the food, for comparisons between home and an institution or between households, or for people who give the same meal different meanings.

**What:**

- Added a top-level `ea:lineage`, written once for the whole record. Steps inherit it unless they have their own. A step now needs only `text`; `ea:position` and `ea:lineage` are optional.
- Clarified `ea:generation`: 0 = the cook themselves; 1 = the person who taught the cook; 2 = that person's teacher; and so on.
- Added `improvised`, `institutional` and `peer` to `ea:learnedBy`. `peer` includes learning from older children on a kitchen rota.
- Added `ea:setting`, for one or more settings.
- Added `ea:voices`, so children, eaters and others are sources even when they did not teach the dish.
- Added `ea:comparedTo`, for home and institution, and for variations between households.
- `ea:authorship` needs at least one act, and each act can hold several claims that disagree.
- `ea:senses` needs at least one sense. Researchers can still record all five with explicit absences.
- Added `ea:consent` and `ea:people`, with `ea:personRef` linking a lineage to a person whose names changed across records.
- Added `builder.html`, a fill-in form that builds a full 0.6 record.
- New examples: a minimal recipe, and orphanage posho, the first 0.6 pilot.
- The validator checks person and step links in 0.6 records. Earlier records stay valid.

## 0.5.0 (draft, 2026-12-24)

**Why:** The author's recipe posts have a table of the five senses, but the format had no place for smell, taste, touch, sound or sight. A cook often knows food is ready by its smell, and that knowledge was being left out of the record.

**What:**

- Added `ea:senses`, with `ea:sight`, `ea:smell`, `ea:taste`, `ea:touch` and `ea:sound`. All five must be there when the part is used, so a sense nobody wrote down shows as a gap.
- Each observation holds what was noticed (`ea:notice`), what it tells the cook (`ea:tells`), who noticed it (`ea:noticedBy`), and what was being sensed (`ea:of`) when that is not the finished dish.
- Ugali is the first record to use it. Its sound is recorded as `not_found`.
- Added `ea:season`: when a food is gathered or eaten, where, and why then. Building the desert date record showed there was no place for it, and four sources gave four different calendars.
- New examples: smiley and desert date.
- The validator now checks each record against the version it says it uses, so older records stay valid.

## 0.4.0 (draft, 2026-12-21)

**Why:** On December 21, 2026, the author compared two vines in her South Florida yard. She had thought both were poisonous weeds. One appears to be winged yam (*Dioscorea alata*), a food in West Africa and a prohibited plant in Florida. The format had no word for a food that is present but not allowed, or present but not known to the person standing beside it. The plant is not yet confirmed by an expert. If it turns out to be something else, that will be recorded here.

**What:**

- Two new kinds of absence: `prohibited` (the rules here do not allow it) and `not_known_here` (it is present, but the knowledge of it as food did not reach the person making the record).
- Added `ea:byPlace`: what the same plant or practice is in different places. Each place has `ea:foodStatus` (`food` or `unfood`), `ea:canBeMade`, and `ea:whyNot` when it cannot be made.
- Steps can carry `ea:where`, so directions can differ by place.
- New example: a winged yam fufu that cannot be made in South Florida.

## 0.3.0 (draft, 2026-12-19)

- Renamed the kind of absence from `ea:kind` to `ea:absenceKind`, so `ea:kind` only means the kind of record.
- Added `alongside` to `ea:learnedBy`: learned hands-on, working beside the teacher.
- Added `ea:corrections`, for claims a record checks and finds wrong, including in the author's own post.
- Ugali and fufu lineage: learned from the author's aunt, hands-on.
- The 60-80% claim on the ugali and shea pages is recorded as a correction (remove).

## 0.2.0 (draft, 2026-12-19)

- Renamed from "Edible Archives recipe" to Foodway Record. A record can be a recipe, ritual, kitchen, practice or ingredient.
- Every fact is a claim: a value with its source, or null with a typed absence. A bare null fails validation.
- Six kinds of absence: not_asked, not_recorded, not_found, lost, withheld, not_applicable.
- Added upstream labor (who, time, cost to the body, risk, context, meaning to the workers).
- Authorship holds the four acts: naming, technique, origin, communal meaning.
- Local terms marked verified must cite a source.
- Example records: ugali, fufu, shea butter, palm wine libation, fire pit kitchen, bissap labor, and a family-lineage template.

## 0.1.0 (2026-12-19)

- First draft: per-step lineage and absence notes on a Schema.org Recipe.

Version 1.0.0 will be released after the pilot posts are encoded and the format is revised.
