---
ns: STATS
aliases: ["_STAT_DRONE_RACE_HUB_VISITED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _STAT_DRONE_RACE_BEGIN

```c
// 0x9153EDBE7629FB58
void _STAT_DRONE_RACE_BEGIN(int race);
```

## Parameters
* **race**:

## Research
```json
{
 "rva": "0x044635E0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "1-int event push; the only call is in the drone racing hub's setup method after flag bits are set. | third blind reading agrees: _STAT_DRONE_RACE_EVENT"
}
```
