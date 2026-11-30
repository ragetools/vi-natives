---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus
---
## _DOES_LOCAL_PLAYER_HAVE_RECENT_EVENT_B

```c
// 0xCDF221B2A7A3610B
BOOL _DOES_LOCAL_PLAYER_HAVE_RECENT_EVENT_B();
```

## Return value

## Research
```json
{
 "rva": "0x044FE570",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> bool: same component +0x1088 flag +0x178 bit 0x01 and time since +0x138 < 86400 s of the game clock; twin of 0x2C93 used for modes 2/3 at the same story000 call site; event unknown | blind second reading: _DOES_PLAYER_HAVE_RECENT_EVENT_B"
}
```
