# vi-natives

GTA VI script natives and parser structs, for build `xboxsx-930` (Xbox Series 1.0.2.1).

## Natives

[natives/](natives): one Markdown file per native, in a folder per namespace (`natives/ENTITY/GetEntityCoords.md`),
with its hash, name, aliases, confidence, signature and descriptions. Each native's `## Research` holds what rage.tools
measured: the handler's address in the executable, how many times the scripts call it, its argument and return
cells, and the evidence or estimate behind its name. [CONTRIBUTING](.github/CONTRIBUTING.md) says how to name or
correct one.

Every native carries a name. `confidence` says what it rests on: a name proven by its hash (`rage.tools hash-proven`:
the GTA VI hash is the GTA V or RDR2 hash with its 32-bit halves swapped and every bit inverted), a name checked
against the game or the code layout (`verified-*`, `corroborated`), one read from the decompiled handler and its script call sites (`rage.tools exe-*`),
or, for natives no source names, rage.tools' best estimate (`rage.tools estimate low`), a guess at what the handler
does. Parameter types follow the handler: where rage.tools' list has no typed signature of its own, they are the
binary typing of [modpapi/scripthook-vi](https://github.com/modpapi/scripthook-vi)'s NativeDB
([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), types only.

Every push to `main` also publishes them as one JSON file, `{NAMESPACE: {hash: {name, aliases, confidence,
return_type, params, description, return_description, examples, research}}}`, on the `dist` branch:
[natives.json](https://raw.githubusercontent.com/ragetools/vi-natives/dist/natives.json).

## Structs and enums

The [zone rule table](natives/PLAYER/_IsPlayerTransientFlagSet.md#zone-rules) lists the 87 zone rules of enum
`0xD4B5CA29`, what each one does and how to use them in your own area.

The game's parser structures and enums, keyed by hash, as the
[rage::par dump](https://cfx.su/ragepar.html?game=gta6&build=1.0.2.1) states them, with every name recovered so
far. Each game build has its own file, named by its number: [structs/b930.json](structs/b930.json) and
[enums/b930.json](enums/b930.json) for `xboxsx-930`. [structs/latest.json](structs/latest.json) and
[enums/latest.json](enums/latest.json) are symlinks to the latest build's files. Read through
raw.githubusercontent.com, a symlink's body is its target's file name (`b930.json`), not the data.

```json
{
 "build": "xboxsx-930",
 "structs": {
  "0x453AC8FD": {"name": "rage__fwEntityDef", "size": 128, "align": 16, "base": null, "fields": [
   {"name": "id", "hash": "0x1B60404D", "offset": 8, "size": 8, "align": 8, "type": "guid", "kind": "GUID", "subtype": "_0xDF7EBE85"}
  ]}
 }
}
```

```json
{
 "build": "xboxsx-930",
 "enums": {
  "0x...": {"name": "...", "values": [{"name": "...", "hash": "0x...", "value": 0}]}
 }
}
```

- The game stores most names as 32-bit joaat hashes of the name as spelled (case kept). A name is either one the
  executable carries in clear or one whose hash matches; the rest stay `null`.
- `__` in a name is the C++ `::` scope: `rage__fwEntityDef` is `rage::fwEntityDef`, `CTaskCombat__Tunables` the
  `Tunables` nested in `CTaskCombat`.
- `base` is the struct it derives from (a name, or a hash when unnamed). A field's `type` is the dump's
  declaration with referenced structs and enums named where known; `kind` and `subtype` are the parser's member
  type.

## Rebuilding

```sh
python scripts/update_natives.py <natives-gta6-merged.json> natives
python scripts/update_signatures.py <natives-gta6-merged.json> natives   # types placeholder signatures
python scripts/build_structs.py <par-tree.json> <names.tsv> xboxsx-930   # writes b930.json, repoints the symlinks
python scripts/validate_natives.py natives
```
