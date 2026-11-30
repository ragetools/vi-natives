---
ns: MISC
aliases: ["SCENARIO_SYSTEM_IS_ACTIVE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _REQUEST_SAVE

```c
// 0xC558FB942845F764
BOOL _REQUEST_SAVE();
```

## Return value

## Research
```json
{
 "rva": "0x04461180",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "If flag 1478b27f1 clear, a game state +0x410 == 1 and 149df77c0 clear, initialises savegame operation 1478b2680 and pushes it into the savegame ring; returns whether queued; shared.cs Task<bool> method | third blind reading agrees: _REQUEST_SCRIPT_SAVE"
}
```
