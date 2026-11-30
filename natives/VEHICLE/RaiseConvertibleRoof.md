---
ns: VEHICLE
aliases: ["_PREVENT_VEHICLE_INTERACTION"]
confidence: rage.tools exe-ghidra-official
---
## RAISE_CONVERTIBLE_ROOF

```c
// 0x7B979FB614C5499E
void RAISE_CONVERTIBLE_ROOF(Vehicle p0, BOOL instantlyRaise);
```

## Parameters
* **p0**:
* **instantlyRaise**:

## Research
```json
{
 "rva": "0x04A8C8C0",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Code mirrors LOWER_CONVERTIBLE_ROOF (0x2B04): property 0xA20456F1=bool then roof state 0x32 instead of 0x33; scripts call it when rain starts and in the else-branch with ROLL_UP_WINDOW; official GTA V name, signature fits.",
 "estimate": "VEHICLE::_PREVENT_VEHICLE_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh,bool): comp 0xC (144ec2d10) -> 143d20500: same property 0xA20456F1=bool as 0x2B04 then value 0x32; called after ROLL_UP_WINDOW/REMOVE_VEHICLE_WINDOW on all four windows and when a lock state (0xB0FD) is 1 or 2"
}
```
