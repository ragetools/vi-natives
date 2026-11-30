---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus
---
## _DOES_LOCAL_PLAYER_HAVE_RECENT_EVENT_A

```c
// 0x2C9322C3CB89E22B
BOOL _DOES_LOCAL_PLAYER_HAVE_RECENT_EVENT_A();
```

## Return value

## Research
```json
{
 "rva": "0x044FE520",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> bool: local player component +0x1088 flag +0x178 bit 0x02 and game-clock time since +0x158 < 86400 s (one in-game day); story000 uses it for modes 0/1 to shorten a distance-based duration; event unknown | blind second reading: _DOES_PLAYER_HAVE_RECENT_EVENT_A"
}
```
