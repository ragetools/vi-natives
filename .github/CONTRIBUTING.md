Contributing
============

Contributions are welcome. Useful things to work on:

- Naming unnamed natives (`_0x...`)
- Naming parameters and documenting what they do
- Refining parameter and return types
- Describing what a native does
- Raising the confidence of a native once you have verified it
- Naming structs, fields and enum values in `structs/structs.json`
- Reviewing open pull requests

Every pull request is checked automatically by `scripts/validate_natives.py`. Run it locally before you push:

```sh
python scripts/validate_natives.py natives/natives.json
```

Natives
-------

Every native is in `natives/natives.json`, under its namespace and keyed by its hash:

```json
{
 "ENTITY": {
  "0x6C660BB25792A0F9": {
   "name": "GET_ENTITY_COORDS",
   "aliases": ["_OLD_NAME"],
   "confidence": "verified-medium",
   "return_type": "Vector3",
   "params": [
    {"type": "Entity", "name": "entity", "description": "The entity to read."},
    {"type": "BOOL", "name": "alive", "description": ""}
   ],
   "description": "Returns the world position of an entity.",
   "return_description": "The entity coordinates.",
   "examples": "local coords = GetEntityCoords(PlayerPedId(), false)",
   "research": {"rva": "0x03C09D00", "calls": 31227, "arg_cells": 3, "return_cells": 2}
  }
 }
}
```

- Namespaces and names are in UPPER_SNAKE_CASE, e.g. `GET_ENTITY_COORDS`.
- Community names (names that do not come from the game) start with an underscore, e.g. `_SET_HELI_WAYPOINT_SPEED_MULTIPLIER`.
- Unnamed natives are called `_0x<HASH>`.
- Every key above is required except `research`. `description`, `return_description` and `examples` may be empty strings; `return_description` stays empty when `return_type` is `void`.
- Never change a hash.
- `research` is generated from rage.tools' natives list: the handler's address in the executable, how many times the game's scripts call it, the argument and return cells, and the evidence or estimate behind the name. Do not edit it by hand.
- Keep the file as the scripts write it (one-space indent, sorted by namespace and hash).

Renaming a native
-----------------

1. Change `name`.
2. Add the old name to `aliases`, so existing scripts keep working.

A native is never deleted, only renamed. The check fails if a hash disappears, or if a rename does not keep the old name in `aliases`. An alias may not be another native's current name: when two natives swap names, neither keeps the other's as an alias.

Moving a native to another namespace means moving its entry; the hash stays the same.

Renaming parameters
-------------------

Rename the parameter in `params`. Generated names (`p0`, `p1`...) are placeholders: replace them as soon as you know what the parameter is.

Changing types
--------------

Types are in C syntax: `int`, `unsigned int`, `float`, `BOOL`, `Any`, `Any*`, `Entity`, `Vector3`, `char*`, `Hash`... You may narrow a type (`Entity` to `Ped`, `int` to `Hash`) when you have checked it.

Do not add or remove parameters without proof from the game code. Argument slots follow this build's VM layout, where an `Entity` and a `Vector3` take two cells each (16 bytes); every other type takes one cell. The parameters must fill `research.arg_cells`.

Confidence
----------

`confidence` says how much a native has been checked. Generated values include:

| Value | Meaning |
|---|---|
| `verified-*` | Behaviour checked by hand |
| `corroborated` | Name confirmed by the code layout |
| `inferred-*` | Named from the code layout and signature |
| `guide` | Third-party name, not checked against the game |
| `guide-order-conflict` | Third-party name that contradicts the code layout |
| `rage.tools <method> [level]` | Named by rage.tools analysis, with the method used and its level |
| `rage.tools estimate <level>` | No name yet; rage.tools' best estimate from reading the handler |
| `unnamed` | No name yet |

When you verify a native, set it to `verified-high`, `verified-medium` or `verified-descriptive` and explain how you checked it in the pull request.

Structs
-------

`structs/structs.json` is generated from the game's parser schema and must not be edited by hand. To name a struct, field, enum or value, check that `joaat("YourName")` equals its hash exactly as spelled (this build keeps case), and open an issue or pull request with `0xHASH YourName`.

Pull requests
-------------

Keep each pull request focused on a few natives. Explain how you know what you changed:

- the test you ran (script, game build, result), or
- the code you read (address, decompiled routine), or
- the source you used.

Changes without evidence may be asked for more before they are merged.
