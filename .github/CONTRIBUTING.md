Contributing
============

Contributions are welcome. Useful things to work on:

- Naming unnamed natives (`_0x...`)
- Naming parameters and documenting what they do
- Refining parameter and return types
- Describing what a native does
- Raising the confidence of a native once you have verified it
- Reviewing open pull requests

Every pull request is checked automatically by `scripts/validate_natives.py`. Run it locally before you push:

```sh
python scripts/validate_natives.py natives
```

File layout
-----------

One native per file, in `natives/<NAMESPACE>/<FileName>.md`.

- Native names are in UPPER_SNAKE_CASE, e.g. `GET_ENTITY_COORDS`.
- File names are the name in PascalCase, e.g. `GetEntityCoords.md`.
- Community names (names that do not come from the game) start with an underscore, e.g. `_SET_HELI_WAYPOINT_SPEED_MULTIPLIER` in `_SetHeliWaypointSpeedMultiplier.md`.
- Unnamed natives are called `_0x<HASH>` and live in `N_0x<hash in lowercase>.md`.

Example
-------

~~~
---
ns: ENTITY
aliases: ["_OLD_NAME"]
confidence: verified-medium
---
## GET_ENTITY_COORDS

```c
// 0x6C660BB25792A0F9
Vector3 GET_ENTITY_COORDS(Entity entity, BOOL alive);
```

Returns the world position of an entity.

## Parameters
* **entity**: The entity to read.
* **alive**: 

## Return value
The entity coordinates.

## Examples
```lua
local coords = GetEntityCoords(PlayerPedId(), false)
```
~~~

- The front matter holds `ns` (the folder name), `confidence`, and optionally `aliases`. No other keys.
- The ```` ```c ```` block holds exactly two lines: `// <hash>` and the signature. Never change the hash.
- The description goes between the code block and the sections. Do not code-fence it, and use `###` for headings inside it.
- Allowed sections, in this order: `## Parameters`, `## Return value`, `## Examples`.
- `## Parameters` lists every parameter of the signature, in the same order, with the same names. Leave it out when the native takes no parameter.
- Leave `## Return value` out when the native returns `void`.

Renaming a native
-----------------

1. Rename the heading and the name in the signature.
2. Rename the file to match.
3. Add the old name to `aliases`, so existing scripts keep working.

A native is never deleted, only renamed. The check fails if a hash disappears, or if a rename does not keep the old name in `aliases`.

Renaming parameters
-------------------

Rename the parameter in the signature and in `## Parameters`. Generated names (`p0`, `p1`...) are placeholders: replace them as soon as you know what the parameter is.

Changing types
--------------

Types are in C syntax: `int`, `unsigned int`, `float`, `BOOL`, `Any`, `Any*`, `Entity`, `Vector3`, `char*`, `Hash`... You may narrow a type (`Entity` to `Ped`, `int` to `Hash`) when you have checked it.

Do not add or remove parameters without proof from the game code. Argument slots follow this build's VM layout, where an `Entity` and a `Vector3` take two cells each (16 bytes); every other type takes one cell.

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
| `unnamed` | No name yet |

When you verify a native, set it to `verified-high`, `verified-medium` or `verified-descriptive` and explain how you checked it in the pull request.

Pull requests
-------------

Keep each pull request focused on a few natives. Explain how you know what you changed:

- the test you ran (script, game build, result), or
- the code you read (address, decompiled routine), or
- the source you used.

Changes without evidence may be asked for more before they are merged.
