---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_PARTNER_AI_OVERRIDE

```c
// 0x3DFFFD21CFF3EA1E
void _CLEAR_PARTNER_AI_OVERRIDE();
```

## Research
```json
{
 "rva": "0x03CCE2F0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_PARTNER_AI_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): 143cea860 zeroes DAT_1492dfb70/71, the value and active bytes that 0x03E1 (143cdd7f0, _SET_PARTNER_AI_ENABLED estimate) sets; reader 14510c590 returns the override when active; scripts call it after 0x03E1(0); noun from that estimate; bracket CLEAR_FAR_DRAW_VEHICLES..CLEAR_PED_COMBAT_STYLE_MOD"
}
```
