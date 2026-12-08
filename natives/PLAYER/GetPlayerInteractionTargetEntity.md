---
ns: PLAYER
confidence: verified-medium
---
## GET_PLAYER_INTERACTION_TARGET_ENTITY

```c
// 0x3CD0DB1EC11E0857
BOOL GET_PLAYER_INTERACTION_TARGET_ENTITY(int player, Any* outEntity, BOOL p2, BOOL p3);
```

Writes the 16-byte `Entity` reference of the NPC/entity the player is currently focused on for interaction into `outEntity` and returns true if one is targeted.

Tested in the game on build 1.0.2.1 from a script fiber with `player = GET_PLAYER_INDEX()` (`0`) and a 16-byte `Entity` output buffer:
- Returned `false` (leaving `outEntity` zeroed) when not focusing on an NPC.
- While holding interactive focus on multiple street NPCs, returned `true` and wrote a valid 16-byte `Entity` script reference (e.g. `{0x285E636A769A0EA4, 0x0002024E6B185092}`) that worked directly with `HUD::_UI_PROMPT_CONTEXT_SET_ENTITY`.
- Both `(player, &ent, TRUE, TRUE)` and `(player, &ent, FALSE, FALSE)` returned the same focused pedestrian entity.

## Parameters
* **player**: Player index from `GET_PLAYER_INDEX()`.
* **outEntity**: Pointer to a 16-byte (2-cell) `Entity` output variable that receives the targeted entity reference.
* **p2**: Unknown boolean filter flag (both `true` and `false` return focused street peds).
* **p3**: Unknown boolean filter flag (both `true` and `false` return focused street peds).

## Return value
`true` if an interaction target entity was written to `outEntity`, `false` otherwise.

## Examples
Get the NPC the player is focusing on

```cpp
Entity npc{};
if (PLAYER::GET_PLAYER_INTERACTION_TARGET_ENTITY(PLAYER::GET_PLAYER_INDEX(), &npc, TRUE, TRUE)) {
    // use npc
}
```

## Research
```json
{
 "rva": "0x04501370",
 "calls": 32,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "hash identity: GTA VI hash = swapped+inverted rdr3 hash 0x3EE1F7A8C32F24E1 (GET_PLAYER_INTERACTION_TARGET_ENTITY)"
}
```
