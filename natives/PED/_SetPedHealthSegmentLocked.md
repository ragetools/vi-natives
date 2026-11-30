---
ns: PED
aliases: ["_SET_PED_INCAPACITATION_TYPE_ENABLED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PED_HEALTH_SEGMENT_LOCKED

```c
// 0xEA8C9C6AE5A5C392
void _SET_PED_HEALTH_SEGMENT_LOCKED(Ped p0, int segment, BOOL toggle);
```

## Parameters
* **p0**:
* **segment**:
* **toggle**:

## Research
```json
{
 "rva": "0x04BD9260",
 "calls": 196,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Finds the SET_PED_MAX_HEALTH entry for an index and rewrites its flag nibble from the toggle; scripts loop indices 0..3 with 1 on allies that cannot be incapacitated. | third blind reading agrees: _SET_PED_HEALTH_POOL_LOCKED"
}
```
