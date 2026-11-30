---
ns: PED
confidence: rage.tools exe-ghidra-medium
---
## _SET_PED_MODE_TYPE

```c
// 0xD1E1C64DF6DEA04F
void _SET_PED_MODE_TYPE(Ped p0, int mode, BOOL instant);
```

## Parameters
* **p0**:
* **mode**:
* **instant**:

## Research
```json
{
 "rva": "0x04BDA0C0",
 "calls": 781,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "mode<5 on the motion component: modes 1-2 set 0x8000000 in the targeting component, then the transition shared with SET_PED_USING_ACTION_MODE (FUN_140a00f00). Scripts pass 1 then set blackboard 'Stealth', and 0 to reset.",
 "estimate": "PED::_SET_PED_MODE_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, mode<5, bool): FUN_144be0420 sets 0x8000000 at component FUN_144ef6280 +0x1c for modes 1-2, clears bit 3 of +0x1688, then FUN_140a00f00(mode, bool); getter C70D sits in GET_PED_MAX_STAMINA..GET_PED_MONEY and the setter in SET_PED_MIN_MOVE_BLEND_RATIO..SET_PED_MONEY, so the shared noun starts MIN_[N-Z], MI[O-Z] or MO[A-N]; meaning unknown"
}
```
