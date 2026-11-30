---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_DONT_INTERRUPT_THIS_SCRIPT

```c
// 0x4B9F42360C260690
void _SET_DONT_INTERRUPT_THIS_SCRIPT(BOOL toggle);
```

## Parameters
* **toggle**:

## Research
```json
{
 "rva": "0x04A8F0B0",
 "calls": 21,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(bool): current script thread (state !=7, +0x398==1), its 16-byte id keys map 14a922d08, record +0x54 = bool; partnerconversationvignette/couchloader set 1 on start and 0 on cleanup. | third blind reading agrees: _SET_DONT_INTERRUPT_THIS_SCRIPT"
}
```
