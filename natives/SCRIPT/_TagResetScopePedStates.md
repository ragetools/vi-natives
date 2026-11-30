---
ns: SCRIPT
confidence: rage.tools exe-ghidra-medium
---
## _TAG_RESET_SCOPE_PED_STATES

```c
// 0xB20705DDFA4B039A
void _TAG_RESET_SCOPE_PED_STATES(int scope);
```

## Parameters
* **scope**:

## Research
```json
{
 "rva": "0x044683D0",
 "calls": 63,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(scope): walks the scope entry (142a1dcb0, shared with _TAG_RESET_SCOPE_PED_STATES_WITH_EXCEPTIONS) and resets ped/perschar items' states and decorators; called in mission cleanup with the scope.",
 "estimate": "SCRIPT::_TAG_RESET_SCOPE_PED_STATES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 14446fb70: takes the current script's scope entry and walks it (142a1dcb0) with lambda 14446feb0 that, for ped (0x34D90761) and perschar (0x041F8F66) items, sets decorators 0x4C481189, 0xB0D1ECA3, 0x4AE1A221 to 0; the arg filter (14446f6f0) was not read; shares 142a1dcb0 with 0xD9E372B0B61F3C45 and 0x06FB542BB1BCCDC7"
}
```
