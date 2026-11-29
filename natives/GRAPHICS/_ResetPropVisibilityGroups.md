---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _RESET_PROP_VISIBILITY_GROUPS

```c
// 0xC1757ADC574E9000
void _RESET_PROP_VISIBILITY_GROUPS();
```

## Research
```json
{
 "rva": "0x03C11F20",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "GRAPHICS::_RESET_PROP_VISIBILITY_GROUPS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> thunk 1423d2770 sets byte +0x2c = 1 in every 0x30-byte record of the tree DAT_147528990 (count DAT_14752898c), the byte 0x7CCA/0xB8D9 set per group; same module as 0xC463 (1423d2350, map DAT_1475289b8); noun follows 0x7CCA"
}
```
