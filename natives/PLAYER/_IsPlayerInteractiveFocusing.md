---
ns: PLAYER
aliases: ["_IS_PLAYER_FREE_FOCUSING"]
confidence: verified-medium
---
## _IS_PLAYER_INTERACTIVE_FOCUSING

```c
// 0xF8F71B7DE5AE4019
BOOL _IS_PLAYER_INTERACTIVE_FOCUSING(int player);
```

Returns true while the player is holding the interactive focus / lock-on input (Right-Click / L2) on nearby NPCs or interactables.

Tested in the game on build 1.0.2.1 from a script fiber with `player = GET_PLAYER_INDEX()` (`0`):
- Returned `false` while walking around normally.
- Immediately flipped to `true` when holding focus on a street NPC (sometimes a frame before `GET_PLAYER_INTERACTION_TARGET_ENTITY` locked onto the ped), and immediately returned `false` when releasing focus.

## Parameters
* **player**: Player index from `GET_PLAYER_INDEX()`.

## Return value
`true` while the player is actively interactive-focusing, `false` otherwise.

## Examples
Detect when the player focuses on an NPC

```cpp
int player = PLAYER::GET_PLAYER_INDEX();
if (PLAYER::_IS_PLAYER_INTERACTIVE_FOCUSING(player)) {
    Entity target{};
    if (PLAYER::GET_PLAYER_INTERACTION_TARGET_ENTITY(player, &target, TRUE, TRUE)) {
        // player is focusing on target
    }
}
```

## Research
```json
{
 "rva": "0x045032B0",
 "calls": 25,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(player) -> bool: FUN_144515940 player ped -> player-info component (FUN_144da6540) +0x10E8 -> FUN_14501bb20(obj,0,1); every call site then reads GET_PLAYER_INTERACTION_TARGET_ENTITY, the RDR2 IS_PLAYER_FREE_FOCUSING pattern, but that list name sorts before IS_PLAYER_FREE_FOR_AMBIENT_TASK (0x45031A0) and is ruled out; "
}
```
