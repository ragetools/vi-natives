---
ns: PLAYER
confidence: verified-medium
---
## GET_PLAYER_TARGET_ENTITY

```c
// 0x6637598F5199C222
BOOL GET_PLAYER_TARGET_ENTITY(int player, Any* outEntity);
```

Writes the 16-byte `Entity` reference of the entity the player is currently targeting or focusing on into `outEntity` and returns true if an entity is targeted.

Tested in the game on build 1.0.2.1 from a script fiber with `player = GET_PLAYER_INDEX()` (`0`) and a 16-byte `Entity` output buffer:
- Returned `false` when not targeting or focusing on an entity.
- While focusing on street NPCs, returned `true` and wrote the exact same 16-byte `Entity` reference as `GET_PLAYER_INTERACTION_TARGET_ENTITY` (e.g. `{0x285E636A769A0EA4, 0x0002024E6B185092}`), returning to `false` as soon as focus was released.

## Parameters
* **player**: Player index from `GET_PLAYER_INDEX()`.
* **outEntity**: Pointer to a 16-byte (2-cell) `Entity` output variable that receives the targeted entity reference.

## Return value
`true` if a targeted entity was written to `outEntity`, `false` otherwise.

## Examples
Read the player's currently targeted entity

```cpp
Entity target{};
if (PLAYER::GET_PLAYER_TARGET_ENTITY(PLAYER::GET_PLAYER_INDEX(), &target)) {
    // target is valid
}
```

## Research
```json
{
 "rva": "0x045014D0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "hash identity: GTA VI hash = swapped+inverted rdr3 hash 0xAE663DDD99C8A670 (GET_PLAYER_TARGET_ENTITY)"
}
```
