---
ns: PLAYER
confidence: verified-medium
---
## GET_PLAYER_INDEX

```c
// 0x26A8372BB81C7A4F
int GET_PLAYER_INDEX();
```

Returns the local player's index (`0` in single-player) for passing to `PLAYER` natives such as `_IS_PLAYER_INTERACTIVE_FOCUSING`, `GET_PLAYER_INTERACTION_TARGET_ENTITY`, and `GET_PLAYER_TARGET_ENTITY`.

Tested in the game on build 1.0.2.1 from a script fiber: consistently returned `0` and worked as the `player` index for interactive NPC focus and targeting queries.

## Return value
The local player index (`0` in single-player).

## Examples
Query the NPC the local player is focusing on

```cpp
int player = PLAYER::GET_PLAYER_INDEX();
if (PLAYER::_IS_PLAYER_INTERACTIVE_FOCUSING(player)) {
    Entity npc{};
    if (PLAYER::GET_PLAYER_INTERACTION_TARGET_ENTITY(player, &npc, TRUE, TRUE)) {
        // npc holds the focused ped's 16-byte Entity reference
    }
}
```

## Research
```json
{
 "rva": "0x04501320",
 "calls": 10235,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "hash identity: GTA VI hash = swapped+inverted rdr3 hash 0x47E385B0D957C8D4 (GET_PLAYER_INDEX)"
}
```
