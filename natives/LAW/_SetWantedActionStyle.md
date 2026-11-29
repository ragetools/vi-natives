---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_WANTED_ACTION_STYLE

```c
// 0xC359E06DA2A87B62
void _SET_WANTED_ACTION_STYLE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E919B0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_SET_WANTED_ACTION_STYLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id, style hash) -> void: 143e955c0 checks the hash in the open-addressed style table 0x149e407a8/0x149e407b0 (0x38-byte entries; 0 is allowed) and 142f51b70 applies it to a type-1 incident; robbergetawaydriver passes 0xC91D8B07 \"aggressive\" after REPORT_POLICE_SPOTTED_PLAYER; response style is the reading, the word ACTION only keeps the order before _SET_WANTED_ACTIVE_FLA"
}
```
