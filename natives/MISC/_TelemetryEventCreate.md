---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _TELEMETRY_EVENT_CREATE

```c
// 0x4B199C58F61C802A
int _TELEMETRY_EVENT_CREATE(Hash eventType, BOOL p1);
```

## Parameters
* **eventType**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044CAB40",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "141aaba80: takes a counter, finds the definition by hash (stride 0x38), inserts an instance in a map and returns its id; scripts create type 0x87B92255 then set field 0 (0x7530 entity) and field 4 (0xBA77)",
 "estimate": "MISC::_TELEMETRY_EVENT_CREATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (typeHash, unused) -> id: 141aaba80 takes counter DAT_1498c0e68, finds the definition by hash in DAT_1498ada90 (stride 0x38, hash +0x28), inserts an instance in map DAT_1498b2c50/60; scripts create type 0x87B92255 then set field 0 (entity, 0x7530) and field 4 (0xBA77); telemetry word assumed from the run it sits in"
}
```
