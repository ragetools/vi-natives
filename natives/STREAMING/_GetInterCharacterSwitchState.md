---
ns: STREAMING
aliases: ["_GET_MANAGED_PLAYER_SWITCH_STATE"]
confidence: rage.tools estimate low
---
## _GET_INTER_CHARACTER_SWITCH_STATE

```c
// 0xCED1E23992A1AA21
int _GET_INTER_CHARACTER_SWITCH_STATE();
```

## Return value

## Research
```json
{
 "rva": "0x0445E170",
 "calls": 21,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "STREAMING::_GET_INTER_CHARACTER_SWITCH_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> int at 1476d4cac = switch type-4 manager +0xac; scripts test it while IS_PLAYER_SWITCH_IN_PROGRESS (== 3, < 4, != 7), one beside player_jason; which switch kind type 4 is is a guess"
}
```
