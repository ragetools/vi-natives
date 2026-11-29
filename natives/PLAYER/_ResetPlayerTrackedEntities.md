---
ns: PLAYER
confidence: rage.tools estimate low
---
## _RESET_PLAYER_TRACKED_ENTITIES

```c
// 0x5BAF165C48306867
void _RESET_PLAYER_TRACKED_ENTITIES();
```

## Research
```json
{
 "rva": "0x03E8F970",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_RESET_PLAYER_TRACKED_ENTITIES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> void: 145946df0 on *(DAT_14a9ec5b0+0x18) clears every 0x10-byte entry's registered entity reference (144fdb1c0(entry, 0)), zeroes the count, then 145946e50 / 145946e80 release two more buffers and DAT_149276c7c = 0; scripts call it on respawn after _REMOVE_ALL_PROJECTILES_OWNED_BY_PED(player), guarded by a script flag; what the list holds is unread"
}
```
