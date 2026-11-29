---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_ENTER_VEHICLE_FLAGS_FOR_PED

```c
// 0x25AB50A437E9F166
void _CLEAR_ENTER_VEHICLE_FLAGS_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7990",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_ENTER_VEHICLE_FLAGS_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> 144beeb60: component 144eda820 qword +0x2f0 = 0 (140c03ae0), the bitset 0x1EA2 sets flag by flag (flag 3 around vehicle entry); 0x0CB0 zeroes the neighbouring +0x2f8 set; callers run it beside _CLEAR_ALL_SEAT_PREFERENCE_SLOTS and IS_PED_ENTERING_TRANSPORT; noun guessed, must sort after 0x0CB0 and before CLEAR_FACIAL"
}
```
